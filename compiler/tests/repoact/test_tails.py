"""Trailing history lines and exhibits after the closing record (FLAG-10261, FLAG-10262)."""
import pytest

adapter = pytest.importorskip("compiler.frontends.repoact.adapter")


def _owners(src):
    lines, _, _, _, chunks, _ = adapter.layout(src, None)
    return lines, chunks


def _kind_of(lines, chunks, prefix):
    i = next(i for i, x in enumerate(lines) if x.startswith(prefix))
    return [adapter._kind(c["path"]) for c in chunks if c["a"] <= i < c["b"]]


def test_history_line_after_file_title_body_is_a_note():
    src = ("# Sec. 744-906. - Signs.\n\nA. Permits.\n\n1. Permit required.\n\n"
           "(G.O. 10, 2019, § 1)\n")
    lines, chunks = _owners(src)
    assert _kind_of(lines, chunks, "(G.O.") == ["note"]
    assert _kind_of(lines, chunks, "1. Permit") == ["provision"]


def test_inline_history_citation_stays_in_body():
    src = "# Sec. 1. Signs.\n\nPermits are issued (G.O. 10, 2019, § 1) under this.\n\nMore text.\n"
    lines, chunks = _owners(src)
    assert [adapter._kind(c["path"]) for c in chunks] == ["provision"]


def test_body_of_history_lines_only_is_not_cut():
    src = "# Title\n\n(G.O. 10, 2019, § 1)\n\n(Ord. 5, 2020, § 2)\n"
    lines, chunks = _owners(src)
    assert "note" not in [adapter._kind(c["path"]) for c in chunks]


def test_exhibit_after_closing_record_is_an_annex():
    src = ("# Ordinance\n\nSECTION 1. Purpose.\n\nSee Exhibit A.\n\nSECTION 2. Effective date.\n\n"
           "Effective now.\n\nINTRODUCED AND READ by the Council today.\n\n"
           "Exhibit A: Parcel plan\n\nLot boundary.\n")
    lines, chunks = _owners(src)
    assert _kind_of(lines, chunks, "Exhibit A:") == ["annex"]
    assert _kind_of(lines, chunks, "INTRODUCED") == ["furniture"]
    assert _kind_of(lines, chunks, "See Exhibit") == ["provision"]
    assert _kind_of(lines, chunks, "Lot boundary") == ["annex"]


def test_closing_record_without_exhibit_stays_furniture():
    src = ("# Ordinance\n\nSECTION 1. Purpose.\n\nText.\n\nSECTION 2. Effective date.\n\n"
           "Effective now.\n\nINTRODUCED AND READ by the Council today.\n\nAdopted.\n")
    lines, chunks = _owners(src)
    assert _kind_of(lines, chunks, "Adopted.") == ["furniture"]
    assert "annex" not in [adapter._kind(c["path"]) for c in chunks]
