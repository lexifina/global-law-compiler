"""Dev tests for the folder-per-act emitter (family F-repo-prov): synthetic act folders only."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.repo_prov import folder, run, ownership   # noqa: E402
from compiler.frontends.repo_prov import ids as keys                                              # noqa: E402

S1 = "# Section 1 Short title\r\n\r\nThis Act may be cited as the Test Act \U0001d538 2020.\r\n\r\n".encode()
S2 = "---\ntitle: Interpretation\n---\n# Section 2 Interpretation\n\n(1) In this Act, word means a word.\n".encode()
S3 = ("## (2) A line that closes section 2.\n\n# Section 3 Application\n\nThis Act binds the Crown.\n"
      "\n(a) first;\n(b) second.\n").encode()
SCH = "# Schedule 1 Forms\n\nForm A.\n".encode()


def make(tmp, extra=None):
    d = tmp / "corpus" / "acts" / "test-act-2020"
    d.mkdir(parents=True)
    (d / "README.md").write_text("# Test Act 2020\n")
    files = {"001-section-1.md": S1, "002-section-2.md": S2, "003-section-3.md": S3,
             "004-section-4.md": S1, "005-section-5.md": b"", "schedule-1.md": SCH}
    files.update(extra or {})
    for k, v in files.items():
        (d / k).write_bytes(v)
    (d / "index.txt").write_text("".join(k + "\n" for k in files))
    return str(tmp / "corpus"), "acts/test-act-2020"


def rec(root, rel):
    return dict(unit="t:xx", act=rel, path=rel, root=root, title="Test Act 2020", work="w:t:xx/" + rel,
                expression="current", holding="t:xx", retrieved_from="file:" + root + "/" + rel, licence="test",
                official_url=None, commit="0" * 40, print_derived=None)


def emit(root, rel):
    one = {}
    tid, st = folder.emit_act(one, rec(root, rel), keys, "dev", {})
    return one, tid, st


def test_replay_and_validator_pass(tmp_path):
    root, rel = make(tmp_path, {"004-section-4.md": b"# Section 4 Commencement\n\nThis Act starts today.\n"})
    one, tid, st = emit(root, rel)
    assert "_held" not in one
    v = run.verify_one(one, "dev")
    assert v["replay"] == "pass", v
    assert v["validator"] == "pass", v
    assert v["denominators"]["C03_replay"][1] > 0


def test_repeated_file_is_read_again_at_its_own_position_not_held(tmp_path):
    """A member occurrence is its own coordinate space (harness 23627460, test_member_overlap): the repeat
    004 gets its own division and nodes over its whole text, mirroring 001's, each naming its member file."""
    root, rel = make(tmp_path)                      # 004 has the bytes of 001
    one, tid, st = emit(root, rel)
    assert "_held" not in one
    twin = [n for n in one["node"] if n.get("ext", {}).get("same_text_as")]
    assert len(twin) == 1 and twin[0]["kind"] == "division"
    assert twin[0]["ext"]["same_text_as"] == "acts/test-act-2020/001-section-1.md"
    assert not [n for n in one["node"] if "dup_of" in (n.get("ext") or {})]
    first = next(n for n in one["node"] if n.get("ext", {}).get("file") == "001-section-1.md"
                 and n["kind"] == "division")
    assert twin[0]["segments"] == first["segments"] and first["segments"][0][2] == len(S1.replace(b"\r\n", b"\n"))
    by = {n["node_key"]: n for n in one["node"]}

    def under(d):
        out = []
        for n in one["node"]:
            p = n
            while p.get("parent_key") and p["parent_key"] != d["node_key"]:
                p = by[p["parent_key"]]
            if p.get("parent_key") == d["node_key"]:
                out.append(n)
        return out
    mine, theirs = under(twin[0]), under(first)
    assert mine and [(n["kind"], n["segments"]) for n in mine] == [(n["kind"], n["segments"]) for n in theirs]
    assert not {n["node_key"] for n in mine} & {n["node_key"] for n in theirs}
    root_node = next(n for n in one["node"] if n["parent_key"] is None)
    for n in one["node"]:                           # every node names its member and that member's file
        if n is root_node:
            continue
        top = n
        while top["parent_key"] != root_node["node_key"]:
            top = by[top["parent_key"]]
        assert n["ext"]["member"] == top["ext"]["member"] and n["ext"]["file"] == top["ext"]["file"], n
    v = run.verify_one(one, "dev")
    assert v["replay"] == "pass", v
    assert v["validator"] == "pass" and v["failed_checks"] == [], v


def test_counts(tmp_path):
    root, rel = make(tmp_path)
    one, tid, st = emit(root, rel)
    assert st["files"] == 6
    assert st["twin_files"] == 1          # 004 has the bytes of 001
    assert st["empty_files"] == 1
    assert st["provisions"] == 4          # sections 1, 2, 3 and the twin 004 read again at its own position
    assert st["annexes"] == 1
    assert st["front_matter"] is True
    assert st["carried"] == 1


def test_every_file_has_acquisition_and_twin_is_listed(tmp_path):
    root, rel = make(tmp_path)
    one, tid, st = emit(root, rel)
    paths = sorted(a.get("path") or "" for a in one["acquisition"])
    assert len(one["acquisition"]) == 6, paths
    divs = {n["ext"]["file"]: n for n in one["node"] if n["kind"] == "division" and "file" in (n.get("ext") or {})}
    assert "005-section-5.md" not in divs
    tw = [n for n in divs.values() if "same_text_as" in n["ext"]]
    assert len(tw) == 1 and tw[0]["ext"]["file"] == "004-section-4.md"
    assert tw[0]["ext"]["same_text_as"].endswith("001-section-1.md")
    assert "dup_of" not in tw[0]["ext"]
    assert tw[0]["segments"] == divs[[k for k in divs if k.startswith("001")][0]]["segments"]


def test_labels_only_from_bytes(tmp_path):
    root, rel = make(tmp_path)
    one, tid, st = emit(root, rel)
    texts = {}
    for n in one["node"]:
        if n.get("label_raw"):
            assert n["label_source"] == "text"


def test_deterministic(tmp_path):
    root, rel = make(tmp_path)
    a = emit(root, rel)
    b = emit(root, rel)
    assert a[1] == b[1]
    assert [n["node_key"] for n in a[0]["node"]] == [n["node_key"] for n in b[0]["node"]]


def test_change_one_byte_changes_tree(tmp_path):
    root, rel = make(tmp_path)
    a = emit(root, rel)[1]
    p = os.path.join(root, rel, "003-section-3.md")
    open(p, "ab").write(b"x")
    assert emit(root, rel)[1] != a


def test_guard_folders_emit_and_tax_title_flagged():
    g = ownership.Guard(["t:xx"])
    assert g(dict(unit="t:xx", path="acts/a", title="Marriage Act"), None, True)[0] == "emit"
    assert g(dict(unit="t:xx", path="acts/b", title="Income Tax Act"), None, True) == (
        "emit", {"tax_profile_candidate": True, "rule": "tax_title"})
    assert g(dict(unit="t:yy", path="acts/a", title="Marriage Act"), None, True)[0] == "held"


def test_index_row_has_no_twin_explanation_now_twins_are_read():
    st = dict(provisions=77, preamble=0, toc_entries=0, annexes=2, twin_files=35)
    assert "explanation" not in run.index_row("2:xx", "acts/a", "w:2:xx/acts/a", 114, st)


def test_index_row_explains_signature_blocks_only_when_they_close_the_gap():
    st = dict(provisions=40, preamble=1, toc_entries=0, annexes=1, signature=2)
    row = run.index_row("2:xx", "acts/a", "w:2:xx/acts/a", 44, st)
    assert "2 closing or signature blocks" in row["explanation"]
    assert "explanation" not in run.index_row("2:xx", "acts/a", "w:2:xx/acts/a", 45, st)
    assert "explanation" not in run.index_row("2:xx", "acts/a", "w:2:xx/acts/a", 44, dict(st, signature=0))


def test_pack_roundtrip_keeps_digest_and_stats(tmp_path):
    from compiler.frontends.repo_prov import pack
    from glcv.bundle import Bundle
    b = Bundle({"run": "x"}, {"tree": [{"tree_id": "t:1"}], "node": [{"k": 1}, {"k": 2}]},
               {keys_sha(b"abc"): b"abc", keys_sha(b"\x00\xff"): b"\x00\xff"})
    p = str(tmp_path / "s00")
    b.save(p)
    open(p + "/stats.jsonl", "w").write('{"id": "a"}\n')
    d = Bundle.load(p).digest()
    pack.pack(p, d)
    assert sorted(os.listdir(p + "/blobs")) == ["blobs.tar.gz"]
    assert pack.check(p) == []
    assert pack.load(p).digest() == d
    assert open(p + "/stats.jsonl").read() == '{"id": "a"}\n'
    q = str(tmp_path / "u")
    pack.unpack(p, q)
    assert Bundle.load(q).digest() == d
    z = open(p + "/blobs/blobs.tar.gz", "rb").read()      # deterministic: packing again gives the same bytes
    pack.unpack(p, str(tmp_path / "v")); pack.pack(str(tmp_path / "v"), d)
    assert open(str(tmp_path / "v") + "/blobs/blobs.tar.gz", "rb").read() == z


def keys_sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


def test_folder_without_provision_files_is_held_not_error(tmp_path):
    d = tmp_path / "corpus" / "acts" / "title-only"
    d.mkdir(parents=True)
    (d / "title.md").write_text("# Title only\n")
    e = dict(root=str(tmp_path / "corpus"), unit="n:xx", config={})
    assert run.act_files(e, "acts/title-only") == []
    rec = dict(unit="n:xx", act="acts/title-only", path="acts/title-only", root=e["root"], title="T",
               work="w:n:xx/acts/title-only", expression="current", holding="n:xx",
               retrieved_from="file:x", read_root=e["root"], licence=None, official_url=None, commit=None)
    out = {}
    folder.emit_act(out, rec, keys, "t", {}, {})          # no IndexError on an empty root
    assert [n["segments"] for n in out["node"]] == [[]]


def test_no_commit_release_or_time_is_rejected(tmp_path):
    # every held repository unit carries its corpus commit; a record with none gets no invented
    # retrieval time, so the harness rejects it (C01_acquisition)
    root, rel = make(tmp_path)
    r = rec(root, rel)
    r["commit"] = None
    one = {}
    folder.emit_act(one, r, keys, "dev", {})
    v = run.verify_one(one, "dev")
    assert v["validator"] == "fail" and "C01_acquisition" in v["failed_checks"], v
