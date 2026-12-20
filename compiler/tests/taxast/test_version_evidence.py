"""FLAG-10148: version evidence of an upstream tree against the index's current version.

A same_version claim is certain only when the tree itself carries a version id equal to the
index's current one. A match derived only from the official URL, or from a file name used as
a version id, is uncertain; a dated version label that disagrees with the URL is contradictory.
"""
import pytest
from compiler.frontends.taxast import ownership as o

CUR = ["111072026059"]


def row(**k):
    r = {"src": None, "official_url": None, "vers": [], "version_id": None, "version_label": None}
    r.update(k)
    return r


def test_tree_version_id_equal_is_certain():
    e = o.version_evidence(row(version_id="111072026059",
                               official_url="https://www.riigiteataja.ee/akt/111072026059"), CUR)
    assert e["version_relation"] == "same_version"
    assert e["version_certainty"] == "certain"
    assert e["version_evidence"] == "tree_version_id"
    assert e["tree_version_ids"] == ["111072026059"]
    assert e["index_version_ids"] == CUR


def test_url_only_is_uncertain():
    e = o.version_evidence(row(official_url="https://www.riigiteataja.ee/akt/111072026059"), CUR)
    assert e["version_relation"] == "same_version"
    assert e["version_certainty"] == "uncertain"
    assert e["version_evidence"] == "official_url_only"
    assert e["tree_version_ids"] == []


@pytest.mark.parametrize("vid", [None, "", "null", "None", "  "])
def test_empty_ids_are_not_ids(vid):
    e = o.version_evidence(row(version_id=vid, official_url="https://www.riigiteataja.ee/akt/111072026059"), CUR)
    assert e["tree_version_ids"] == []
    assert e["version_certainty"] == "uncertain"


def test_file_name_version_id_is_derived():
    e = o.version_evidence(row(version_id="rt_tums_118122025017.html"), ["118122025017"])
    assert e["version_relation"] == "same_version"
    assert e["version_evidence"] == "file_name_version_id"
    assert e["version_certainty"] == "uncertain"


def test_dated_label_against_current_url_is_contradictory():
    e = o.version_evidence(row(version_label="2024",
                               official_url="https://www.riigiteataja.ee/akt/111072026059"), CUR)
    assert e["version_certainty"] == "contradictory"
    assert e["version_label"] == "2024"


def test_label_matching_year_of_current_is_not_contradictory():
    e = o.version_evidence(row(version_label="2026",
                               official_url="https://www.riigiteataja.ee/akt/111072026059"), CUR)
    assert e["version_certainty"] == "uncertain"


def test_other_version_tree_id_is_certain_other():
    e = o.version_evidence(row(version_id="130062026129"), CUR)
    assert e["version_relation"].startswith("other_version")
    assert e["version_certainty"] == "certain"


def test_no_upstream_id():
    e = o.version_evidence(row(), CUR)
    assert e["version_relation"] == "upstream_version_unknown"
    assert e["version_certainty"] == "uncertain"
    assert e["version_evidence"] is None


def test_no_index_ids():
    e = o.version_evidence(row(version_id="111072026059"), [])
    assert e["version_relation"] == "index_version_unknown"
    assert e["version_certainty"] == "uncertain"
