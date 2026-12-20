"""Polish adapter and bundle builder: tree shape, spans, identity, routing, harness."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
from glcv import keys
from glcv.bundle import Bundle
from glcv.checks import run_all
from pl_prov import adapter, ownership
import run_bundle as RB

README = ("# Rozporządzenie Ministra Testowego\n\nDz.U. 2004 nr 21 poz. 86 · "
          "<https://eli.gov.pl/api/acts/DU/2004/86>\n").encode()
PAR18 = "## Rozdział 4\n\n## Przepis końcowy\n\n# § 18.\n\nRozporządzenie wchodzi w życie z dniem 30 czerwca 2004 r.\n".encode()
REP = "# Art. 3.\n\n(uchylony).\n".encode()
OMIT = "# Art. 4.\n\n(pominięty).\n".encode()
AMD = ("# Art. 7.\n\nW ustawie z dnia 18 marca 2008 r. o czymś (Dz. U. poz. 1) wprowadza się "
       "następujące zmiany:\n1) art. 2 otrzymuje brzmienie:\n„Art. 2. Nowy tekst.”;\n"
       "2) w art. 5 uchyla się ust. 3.\n").encode()
PRE = "Mając na uwadze dobro wspólne, stanowi się, co następuje:\n".encode()
A = "rozporzadzenie/2004/86"


def files():
    return [(A + "/par-018.md", PAR18, None), (A + "/art-003.md", REP, None), (A + "/art-004.md", OMIT, None),
            (A + "/art-007.md", AMD, None), (A + "/preambula.md", PRE, None),
            ("rozporzadzenie/2004/87/art-003.md", REP, None),           # same bytes, second path
            (A + "/art-003a.md", REP, None),                            # same label "art:3": collision
            ("ustawa/1992/86/art-001.md", REP, None)]                   # tax-held folder


def bundle(tmp_path):
    b, stats = RB.build(files(), "run-test", {A: README})
    b.save(str(tmp_path / "b"))
    return Bundle.load(str(tmp_path / "b")), stats


def test_readme_info():
    i = adapter.readme_info(README)
    assert i["title"] == "Rozporządzenie Ministra Testowego"
    assert adapter.act_address(A, i) == "leg:pl/du/2004/86"


def test_harness_all_ok(tmp_path):
    b, _ = bundle(tmp_path)
    res, _ = run_all(b)
    bad = {r["check"]: r["examples"] for r in res if not r["ok"]}
    assert not bad, bad
    names = {r["check"]: r for r in res}
    for c in ("C03_replay", "C02_content_model", "C03_counts", "C01_acquisition"):
        assert names[c]["den"] > 0


def test_same_bytes_one_source_two_acquisitions(tmp_path):
    b, _ = bundle(tmp_path)
    h = adapter.sha(REP)
    assert sum(1 for s in b.rows("source") if s["source_sha256"] == h) == 1
    assert sum(1 for a in b.rows("acquisition") if a["source_sha256"] == h) == 3


def test_routing_held_not_parsed(tmp_path):
    b, stats = bundle(tmp_path)
    assert [r["path"] for r in b.manifest["routing"]] == ["ustawa/1992/86/art-001.md"]
    assert all(not s["path"].startswith("ustawa/1992/86") for s in stats)
    for p in ("ustawa/1992/86/art-1.md", "rozporzadzenie/2024/1055/par-1.md", "ustawa/1998/887/art-1.md"):
        assert ownership.default_guard(p, b"")[0] == "held"
    assert ownership.default_guard("ustawa/2001/1/art-1.md", b"")[0] == "emit"


def test_shape_headings_and_state(tmp_path):
    b, stats = bundle(tmp_path)
    by = {s["path"]: s for s in stats}
    t = by[A + "/par-018.md"]["tree_id"]
    ns = [n for n in b.rows("node") if n["tree_id"] == t]
    kinds = [n["kind"] for n in ns]
    assert kinds == ["instrument", "heading", "heading", "provision", "heading"]
    th = ns[0]["text"] if "text" in ns[0] else None
    assert by[A + "/art-003.md"]["state"] == "repealed_marker"
    assert by[A + "/art-004.md"]["state"] == "omitted_by_publisher"
    pre = [n["kind"] for n in b.rows("node") if n["tree_id"] == by[A + "/preambula.md"]["tree_id"]]
    assert pre == ["instrument", "preamble", "recital"]


def test_collision_withholds_key(tmp_path):
    b, stats = bundle(tmp_path)
    by = {s["path"]: s["tree_id"] for s in stats}
    pv = {n["tree_id"]: n for n in b.rows("node") if n["kind"] == "provision"}
    for p in (A + "/art-003.md", A + "/art-003a.md"):
        n = pv[by[p]]
        assert "provision_key" not in n and n["ext"]["identity_pending"] == "address_collision"
    assert pv[by[A + "/art-007.md"]]["ext"]["provision_candidate"].startswith("p:pl-")
    assert pv[by[A + "/art-007.md"]]["ext"]["identity_pending"] == "no_resolver"


def test_effect_spans_decode(tmp_path):
    b, _ = bundle(tmp_path)
    eff = b.rows("effect")
    words = sorted(b.blobs[e["action_span"][0]][e["action_span"][1]:e["action_span"][2]].decode() for e in eff)
    assert words == ["otrzymuje brzmienie", "uchyla się"], words
    for e in eff:
        t, s, x = e["ext"]["acting_span"]
        assert b"otrzymuje" in b.blobs[t][s:x] or b"uchyla" in b.blobs[t][s:x]


def test_deterministic(tmp_path):
    b1, _ = RB.build(files(), "run-test", {A: README})
    b2, _ = RB.build(files(), "run-test", {A: README})
    assert b1.digest() == b2.digest()


def test_act_chunks_cut_at_act_boundaries():
    sel = [("x", "a/1/%d/art-%d.md" % (k, i)) for k, n in ((1, 3), (2, 4), (3, 6)) for i in range(n)]
    ch = RB.act_chunks(sel, 5)
    assert [len(c) for c in ch] == [3, 4, 5, 1]
    assert {adapter.act_of(p) for _, p in ch[0]} == {"a/1/1"}


def test_withhold_cross_shard(tmp_path):
    b, stats = RB.build(files()[:1], "run-test", {A: README}, withhold={A + "/par-018.md"})
    pv = [n for n in b.rows("node") if n["kind"] == "provision"][0]
    assert "provision_key" not in pv and pv["ext"]["identity_pending"] == "address_collision"


def test_heading_child_and_closing_words():
    heading = '# § 1.'.encode()
    for suffix, role in [(b'\n\nBody.', 'closing'), (b'', None), (b'\n...', None)]:
        data = heading + suffix
        b, _ = RB.build([(A + '/par-001.md', data, None)], 'run-test', {A: README})
        p, = [n for n in b.rows('node') if n['kind'] == 'provision']
        h, = [n for n in b.rows('node') if n['kind'] == 'heading']
        assert h['segments'][0][1:] == [0, len(heading), None]
        assert p['segments'][0][1:] == [len(heading) if role else 0, len(data), role]
