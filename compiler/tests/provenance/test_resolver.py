"""pf-resolver/1 on real cases from both trace audits (17 Dec 2026): value-only theorems, a bullet item
whose recorded offset is 2 characters off, Devanagari text (characters != bytes), a whole-act node
with a repeated quote, a folder move, a dropped ~N duplicate, the idx-fix corrected copy, an amendment."""
import copy

import pytest

from compiler.provenance.model import AMBIGUOUS, INVALID, MISSING, RESOLVED, STALE, quote_key, sha256_hex
from compiler.provenance.produce import place_for, record
from compiler.provenance.resolver import char_span, resolve_key, resolve_place, resolve_record
from compiler.provenance.urls import url_class

from .fixture import RELEASE, FixtureSource, node, real_nodes

NODES, CASES = real_nodes()


def src_of(*ids, **kw):
    return FixtureSource([node(NODES, t, p) for t, p in ids], **kw)


def rec(places, kind="lean_theorem", aid="X.thm"):
    return record(kind, aid, "glc@0:formal/X.lean", "0" * 64, RELEASE, places)


# ---- value-only theorems: one theorem, many places; every place is listed and resolves -------------------
def test_value_only_theorem_lists_every_place():
    spans = CASES["value_only"]["spans"]
    src = src_of(*[("national", p) for p, _, _ in spans])
    places = []
    for prov, sp, words in spans:
        pk = src.key("national", prov)
        text = node(NODES, "national", prov)["text"]
        i = text.index(words)                       # the quote starts at the item (span[1] of the old record)
        assert i == sp[1]
        places.append(place_for(src, pk, "national", "ro", chars=(i, i + len(words))))
    r = resolve_record(rec(places, aid=CASES["value_only"]["theorem"]), src)
    assert r["status"] == RESOLVED and len(r["places"]) == 3
    assert {p["node"]["prov_id"] for p in r["places"]} == {p for p, _, _ in spans}
    # the theorem name alone (today's form) names no place
    assert resolve_record(rec([], aid=CASES["value_only"]["theorem"]), src)["status"] == INVALID
    # the same place listed twice is refused
    assert resolve_record(rec(places + places[:1]), src)["status"] == INVALID
    # a place without its span is refused
    bad = copy.deepcopy(places)
    del bad[1]["span"]
    r = resolve_record(rec(bad), src)
    assert r["status"] == INVALID and "missing:span" in r["places"][1]["reasons"]


# ---- bullet-rendered list item: the old offset is 2 characters off; char offsets are not bytes ----------
def test_bullet_item_exact_bytes_only():
    prov = "arrete/mobilite-transports/2017/2017013450#art:11"
    src = src_of(("national", prov))
    text, words, sp = node(NODES, "national", prov)["text"], CASES["bullet"]["words"], CASES["bullet"]["span_chars"]
    i = text.index(words)
    assert i == sp[1] - 2 and words.startswith("- 11.")          # the audit's "off by indentation" class
    good = place_for(src, src.key("national", prov), "national", "be", chars=(i, i + len(words)))
    r = resolve_place(good, src)
    assert r["status"] == RESOLVED and r["quote"].startswith("- 11. véhicule")
    assert good["span"]["start"] != i                             # non-ASCII before: bytes differ from characters
    moved = copy.deepcopy(good)                                   # the recorded (wrong) offset, same quote hash
    moved["span"]["start"], moved["span"]["end"] = char_span(text, sp[1], sp[1] + len(words))
    assert resolve_place(moved, src)["status"] == INVALID
    asis = copy.deepcopy(good)                                    # character offsets written as bytes
    asis["span"]["start"], asis["span"]["end"] = i, i + len(words)
    assert resolve_place(asis, src)["status"] == INVALID
    # the quote key keeps punctuation: the words without the bullet are another quote
    assert quote_key(words) != quote_key(words[2:])
    if url_class(node(NODES, "national", prov)["official_url"]) == "mirror":
        assert r["url_class"] == "mirror"


# ---- Devanagari (Constitution of India, art. 378A, Hindi text held as ~2) -----------------------------------
def test_devanagari_bytes_and_tilde_alias():
    prov = "constitution#art:378a~2"
    src = src_of(("national", prov))
    text = node(NODES, "national", prov)["text"]
    q = "आंध्र प्रदेश विधान सभा"
    i = text.index(q)
    p = place_for(src, src.key("national", prov), "national", "in", chars=(i, i + len(q)))
    assert p["span"]["end"] - p["span"]["start"] == len(q.encode("utf-8")) > len(q)
    assert resolve_place(p, src)["status"] == RESOLVED
    bad = copy.deepcopy(p)
    bad["span"]["start"], bad["span"]["end"] = i, i + len(q)
    assert resolve_place(bad, src)["status"] == INVALID          # inside a UTF-8 sequence or other bytes
    assert "~2" not in p["address"] and "#art:378a" in p["address"]
    r = resolve_key("constitution#art:378a~2", src, level="national", unit="in")
    assert r["status"] == RESOLVED and r["provision_key"] == p["provision_key"] and r["via_alias"]["scheme"] == "lint-prov"
    assert resolve_key("in|constitution#art:378a~2", src)["provision_key"] == p["provision_key"]


# ---- whole-act node: a whole-provision claim, and a quote that occurs twice ------------------------------
def test_whole_act_node_and_repeated_quote():
    prov = "regulator/cu/2006/cr-7-t#text"
    src = src_of(("national", prov))
    pk = src.key("national", prov)
    whole = place_for(src, pk, "national", "cz")
    assert whole["role"] == "whole" and whole["span"]["start"] == 0
    assert resolve_place(whole, src)["status"] == RESOLVED
    text = node(NODES, "national", prov)["text"]
    q = "4. dodatek"
    a = text.index(q)
    b = text.index(q, a + 1)
    guessed = place_for(src, pk, "national", "cz", chars=(a, a + len(q)))       # a span found by searching
    r = resolve_place(guessed, src)
    assert r["status"] == AMBIGUOUS and len(r["candidates"]) == 2
    assert resolve_place(dict(guessed, span_basis="first_occurrence"), src)["status"] == INVALID
    pa = place_for(src, pk, "national", "cz", chars=(a, a + len(q)), span_basis="recorded")
    pb = place_for(src, pk, "national", "cz", chars=(b, b + len(q)), span_basis="reader_position")
    assert resolve_place(pa, src)["status"] == resolve_place(pb, src)["status"] == RESOLVED
    assert pa["quote_key"] == pb["quote_key"]
    src.records = [rec([pa], aid="A"), rec([pb], aid="B")]
    r = resolve_key(pa["quote_key"], src)
    assert r["status"] == AMBIGUOUS and len(r["candidates"]) == 2
    src.records = [rec([pa], aid="A")]
    r = resolve_key(pa["quote_key"], src)
    assert r["status"] == RESOLVED and r["span"]["start"] == pa["span"]["start"]


# ---- a folder move (argentina-law, 17 Dec layout): same key, same snapshot, record still resolves --------
def test_folder_move_keeps_key_and_snapshot():
    old, new = CASES["moved"]["old"], CASES["moved"]["new"]
    before = FixtureSource([node(NODES, "national", old)], layout_new={("ar", new): old})
    pk = before.key("national", old)
    p = place_for(before, pk, "national", "ar", start=0, end=10)
    moved_node = dict(node(NODES, "layout-new", new), tree="national")
    after = FixtureSource([moved_node], prior=before)
    assert after.key("national", new) == pk
    assert before.current_snapshot("national", "ar") == after.current_snapshot("national", "ar")
    r = resolve_place(p, after)
    assert r["status"] == RESOLVED and r["node"]["prov_id"] == new
    assert resolve_key("national/ar|" + new, before)["provision_key"] == pk      # layout-new alias, before the move
    assert resolve_key("national/ar|" + old, before)["provision_key"] == pk
    assert resolve_key("national/ar|" + old, after)["status"] == MISSING            # the old folder id is gone, never re-pointed
    assert resolve_place(dict(p, address="leg:ar/h:000000000000000000000000#art:9"), after)["status"] == INVALID


# ---- a parser fix drops the empty first art:19 and renames art:19~2 to art:19 ----------------------------
def test_dropped_duplicate_never_repoints():
    a, b = "sb/1997/67#art:19", "sb/1997/67#art:19~2"
    gen1 = src_of(("national", a), ("national", b))
    p_empty, p_text = gen1.key("national", a), gen1.key("national", b)
    assert p_empty != p_text
    cite = place_for(gen1, p_text, "national", "cz", start=0, end=30)
    empty = place_for(gen1, p_empty, "national", "cz")
    fixed = dict(node(NODES, "national", b), prov_id=a)
    gen2 = FixtureSource([fixed], prior=gen1)
    assert gen2.key("national", a) == p_text                       # kept by words + label path
    snap2 = gen2.current_snapshot("national", "cz")
    r = resolve_place(dict(cite, snapshot=snap2), gen2)
    assert r["status"] == RESOLVED and r["node"]["prov_id"] == a
    assert resolve_place(dict(empty, snapshot=snap2), gen2)["status"] == MISSING     # never moved onto other words
    assert resolve_key(b, gen2, level="national", unit="cz")["status"] == MISSING
    assert resolve_record(rec([cite]), gen2)["status"] == MISSING    # old snapshot no longer registered
    gen2b = FixtureSource([fixed], prior=gen1, older_snapshots=[(cite["snapshot"], "national", "cz")])
    r = resolve_place(cite, gen2b)
    assert r["status"] == RESOLVED and r["reasons"]                 # registered older snapshot, same words


# ---- idx-fix: the corrected private copy has its own snapshot and can never pass as the national index ----
def test_idx_fix_snapshot_is_its_own():
    prov = "legislacao/aviso/1987/418822#art:3"
    src = src_of(("national", prov), ("idx-fix", prov))
    pk = src.key("national", prov)
    fx = place_for(src, pk, "idx-fix", "pt", chars=(0, 20))
    assert resolve_place(fx, src)["status"] == RESOLVED
    with pytest.raises(ValueError):                                 # byte 20 is inside a character
        place_for(src, pk, "idx-fix", "pt", start=0, end=20)
    assert fx["snapshot"] != src.current_snapshot("national", "pt")
    r = resolve_place(dict(fx, level="national"), src)              # the idx-fix proof citing the national index
    assert r["status"] == INVALID and "idx-fix/pt" in r["reasons"][0]
    r = resolve_place(dict(fx, level="national", snapshot=src.current_snapshot("national", "pt")), src)
    assert r["status"] == STALE                                     # those words are not the national words


# ---- an amendment: the words change, the key stays, the work is STALE until re-checked -------------------
def test_amendment_is_stale_never_silent():
    prov = CASES["value_only"]["spans"][0][0]
    gen1 = src_of(("national", prov))
    pk = gen1.key("national", prov)
    p = place_for(gen1, pk, "national", "ro", start=0, end=40)
    amended = dict(node(NODES, "national", prov))
    amended["text"] = amended["text"] + " (modificat)"
    amended["text_sha256"] = sha256_hex(amended["text"].encode())
    gen2 = FixtureSource([amended], prior=gen1, older_snapshots=[(p["snapshot"], "national", "ro")])
    assert gen2.key("national", prov) == pk
    assert resolve_place(p, gen2)["status"] == STALE


# ---- one provision held twice in one unit (consolidated + as enacted) ------------------------------------
def test_two_holdings_one_key():
    old = CASES["moved"]["old"]
    n1 = node(NODES, "national", old)
    n2 = dict(n1, prov_id="saadoskokoelma/" + old)                  # same act folder name, same words
    src = FixtureSource([n1, n2])
    pk = src.key("national", old)
    assert src.key("national", n2["prov_id"]) == pk
    assert resolve_key(pk, src)["status"] == AMBIGUOUS
    with pytest.raises(ValueError):                                 # a producer must not pick one of the two
        place_for(src, pk, "national", "ar", start=0, end=10)
    r = resolve_place(_place_two(src, pk), src)
    assert r["status"] == RESOLVED and len(r["also_held"]) == 1


def _place_two(src, pk):
    o = sorted(src.occurrences(pk), key=lambda x: x["prov_id"])[0]
    one = FixtureSource([dict(n, prov_id=o["prov_id"]) for n in src.nodes[:1]])
    p = place_for(one, one.key("national", o["prov_id"]), "national", "ar", start=0, end=10)
    return dict(p, provision_key=pk, address=o["address"], snapshot=src.current_snapshot("national", "ar"))


# ---- what never names a place ------------------------------------------------------------------------------
def test_hashes_alone_never_name_a_place():
    prov = CASES["moved"]["old"]
    src = src_of(("national", prov))
    n = node(NODES, "national", prov)
    assert resolve_key(n["text_sha256"], src)["status"] == INVALID
    p = place_for(src, src.key("national", prov), "national", "ar")
    for k in (p["expression_key"], p["snapshot"], RELEASE):
        assert resolve_key(k, src)["status"] == INVALID
    assert resolve_key("p:0000000zz", src)["status"] in (INVALID, MISSING)
    assert resolve_key(prov, src)["status"] == INVALID              # a bare prov_id needs its level/unit or cc


@pytest.mark.parametrize("field", ["provision_key", "address", "expression_key", "text_sha256", "snapshot", "level",
                                   "unit", "span", "quote_sha256", "quote_key"])
def test_every_required_field(field):
    prov = CASES["moved"]["old"]
    src = src_of(("national", prov))
    p = place_for(src, src.key("national", prov), "national", "ar", start=0, end=10)
    assert resolve_place(p, src)["status"] == RESOLVED
    del p[field]
    r = resolve_place(p, src)
    assert r["status"] == INVALID and "missing:" + field in r["reasons"]
