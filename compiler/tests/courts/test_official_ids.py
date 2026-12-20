"""FLAG-70163: an identifier the court's table gives to more than one decision is kept as a candidate
set (decision.ext.official_id_candidates), never as an official id; a unique one stays an official id."""
from compiler.frontends.courts import inventory
from compiler.tests.courts.test_adapter import PT, corpus, built


def decisions(b):
    return {d["decision_id"]: d for d in b.rows("decision")}


def test_ambiguous_ids_counts_distinct_decisions():
    rows = [dict(decision_id="a", case_number="X"), dict(decision_id="b", case_number="X"),
            dict(decision_id="c", case_number="Y"), dict(decision_id="c", official_identifier="Y")]
    assert inventory.ambiguous_ids(rows) == {"X"}


def test_shared_docket_is_candidate_only(tmp_path, monkeypatch):
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT),
                                       ("d2", "2020-03-05", "123/19.0T8LSB.L1.S1", PT.replace("nega-se", "concede-se"))], ".md")
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    ds = decisions(b)
    assert len(ds) == 2
    for d in ds.values():
        assert ["docket", "123/19.0T8LSB.L1.S1"] not in d["official_ids"]
        assert d["ext"]["official_id_candidates"] == [["docket", "123/19.0T8LSB.L1.S1"]]


def test_unique_docket_stays_official(tmp_path, monkeypatch):
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT)], ".md")
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    (d,) = decisions(b).values()
    assert ["docket", "123/19.0T8LSB.L1.S1"] in d["official_ids"]
    assert "official_id_candidates" not in d.get("ext", {})


def test_table_identifier_is_typed(tmp_path, monkeypatch):
    """FLAG-70269: the table's official_identifier is typed: official_id when printed whole and resolving,
    else a source record id only (never resolved as an official identifier)."""
    rows = corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "", PT), ("d2", "2020-03-06", "", PT.replace("nega-se", "concede-se"))], ".md")
    rows[0]["official_identifier"] = "123/19.0T8LSB.L1.S1"     # printed in the decision's header
    rows[1]["official_identifier"] = "SRC-000042"              # a record number of the source only
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    ds = decisions(b)
    assert ds["pt-stj/d1"]["ext"]["official_identifier_type"] == "official_id"
    assert ["official_id", "123/19.0T8LSB.L1.S1"] in ds["pt-stj/d1"]["official_ids"]
    assert ds["pt-stj/d2"]["ext"]["official_identifier_type"] == "source_record_id"
    assert not any(v == "SRC-000042" for _, v in ds["pt-stj/d2"]["official_ids"])
