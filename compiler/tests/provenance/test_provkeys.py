"""Provenance keys (compiler/provenance/provkeys.py; SPEC.md v1.1 of the provenance fix)."""
import pytest

from compiler.provenance import model, provkeys as pk
from compiler.ids.canon import IdentityError, is_key, is_minted
from compiler.ids.registry import Registry

META = {"cc": "ro"}


def _unit(prefix, urls=None):
    """Three acts of one unit held under the folder `prefix`."""
    urls = urls or {}
    acts = [{"act_id": prefix + "/lege/2001/1", "title": "Lege din 1 ianuarie 2001 privind ceva anume",
             "official_url": urls.get("a", "https://legislatie.just.ro/Public/DetaliiDocument/100")},
            {"act_id": prefix + "/anexa/x/anexa-2", "title": "Anexa", "official_url": None},
            {"act_id": prefix + "/hg/2002/2", "title": "Hotarare din 2 februarie 2002 privind altceva",
             "official_url": "https://legislatie.just.ro/"}]
    provs = [{"prov_id": prefix + "/lege/2001/1#art:1", "act_id": prefix + "/lege/2001/1", "seq": 1,
              "path": ["art:1"], "text": "Prezenta lege  stabileste\ncadrul."},
             {"prov_id": prefix + "/lege/2001/1#art:2", "act_id": prefix + "/lege/2001/1", "seq": 2,
              "path": ["art:2"], "text": "Alt text."},
             {"prov_id": prefix + "/anexa/x/anexa-2#art:1", "act_id": prefix + "/anexa/x/anexa-2", "seq": 1,
              "path": ["art:1"], "text": "Text de anexa."},
             {"prov_id": prefix + "/anexa/x/anexa-2#art:1~2", "act_id": prefix + "/anexa/x/anexa-2", "seq": 2,
              "path": ["art:1"], "text": "Alt text de anexa."},
             {"prov_id": prefix + "/hg/2002/2#art:1", "act_id": prefix + "/hg/2002/2", "seq": 1,
              "path": ["art:1"], "text": "Se aproba."}]
    return acts, provs


def _keys(rows):
    return {r["prov_id"].split("/", 1)[1]: r["address"] for r in rows}


def test_folder_move_keeps_every_address():
    a1, p1 = _unit("old")
    a2, p2 = _unit("new/layout/deeper")
    r1 = pk.unit_addresses("national", META, a1, p1)
    r2 = pk.unit_addresses("national", META, a2, list(reversed(p2)))
    old = {r["prov_id"][len("old/"):]: r["address"] for r in r1}
    new = {r["prov_id"][len("new/layout/deeper/"):]: r["address"] for r in r2}
    assert old == new and len(set(old.values())) == 5
    assert all("old" not in a and "deeper" not in a for a in old.values())


def test_act_identity_order_and_bases():
    rows = pk.unit_addresses("national", META, *_unit("x"))
    basis = {r["act_id"]: r["act_basis"] for r in rows}
    assert basis["x/lege/2001/1"] == "url"           # document-level official URL
    assert basis["x/hg/2002/2"] == "h"               # landing page refused, long title
    assert basis["x/anexa/x/anexa-2"] == "t"         # short title: words decide
    a = [r for r in rows if r["act_id"] == "x/lege/2001/1"][0]["address"]
    assert a == "leg:ro/url:legislatie.just.ro/Public/DetaliiDocument/100#art:1"


def test_eli_celex_and_shared_url():
    assert pk.official_ident("https://www.legislation.gov.uk/eli/ukpga/2007/3/") == ("eli", "eli:ukpga/2007/3")
    assert pk.official_ident("https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679")[1] == \
        "celex:32016R0679"
    assert pk.official_ident("https://example.gov/laws") is None
    assert pk.official_ident("https://Example.gov/doc?b=2&a=1#x") == ("url", "url:example.gov/doc?a=1&b=2")
    ids = pk.assign_act_idents("ro", [
        {"act_id": "a", "title": "A title that is long enough to count", "official_url": "https://h.ro/d/1"},
        {"act_id": "b", "title": "Another title, also long enough here", "official_url": "https://h.ro/d/1"}])
    assert ids["a"][1] == ids["b"][1] == "h" and "url_shared" in ids["a"][2] and ids["a"][0] != ids["b"][0]


def test_repeated_labels_take_content_suffix_not_order():
    a, p = _unit("x")
    rows = pk.unit_addresses("national", META, a, p)
    ann = sorted(r["address"] for r in rows if r["act_id"] == "x/anexa/x/anexa-2")
    assert all("#art:1~b" in s for s in ann) and ann[0] != ann[1]
    # inserting an earlier duplicate does not shift the others (the ~N defect)
    p2 = p + [{"prov_id": "x/anexa/x/anexa-2#art:1~3", "act_id": "x/anexa/x/anexa-2", "seq": 0,
               "path": ["art:1"], "text": "Inserted first."}]
    rows2 = pk.unit_addresses("national", META, a, p2)
    ann2 = {r["address"] for r in rows2 if r["act_id"] == "x/anexa/x/anexa-2"}
    # the act's text identity (t:) follows its words; the label suffixes do not move
    suf = lambda rs: sorted(s.split("#", 1)[1] for s in rs)
    assert set(suf(ann)) <= set(suf(ann2))


def test_identical_duplicates_are_flagged_positional():
    out = pk.disambiguate([("art:1", "a" * 64), ("art:1", "a" * 64), ("art:2", "b" * 64)])
    assert out[0][0] == "~baaaaaaaaaaaa~1" and out[1][0] == "~baaaaaaaaaaaa~2" and out[2][0] == ""
    assert "positional" in out[0][1]


def test_provision_keys_match_the_registry_replay(tmp_path):
    reg = Registry(str(tmp_path / "r.jsonl"))
    minted = [reg.mint("provision", "first_sighting", "pf-1") for _ in range(40)]
    ours = [k for _, k, _ in pk.mint_in_order(["leg:x/a#%d" % i for i in range(40)])]
    assert minted == ours and all(is_minted(k, "provision") for k in ours)


def test_mint_order_is_content_order():
    a = list(pk.mint_in_order(["leg:b#1", "leg:a#1", "leg:b#1"]))
    assert [x[2] for x in a] == ["leg:a#1", "leg:b#1"] and a[0][0] == 1


def test_expression_and_quote_keys():
    e = pk.expression_key("Prezenta lege  stabileste\ncadrul.")
    assert is_key(e, "pexpr") and e == pk.expression_key("Prezenta lege stabileste cadrul.")
    t = "Art. 5 — anul 2002, luna 9, ziua 31 și ăîș."
    q = pk.find_quote(t, "ziua 31")
    assert q["quote"] == "ziua 31" and t.encode()[q["span"]["start"]:q["span"]["end"]] == b"ziua 31"
    assert q["quote_key"] == pk.quote_key("ziua\n31")       # normalised form re-finds reflowed text
    assert pk.find_quote("a a", "a") is None                # not unique: no span is guessed
    with pytest.raises(IdentityError):
        pk.quote_record("ă", 1, 2)                          # inside a UTF-8 sequence


def test_snapshot_is_path_free_and_content_complete():
    rows = [("art:1", "a" * 64), ("art:2", "b" * 64)]
    s = pk.snapshot_key("national", "ro", rows)
    assert s == pk.snapshot_key("national", "ro", list(reversed(rows)))
    assert s != pk.snapshot_key("national", "ro", [("art:1", "a" * 64), ("art:3", "b" * 64)])
    assert s != pk.snapshot_key("idx-fix", "ro", rows)       # a private copy never passes as the index
    assert s != pk.snapshot_key("national", "ro", [("art:1", "a" * 64), ("art:2", "c" * 64)])


def test_jurisdiction_rules():
    assert pk.jurisdiction("nat2", {"cc": "ad-cclw-x", "parent_cc": "ad"}) == "ad"
    assert pk.jurisdiction("sub", {"cc": "ae-az", "parent_cc": "ae"}) == "ae-az"
    assert pk.jurisdiction("nat2", {"cc": "bn-agc-subsidiary", "parent_cc": None}) == "bn"
    # courts units jud/index/<cc>-courts (CJ1, 18 Dec 2026): the country, as the national unit the rulings left
    assert pk.jurisdiction("jud", {"cc": "in", "level": "courts"}) == pk.jurisdiction("national", {"cc": "in"}) == "in"
    with pytest.raises(IdentityError):
        pk.jurisdiction("nat2", {"cc": "x"})


def test_record_form():
    rec = {"schema": "glc-prov/1",
           "artefact": {"kind": "counted_error", "id": "r:abc", "file": "x@1:y", "file_sha256": "0" * 64},
           "store": "g:" + "1" * 64,
           "places": [{"provision_key": pk.provision_key(7), "address": "leg:ro/h:abc#art:1",
                       "expression_key": pk.expression_key("x"), "text_sha256": "2" * 64,
                       "snapshot": "s:" + "3" * 64, "level": "national", "unit": "ro",
                       "span": {"text_sha256": "2" * 64, "start": 0, "end": 1}, "quote": "x",
                       "quote_sha256": pk.quote_record("x", 0, 1)["quote_sha256"],
                       "quote_key": pk.quote_key("x"), "role": "witness", "official_scope": "act"}]}
    assert pk.check_record(rec) == []
    rec["places"][0]["span_basis"] = "searched"
    assert pk.check_record(rec) == ["place0.span_basis"]
    rec["places"][0]["span_basis"] = "recorded"
    rec["places"][0]["snapshot"] = None
    rec["places"][0]["level"] = "nowhere"
    assert set(pk.check_record(rec)) == {"place0.snapshot", "place0.level"}


def test_streamed_snapshot_equals_the_digest():
    rows = [("art:%d" % i, ("%064x" % (i * 7919))) for i in range(50)] + [("§ 1/ä", "f" * 64)]
    items = sorted((lp + "\x1f" + th).encode("utf-8") for lp, th in rows)
    assert pk.snapshot_key_sorted("sub", "ae-az", len(items), iter(items)) == pk.snapshot_key("sub", "ae-az", rows)
    with pytest.raises(IdentityError):
        pk.snapshot_key_sorted("sub", "ae-az", 2, [b"b", b"a"])


def test_fast_normalisation_is_the_canonical_rule():
    import random
    import re
    from compiler.ids.canon import norm_text
    from compiler.ids.keys import pexpr_key
    ws = [chr(c) for c in range(0x110000) if chr(c).isspace()
          or re.fullmatch("[\t-\r \x85\xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]", chr(c))]
    for c in ws + ["\u001c", "\u200b", "\u180e", "\ufeff"]:
        for s in ("a" + c + c + "b" + c, c + "x", "e\u0301" + c + "\u0301"):
            assert pk.norm_text_fast(s) == norm_text(s)
            assert pk.expression_key(s) == pexpr_key(s)
    rnd = random.Random(7)
    pool = ws + list("abcé\u0301\u00e9ăîşţ§1.") + ["\u001d"]
    for _ in range(3000):
        s = "".join(rnd.choice(pool) for _ in range(rnd.randrange(0, 12)))
        assert pk.norm_text_fast(s) == norm_text(s) and pk.expression_key(s) == pexpr_key(s)


H = "ab" * 32
REFUSALS = [
    ("bad_level", lambda: pk.jurisdiction("sub", {"cc": "ae-az"}),
     lambda: pk.jurisdiction("county", {"cc": "ae-az"})),
    ("no_jurisdiction", lambda: pk.jurisdiction("nat2", {"cc": "x", "parent_cc": "ad"}),
     lambda: pk.jurisdiction("nat2", {"cc": "x"})),
    ("bad_label_path", lambda: pk.label_path(["art:1", "par:2"]), lambda: pk.label_path(["art:1", None])),
    ("bad_address", lambda: pk.address("ro", "h:ab", "art:1"), lambda: pk.address("", "h:ab", "art:1")),
    ("bad_serial", lambda: pk.provision_key(1), lambda: pk.provision_key(0)),
    ("bad_quote", lambda: pk.quote_key("a"), lambda: pk.quote_key(b"a")),
    ("span_range", lambda: pk.quote_record("abc", 0, 3), lambda: pk.quote_record("abc", 0, 4)),
    ("span_boundary", lambda: pk.quote_record("é", 0, 2), lambda: pk.quote_record("é", 1, 2)),
    ("bad_text_hash", lambda: pk.snapshot_key("national", "ro", [("art:1", H)]),
     lambda: pk.snapshot_key("national", "ro", [("art:1", "zz")])),
    ("snapshot_order", lambda: pk.snapshot_key_sorted("sub", "u", 2, [b"a", b"b"]),
     lambda: pk.snapshot_key_sorted("sub", "u", 2, [b"b", b"a"])),
    ("snapshot_count", lambda: pk.snapshot_key_sorted("sub", "u", 2, [b"a", b"b"]),
     lambda: pk.snapshot_key_sorted("sub", "u", 3, [b"a", b"b"])),
    ("bad_sub_unit", lambda: pk.sub_step("par", "(1)"), lambda: pk.sub_step("art", "1")),
    ("bad_sub_step", lambda: pk.sub_step("ind", counted=1), lambda: pk.sub_step("par", "()")),
    ("bad_sub_key", lambda: pk.sub_key(pk.provision_key(1), ["par:1"]), lambda: pk.sub_key(pk.provision_key(1), [])),
    ("bad_sub_address", lambda: pk.sub_address("leg:hr/x#art:1", ["par:1"]), lambda: pk.sub_address("hr/x#art:1", ["par:1"])),
]


@pytest.mark.parametrize("code,control,fault", REFUSALS, ids=[c[0] for c in REFUSALS])
def test_each_refusal_code_is_raised(code, control, fault):
    control()
    with pytest.raises(IdentityError) as e:
        fault()
    assert e.value.code == code


def test_every_refusal_code_has_a_case():
    import ast
    import inspect
    src = ast.parse(inspect.getsource(pk))
    codes = {c.args[0].value for c in ast.walk(src) if isinstance(c, ast.Call)
             and getattr(c.func, "id", None) == "IdentityError" and c.args and isinstance(c.args[0], ast.Constant)}
    assert codes == {c[0] for c in REFUSALS}


def test_text_identity_is_order_and_title_free():
    hs = ["a" * 64, "b" * 64, "c" * 64]
    assert pk.text_ident("ro", hs) == pk.text_ident("ro", list(reversed(hs)))
    assert pk.text_ident("ro", hs) != pk.text_ident("ro", hs[:2])
    assert pk.text_ident("ro", hs) != pk.text_ident("bg", hs)
    a, p = _unit("x")
    p2 = [dict(r, seq=10 - r["seq"]) for r in p]          # the files of each act read in another order
    a2 = [dict(r, title=None) if r["act_id"].endswith("anexa-2") else r for r in a]
    k = lambda rows: {r["prov_id"]: r["address"] for r in rows}
    assert k(pk.unit_addresses("national", META, a, p)) == k(pk.unit_addresses("national", META, a2, p2))


def test_every_level_the_resolver_reads_is_a_valid_level():
    for level in model.LEVELS:                                # idx-fix2, a private corrected copy, was missing here
        rec = {"schema": "glc-prov/1", "artefact": {"kind": "lean_theorem", "id": "T"}, "places": [{"level": level}]}
        assert "place0.level" not in pk.check_record(rec)
