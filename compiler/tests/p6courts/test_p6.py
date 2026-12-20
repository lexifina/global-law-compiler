"""P6 courts: operative-part boundaries per court, whole-pipeline replay on mini fixtures, sealed refusal."""
import json, os, pathlib, sys
import pytest
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "compiler" / "tests"))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter, rules, run  # noqa: E402

FR_OLD = ("LA COUR DE CASSATION, CHAMBRE CRIMINELLE, a rendu l'arrêt suivant :\n\nVu le mémoire produit ;\n\n"
          "Attendu que l'arrêt est régulier en la forme ;\n\n" +
          "Attendu que les juges du fond ont souverainement apprécié les faits de la cause ;\n" * 12 +
          "\nSur le pourvoi formé contre l'arrêt du 25 juin 1991, "
          "le déclare irrecevable ;\n\nSur le pourvoi formé contre l'arrêt du 11 juin 1992, le rejette ;\n\n"
          "Ainsi jugé et prononcé par la Cour de cassation.\n")
FR_LES = ("LA COUR, ...\n\nVu les articles 1 et 2 ;\n\nAttendu que le moyen n'est pas fondé ;\n\n"
          "PAR CES MOTIFS :\n\nREJETTE les pourvois ;\n\nAinsi fait et jugé par la Cour.\n")
FR_ANNEX = ("LA COUR DE CASSATION, TROISIÈME CHAMBRE CIVILE, a rendu l'arrêt suivant :\n\nVu l'article 1014 du code "
            "de procédure civile ;\n\nAttendu que le moyen annexé n'est manifestement pas de nature à entraîner la "
            "cassation ;\n\nREJETTE le pourvoi ;\n\nCondamne Mme Y... aux dépens ;\n\nAinsi décidé par la Cour.\n\n"
            "MOYEN ANNEXE au présent arrêt\n\n" + "ALORS QUE la cour d'appel a violé l'article 544 du code civil ;\n" * 40)
NL_RUNIN = ("HOGE RAAD DER NEDERLANDEN\n\n1. Geding in cassatie Voor het verloop wordt verwezen naar het arrest.\n\n"
            "3. Beoordeling van het middel\n3.1. Het middel faalt.\n\n5. Beslissing De Hoge Raad: vernietigt het arrest "
            "van het hof.\n\nDit arrest is gewezen door de vice-president.\n")
NL_OLD = ("HOGE RAAD\n\n" + "dat het middel niet tot cassatie kan leiden;\n" * 20 +
          "    Verklaart verzoeker in zijn aanvrage niet-ontvankelijk\n\n    Gedaan en gewezen den achttienden October.\n")
PL_SPACED = ("SENTENCJA\n\nNaczelny Sąd Administracyjny po rozpoznaniu zażalenia w przedmiocie wpisu p o s t a n a w i a "
             "oddalić zażalenie\n\n\nUZASADNIENIE\n\nPostanowieniem z dnia ... sąd odrzucił skargę.\n")
PL_PASSIVE = ("SENTENCJA\n\nNaczelny Sąd Administracyjny po rozpoznaniu sprawy w przedmiocie podatku od towarów i usług "
              "oddalono skargę kasacyjną.\n\n\nUZASADNIENIE\n\n1. Wyrokiem z dnia ... sąd oddalił skargę.\n")
DE_RUNIN = ("BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nIn dem Wehrbeschwerdeverfahren\n\n    werden die zu erstattenden "
            "notwendigen Aufwendungen auf\n\n 166,60 €\n\n    festgesetzt.\n\n                 Gründe:\n\n1 Der "
            "Bundesminister hat entschieden.\n")
DE_SPACED = ("BUNDESVERWALTUNGSGERICHT\n\nam 10. Februar 2004\n\n          b e s c h l o s s e n:\n\n    Die Kosten "
             "werden dem Bund auferlegt.\n\n             Gründe:\n\nDie Kammer hat entschieden.\n")

CASES = [("fr-cass", FR_OLD, "le déclare irrecevable"), ("fr-cass", FR_LES, "PAR CES MOTIFS"),
         ("fr-cass", FR_ANNEX, "REJETTE le pourvoi"), ("nl-hr", NL_RUNIN, "5. Beslissing"),
         ("nl-hr", NL_OLD, "Verklaart verzoeker"), ("pl-nsa", PL_SPACED, "p o s t a n a w i a"),
         ("pl-nsa", PL_PASSIVE, "oddalono skargę"), ("de-bverwg", DE_RUNIN, "werden die"),
         ("de-bverwg", DE_SPACED, "b e s c h l o s s e n")]


@pytest.mark.parametrize("court,text,start", CASES)
def test_operative_boundary(court, text, start):
    segs = rules.segment(text, adapter.RULES[court])
    ops = [s for s in segs if s[0] == "operative"]
    assert len(ops) == 1, (court, segs)
    assert text[ops[0][1]:].lstrip(" \t\n").startswith(start), (court, text[ops[0][1]:ops[0][1] + 40])


def test_reasons_not_operative():
    """A dispositive verb inside the reasons of a Polish judgment is not the operative part."""
    segs = rules.segment(PL_PASSIVE, adapter.RULES["pl-nsa"])
    op = [s for s in segs if s[0] == "operative"][0]
    assert op[1] < PL_PASSIVE.index("UZASADNIENIE")


def test_sealed_refused_before_listing(tmp_path):
    with pytest.raises(run.Sealed):
        run.holding_dir(str(tmp_path), "coe-ecthr")
    d = tmp_path / "some-court"
    d.mkdir()
    (d / "SEALED.md").write_text("sealed\n")
    with pytest.raises(run.Sealed):
        run.listing(str(tmp_path), "some-court")      # refused before decisions.csv is opened (none exists)


def _row(i, f, typ, date):
    return dict(decision_id=i, file=f, decision_type=typ, date=date, official_identifier="", official_url="https://example.invalid/" + i,
                source="fixture", case_number="", court_id="", level="", language="")


def test_mini_fixture_pipeline(tmp_path, monkeypatch):
    # Synthetic provenance for positive replay; missing evidence is tested separately.
    record = run.record
    def fixture_record(court, row):
        rec = record(court, row)
        if not (rec.get("commit") or rec.get("release")):
            rec["release"] = "synthetic-fixture-v1"
        return rec
    monkeypatch.setattr(run, "record", fixture_record)
    items = []
    for court, text, _ in CASES:
        hd = tmp_path / court
        hd.mkdir(exist_ok=True)
        i = "%s-%d" % (court, len(items))
        (hd / (i + ".txt")).write_text(text, encoding="utf-8")
        typ = {"fr-cass": "ARRET", "nl-hr": "", "pl-nsa": "Wyrok NSA", "de-bverwg": "B"}[court]
        items.append((court, str(hd), _row(i, i + ".txt", typ, "2020-01-02")))
    d = tmp_path / "s00"
    outcome, checks = run.build_shard(items, "test", str(d))
    att = [json.loads(l) for l in open(d / "attempts.jsonl")]
    assert [a["status"] for a in att] == ["emitted"] * len(CASES), att
    assert all(ok for _, _, ok in checks.values()), {k: v for k, v in checks.items() if not v[2]}
    st = [json.loads(l) for l in open(d / "stats.jsonl")]
    assert all(s["operative"] == 1 and s["unparsed"] == 0 for s in st)
    for k in ("id", "nodes", "provisions", "stated", "sha_ok", "unparsed", "references", "tree_id"):
        assert all(k in s for s in st), k
    # Coach 01:54Z: sha_ok is the replay verdict as a bool in every row, never null
    assert all(s["sha_ok"] is True for s in st), [s["sha_ok"] for s in st]
    assert (d / "manifest.json").exists() and (d / "tables").is_dir() and (d / "blobs").is_dir()
    # FLAG-70109: no provisions in a decision; judgment units apart, with the node kinds
    assert all(s["provisions"] == 0 and s["judgment_units"] == s["unit_kinds"].get("paragraph", 0) for s in st)
    assert all(sum(s["unit_kinds"].values()) == s["nodes"] for s in st)
    tab = lambda t: [json.loads(l) for l in open(d / "tables" / (t + ".jsonl"))] if (d / "tables" / (t + ".jsonl")).exists() else []
    refs = tab("reference")
    assert refs and all(r["grammar"] == "p6-%s-cite/1" % r["ref_id"].split(":")[0] or r["grammar"].startswith("p6-") for r in refs)
    # FLAG-70142/70171: retrieval basis stated, origin acquisition carried by rendition and tree
    acq = {a["acquisition_id"]: a for a in tab("acquisition")}
    assert all(a["retrieval_basis"] in ("commit", "release", "retrieved_at", "none recorded") for a in acq.values())
    assert all("retrieved_at" not in a or a["retrieval_basis"] != "none recorded" for a in acq.values())
    rend = {r["rendition_id"]: r for r in tab("rendition")}
    for t in tab("tree"):
        assert t["acquisition"] in acq and rend[t["rendition"]]["acquisition"] == t["acquisition"]


def test_identical_bytes_two_files_one_shard(tmp_path):
    """Two held files with identical bytes (seen in the French copy) stay two acquisitions of one source."""
    hd = tmp_path / "fr-cass"
    hd.mkdir()
    items = []
    for i in ("fr-a", "fr-b"):
        (hd / (i + ".txt")).write_text(FR_LES, encoding="utf-8")
        items.append(("fr-cass", str(hd), _row(i, i + ".txt", "ARRET", "2020-01-02")))
    d = tmp_path / "s00"
    outcome, checks = run.build_shard(items, "test", str(d))
    att = [json.loads(l) for l in open(d / "attempts.jsonl")]
    assert [a["status"] for a in att] == ["emitted", "emitted"], att
    assert all(ok for _, _, ok in checks.values()), {k: v for k, v in checks.items() if not v[2]}
