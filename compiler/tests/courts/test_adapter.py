import os
import json
"""Courts adapter: synthetic decisions through build(); every tree passes the validator and byte replay.
Also: two decisions sharing docket and date stay apart; swapped row owners follow the file bytes."""
import csv, hashlib, os
import pytest
from compiler.frontends.courts import inventory, run, adapter

PT = """# Acórdão do Supremo Tribunal de Justiça de 2020-03-05, processo 123/19.0T8LSB.L1.S1

**Processo:** 123/19.0T8LSB.L1.S1

**Relator:** FULANO

## Sumário

I - A nulidade do acórdão só ocorre quando falta em absoluto a fundamentação.

## Decisão Texto Integral

Acordam no Supremo Tribunal de Justiça:

I. Relatório

1. AA intentou acção contra BB, nos termos do art. 615.º, n.º 1, do CPC.

II. Fundamentação

2. Como se decidiu no Acórdão do STJ de 12-01-2019, a fundamentação basta.

III. Decisão

Pelo exposto, nega-se a revista. Custas pelo recorrente.

Lisboa, 5 de Março de 2020
"""
CH = ("Bundesgericht Tribunal fédéral 4A_100/2020 Urteil vom 3. März 2020 I. zivilrechtliche Abteilung "
      "Besetzung Bundesrichterin X. Verfahrensbeteiligte A. AG, Beschwerdeführerin, gegen B. Gegenstand Vertrag. "
      "Sachverhalt: A. Die Parteien schlossen einen Vertrag. Erwägungen: 1. Die Beschwerde ist zulässig (Art. 72 BGG). "
      "2. Nach BGE 140 III 86 E. 2 ist dies so. Demnach erkennt das Bundesgericht: 1. Die Beschwerde wird abgewiesen. "
      "2. Die Gerichtskosten werden auferlegt. Lausanne, 3. März 2020\n")
NL = """<?xml version="1.0" encoding="utf-8"?><open-rechtspraak><rdf:RDF xmlns:rdf="r"><dcterms:identifier xmlns:dcterms="d">ECLI:NL:RVS:2020:100</dcterms:identifier></rdf:RDF>
<uitspraak><para>ECLI:NL:RVS:2020:100</para><para>Raad van State</para><para>201901234/1/A1.</para>
<para>Datum uitspraak: 15 januari 2020</para><section><title>Procesverloop</title><para>Bij besluit heeft het college het verzoek afgewezen.</para></section>
<section><title>Overwegingen</title><para>1. Het hoger beroep is ongegrond, zie ECLI:NL:RVS:2019:1234.</para></section>
<section><title>Beslissing</title><para>De Afdeling bestuursrechtspraak van de Raad van State bevestigt de uitspraak.</para></section></uitspraak></open-rechtspraak>
"""
COLS = ["decision_id", "court_id", "level", "date", "case_number", "official_identifier", "decision_type",
        "language", "official_url", "source", "file", "fetched_at"]


def corpus(tmp_path, court, docs, ext):
    d = tmp_path / court
    (d / "text").mkdir(parents=True)
    rows = []
    for i, (did, date, docket, body) in enumerate(docs):
        fn = "text/%s%s" % (did, ext)
        (d / fn).write_bytes(body.encode("utf-8"))
        rows.append(dict(decision_id=did, court_id=court, level="J1", date=date, case_number=docket,
                         official_identifier="", decision_type="Acórdão", language="xx",
                         official_url="https://example.invalid/%s/%s" % (court, did), source="synthetic test", file=fn,
                         fetched_at="2026-12-14T17:38:01Z"))
    with open(d / "decisions.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    return rows


def built(tmp_path, monkeypatch, court, rows):
    monkeypatch.setattr(inventory, "ROOT", str(tmp_path))
    b, stats, held = run.build(court, rows, "run-test")
    res, _ = run.run_all(b)
    return b, stats, held, res


@pytest.mark.parametrize("court,body,ext,docket", [("pt-stj", PT, ".md", "123/19.0T8LSB.L1.S1"),
                                                   ("ch-bger", CH, ".txt", "4A_100/2020"),
                                                   ("nl-rvs", NL, ".xml", "201901234/1/A1")])
def test_synthetic_trees_pass(tmp_path, monkeypatch, court, body, ext, docket):
    rows = corpus(tmp_path, court, [("d1", "2020-03-05", docket, body)], ext)
    b, stats, held, res = built(tmp_path, monkeypatch, court, rows)
    assert held["emitted"] == 1 and held["unresolved"] == 0
    s = stats[0]
    assert s["validator_ok"], s["checks_failed"]
    assert s["failed_checks"] == sorted(s["checks_failed"]) == []  # summary table field: list of failed check names
    assert s["replay"] == "ok" and s["sha_ok"]
    assert s["provisions"] >= 1 and s["held_form"] == "full_text"
    assert [r["check"] for r in res if not r["ok"]] == []
    assert s["source_sha256"] == hashlib.sha256(body.encode()).hexdigest()


def test_same_docket_and_date_stay_apart(tmp_path, monkeypatch):
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT),
                                       ("d2", "2020-03-05", "123/19.0T8LSB.L1.S1", PT.replace("nega-se", "concede-se"))], ".md")
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert held["emitted"] == 2
    assert len({s["tree_id"] for s in stats}) == 2
    assert sorted(d["decision_id"] for d in b.rows("decision")) == ["pt-stj/d1", "pt-stj/d2"]
    assert [r["check"] for r in res if not r["ok"]] == []
    pk = [n["provision_key"] for n in b.rows("node") if n.get("provision_key")]
    assert len(pk) == len(set(pk))


def test_identical_bytes_under_two_rows(tmp_path, monkeypatch):
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT),
                                       ("d2", "2020-03-05", "123/19.0T8LSB.L1.S1", PT)], ".md")
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert held["emitted"] == 2 and len({s["tree_id"] for s in stats}) == 2
    assert len(b.rows("source")) == 1            # one byte string, held once
    assert [r["check"] for r in res if not r["ok"]] == []


def test_swapped_row_owners(tmp_path, monkeypatch):
    """Rows d1/d2 point at each other's files: each tree follows the bytes it was built from and the row it
    belongs to; nothing collides and every check still passes."""
    other = PT.replace("nega-se a revista", "concede-se a revista").replace("123/19", "456/19")
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT),
                                       ("d2", "2020-03-06", "456/19.0T8LSB.L1.S1", other)], ".md")
    b1, s1, _, r1 = built(tmp_path, monkeypatch, "pt-stj", rows)
    sw = [dict(rows[0], file=rows[1]["file"]), dict(rows[1], file=rows[0]["file"])]
    b2, s2, _, r2 = built(tmp_path, monkeypatch, "pt-stj", sw)
    assert [r["check"] for r in r2 if not r["ok"]] == []
    by1 = {s["id"]: s for s in s1}; by2 = {s["id"]: s for s in s2}
    assert by2["d1"]["source_sha256"] == by1["d2"]["source_sha256"]
    assert by2["d2"]["source_sha256"] == by1["d1"]["source_sha256"]
    assert len({s["tree_id"] for s in s1 + s2}) == 4      # tree identity carries both owner and bytes
    assert {d["decision_id"] for d in b2.rows("decision")} == {"pt-stj/d1", "pt-stj/d2"}


def test_unresolved_row_is_counted_not_emitted(tmp_path, monkeypatch):
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT)], ".md")
    rows.append(dict(rows[0], decision_id="d9", file="text/d9.md"))
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert held == dict(attempted=2, resolved=1, unresolved=1, read_error=0, parse_error=0, no_revision=0, emitted=1)
    assert [s for s in stats if "error" in s] == [dict(id="d9", error="no held file for row")]


@pytest.mark.parametrize("src,kind", [
    ("Lexifina portugal-law held snapshot 2026-12-10 51db8b01633987e05395749c910272c4103f1fb5 (jurisprudencia/tc)", "commit"),
    ("Geering and Merane, Swiss Federal Supreme Court Dataset, version 2024-3, DOI 10.5281/zenodo.14867950 (CC BY 4.0)", "release"),
    ("Official DILA JADE open-data releases (Licence Ouverte; release manifest in court folder)", "retrieval_gap"),
    ("Tribunal Constitucional official HTML (L29 historical gap)", "retrieval_gap"),
    ("https://nalus.usoud.cz/Search/Results.aspx?page=4", "retrieval_gap"),
    ("held india-law checkout 634376e7c0ffee00112233445566778899aabbcc (CC BY 4.0)", "commit"),
    ("not retrieved from checkout 634376e7c0ffee00112233445566778899aabbcc", "retrieval_gap"),
])
def test_provenance_kind(src, kind):
    p = adapter.provenance(dict(source=src))
    assert p[kind] and sum(1 for k in ("commit", "release", "retrieved_at", "retrieval_gap") if p.get(k)) == 1
    assert p["robots_state"] in ("bulk_release", "not_recorded")


def test_recorded_fetch_time_is_used():
    p = adapter.provenance(dict(source="https://nalus.usoud.cz/x", fetched_at="2026-12-14T17:38:01Z"))
    assert p["retrieved_at"] == "2026-12-14T17:38:01Z" and not p.get("retrieval_gap")


def held_of(tmp_path, monkeypatch, rows, court="pt-tc"):
    return built(tmp_path, monkeypatch, court, rows)[2]


def test_file_mtime_never_enters_the_tree(tmp_path, monkeypatch):
    """Disposable fixture copy: touching only the file's modification time changes no output byte."""
    rows = corpus(tmp_path, "pt-tc", [("d1", "2020-03-05", "123/19", PT)], ".md")
    rows[0]["source"] = "Tribunal Constitucional official HTML (L29 historical gap)"
    rows[0].pop("fetched_at")
    def dump():
        b, stats, held, res = built(tmp_path, monkeypatch, "pt-tc", rows)
        return json.dumps(b.tables, sort_keys=True, default=str), [s for s in stats], res
    one, st1, res1 = dump()
    for dp, _, fs in os.walk(tmp_path):
        for f in fs:
            os.utime(os.path.join(dp, f), (1e9, 1e9))
    two, st2, _ = dump()
    assert one == two and st1 == st2
    # no recorded revision: the row is held back with its reason, never a tree with a made-up time
    assert "acquisition" not in json.loads(one) and "tree" not in json.loads(one)
    assert st1[0]["error"].startswith("no revision") and held_of(tmp_path, monkeypatch, rows)["no_revision"] == 1


@pytest.mark.parametrize("src", [
    "no dataset release recorded",
    "DOI unavailable",
    "dataset",
    "Rechtspraak Open Data; original decision XML; official Atom copyright notice",
    "Held federal legal information portal testphase v1; Bundesgerichtshof, published decision sections",
    "STJ official Integra archive (CC BY); URL is exact official ZIP",
    "Official DILA JADE open-data releases (Licence Ouverte; release manifest in court folder)",
])
def test_keyword_alone_is_not_a_release(src):
    """A kind of source is not release evidence: no DOI value, dated release, dated archive or held manifest."""
    p = adapter.provenance(dict(source=src, official_url="https://example.invalid/x"), court="zz-none")
    assert p["release"] is None and p["commit"] is None and p["retrieval_gap"]


@pytest.mark.parametrize("src,url,want", [
    ("Geering and Merane, Swiss Federal Supreme Court Dataset, version 2024-3, DOI 10.5281/zenodo.14867950 (CC BY 4.0)",
     "", "doi:10.5281/zenodo.14867950 v2024-3"),
    ("Štěpán Paulík, The Czech Constitutional Court Dataset v1 (2024), DOI:10.5281/zenodo.10591110, CC BY 4.0",
     "", "doi:10.5281/zenodo.10591110 v1"),
    ("STJ official Integra archive (CC BY); URL is exact official ZIP",
     "https://dadosabertos.web.stj.jus.br/dataset/a/resource/b/download/textos20260427.zip",
     "https://dadosabertos.web.stj.jus.br/dataset/a/resource/b/download/textos20260427.zip"),
])
def test_concrete_release_is_named(src, url, want):
    p = adapter.provenance(dict(source=src, official_url=url))
    assert p["release"] == want and not p.get("retrieval_gap")


def test_release_manifest_is_pinned(tmp_path, monkeypatch):
    monkeypatch.setattr(adapter.inventory, "ROOT", str(tmp_path))
    adapter._MANIFESTS.clear()
    src = "Official DILA JADE open-data releases (Licence Ouverte; release manifest in court folder)"
    assert adapter.provenance(dict(source=src), court="fr-ce").get("retrieval_gap")
    (tmp_path / "fr-ce").mkdir()
    (tmp_path / "fr-ce" / "RELEASES.csv").write_bytes(b"official_url,bytes,sha256\n")
    adapter._MANIFESTS.clear()
    p = adapter.provenance(dict(source=src), court="fr-ce")
    assert p["release"].startswith("fr-ce/RELEASES.csv sha256:") and not p.get("retrieval_gap")
    adapter._MANIFESTS.clear()


def test_huggingface_resolve_commit():
    src = ("Rechtspraak original decision XML via Maastricht Rechtspraak OpenData Archive: https://huggingface.co/datasets/"
           "davidwickerhf/rechtspraak-opendata/resolve/ba754e64d7286e12968681c11073e8ddf23fc8dc/exports/2026-04-24/2026.tar.gz")
    assert adapter.provenance(dict(source=src))["commit"] == "ba754e64d7286e12968681c11073e8ddf23fc8dc"
