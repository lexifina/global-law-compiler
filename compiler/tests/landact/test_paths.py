"""Index paths that the corpus renamed after indexing (held rank 823, l:de-malsch-bw 2023/8f63d5d0f91059ea)."""
from compiler.frontends.landact import paths


def _fm(n):
    return '---\ntitle: "T"\nnumber: "%s"\n---\n\n## § 1\n\nText.\n' % n


def test_existing_path_is_kept(tmp_path):
    (tmp_path / "acts").mkdir()
    (tmp_path / "acts" / "abc.md").write_text(_fm("abc"))
    assert paths.held_path(str(tmp_path), "acts/abc.md") == ("acts/abc.md", None)


def test_renamed_file_with_matching_number_is_found(tmp_path):
    d = tmp_path / "acts" / "satzung" / "2023"
    d.mkdir(parents=True)
    (d / "law-2023-8f63d5d0f91059ea.md").write_text(_fm("8f63d5d0f91059ea"))
    cp, basis = paths.held_path(str(tmp_path), "acts/satzung/2023/8f63d5d0f91059ea.md")
    assert cp == "acts/satzung/2023/law-2023-8f63d5d0f91059ea.md"
    assert basis and "8f63d5d0f91059ea" in basis


def test_number_mismatch_or_no_front_matter_stays_a_gap(tmp_path):
    d = tmp_path / "acts"
    d.mkdir()
    (d / "law-x-q1.md").write_text(_fm("other"))
    (d / "law-y-q2.md").write_text("number: q2\n## § 1\n")          # no front matter block
    assert paths.held_path(str(tmp_path), "acts/q1.md") == ("acts/q1.md", None)
    assert paths.held_path(str(tmp_path), "acts/q2.md") == ("acts/q2.md", None)


def test_two_candidates_stay_a_gap(tmp_path):
    d = tmp_path / "acts"
    d.mkdir()
    (d / "a-q.md").write_text(_fm("q"))
    (d / "b-q.md").write_text(_fm("q"))
    assert paths.held_path(str(tmp_path), "acts/q.md") == ("acts/q.md", None)


def test_missing_directory_and_directory_rows(tmp_path):
    assert paths.held_path(str(tmp_path), "acts/none/q.md") == ("acts/none/q.md", None)
    assert paths.held_path(str(tmp_path), "acts/dir") == ("acts/dir", None)


def test_opener_maps_reads_to_a_staged_copy(tmp_path):
    stage = tmp_path / "stage"
    d = stage / "corp" / "acts"
    d.mkdir(parents=True)
    (d / "law-1-q.md").write_text(_fm("q"))
    cp, basis = paths.held_path("/corp", "acts/q.md", lambda p: str(stage) + p)
    assert cp == "acts/law-1-q.md" and basis
