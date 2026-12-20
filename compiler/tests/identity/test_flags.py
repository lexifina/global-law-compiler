"""Regression tests, one group per tester flag, for compiler/ids. Each test names its flag."""
import pytest

from compiler.ids import canon, keys, spans
from compiler.ids.canon import IdentityError

H = "a" * 64
SPEC = {"schema": H, "adapter": H, "rules": H, "labels": H}
BAD_DAYS = ("2025-02-29", "\u06f2\u06f0\u06f2\u06f4-02-29", "2024-02-29\n", "2024-2-29", 20240229, "")


def code(fn, *a, **k):
    with pytest.raises(IdentityError) as e:
        fn(*a, **k)
    return e.value.code


def tree():
    rid = keys.rendition_key("x:0000001aa", "plain_text", [(H, "identity@1")])
    return keys.tree_key("w:0000001aa", "x:0000001aa", rid, SPEC)


def test_40103_digest_form_is_exact():
    assert canon.is_sha256(H) and canon.is_key("n:" + H, "node")
    for bad in (H + "\n", H[:-1], H.upper(), H + "a", None, 5):
        assert not canon.is_sha256(bad)
    for bad in ("n:" + H + "\n", "t:" + H, "n:" + H[:-1], None):
        assert not canon.is_key(bad, "node")


def test_40105_40112_dates_and_times():
    assert canon.is_date("2024-02-29") and canon.is_utc_time("2026-12-15T18:09:05Z")
    for bad in BAD_DAYS:
        assert not canon.is_date(bad), bad
    for bad in ("2026-12-15T18:09:05Z\n", "2026-13-15T18:09:05Z", "2026-12-15T24:00:00Z",
                "2026-12-15 18:09:05Z", "\u06f2\u06f0\u06f2\u06f6-12-15T18:09:05Z", None):
        assert not canon.is_utc_time(bad), bad


def test_40101_node_path_is_frozen_once():
    t = tree()
    assert keys.node_key(t, iter([2, 7])) == keys.node_key(t, [2, 7]) == keys.node_key(t, (2, 7))
    assert keys.node_key(t, iter([2, 7])) != keys.node_key(t, iter([2, 8]))
    assert keys.node_key(t, iter([])) == keys.node_key(t, [])
    for bad in (iter([0]), [True], [1.0], ["1"], 5, None):
        assert code(keys.node_key, t, bad) == "bad_ord"


def test_40101_other_ordered_parts_are_frozen_once():
    comps = [(H, "identity@1"), ("b" * 64, "strip@2")]
    assert keys.rendition_key("x:1", "plain_text", iter(comps)) == keys.rendition_key("x:1", "plain_text", comps)
    assert keys.rendition_key("x:1", "plain_text", comps) != keys.rendition_key("x:1", "plain_text", comps[::-1])
    assert code(keys.rendition_key, "x:1", "plain_text", iter([])) == "no_components"
    kids = [("point", "b:" + H), ("point", "b:" + "b" * 64)]
    c = keys.content_key("x")
    assert keys.subtree_key(c, "paragraph", iter(kids)) == keys.subtree_key(c, "paragraph", kids)
    assert keys.subtree_key(c, "paragraph", kids) != keys.subtree_key(c, "paragraph", [])
    assert canon.digest("d", iter(["a", "b"])) == canon.digest("d", ["a", "b"]) != canon.digest("d", [])
    text = "one two".encode()
    th = canon.sha256_hex(text)
    assert keys.enacted_text({th: text}, iter([(th, 0, 3), (th, 3, 7)])) == "one two"


def test_40102_10126_page_map_is_frozen_once():
    args = (b"a", b"raw", "read@1", H, "text_layer")
    want = [[1, 0, 1]]
    assert spans.text_record(*args, [(1, 0, 1)])["page_map"] == want
    assert spans.text_record(*args, iter([(1, 0, 1)]))["page_map"] == want
    assert spans.text_record(*args, [iter((1, 0, 1))])["page_map"] == want
    assert code(spans.text_record, *args, iter([])) == "bad_page_map"
    assert code(spans.text_record, *args, 7) == "bad_page_map"
    assert code(spans.text_record, *args, [7]) == "bad_page_map"


def test_10127_page_triples_are_real_integers():
    args = (b"a", b"raw", "read@1", H, "text_layer")
    for bad in ((True, False, True), (0.5, 0, 1), (1.0, 0, 1), (1, 0), (1, 0, 1, 1), ("1", 0, 1),
                (0, 0, 1), (1, 0, 2), (1, 1, 1)):
        assert code(spans.text_record, *args, [bad]) == "bad_page_map", bad
    two = "\u00a7a".encode()
    assert code(spans.text_record, two, b"raw", "read@1", H, "text_layer", [(1, 0, 1), (2, 1, 3)]) == "bad_page_map"
    assert code(spans.text_record, two, b"raw", "read@1", H, "text_layer", [(2, 0, 2), (1, 2, 3)]) == "bad_page_map"
    assert code(spans.text_record, b"a", b"raw", "strip@1", H, "markup_stripped", [(1, 0, 1)]) == "bad_page_map"
    assert spans.text_record(b"a", b"raw", "strip@1", H, "markup_stripped", iter([]))["page_map"] == []


def test_10104_interval_pairs_are_verified_on_both_sides():
    data = "\u00a7a".encode()
    rows = spans.interval_pairs(data, data, [(0, 3, 0, 3)], "equal")
    assert [tuple(r[f] for f in spans.PAIR_FIELDS[2:6]) for r in rows] == [(0, 3, 0, 3)]
    assert spans.interval_pairs(data, data, iter([iter((0, 2, 0, 2))]), "equal")[0]["old_end"] == 2
    for bad in ((0, 3, -3, 3), (0, 4, 0, 4), (0, 1, 0, 1), (1, 3, 1, 3), (0, 0, 0, 0), (2, 1, 2, 1),
                (0, 2, 0, 3), (True, 3, 0, 3), (0.0, 3, 0, 3), (0, 3, 0), (0, 3, 0, 3, 0), "0303", 7):
        assert code(spans.interval_pairs, data, data, [bad], "equal") == "alignment_failed", bad
    assert code(spans.interval_pairs, data, data, 7, "equal") == "alignment_failed"
    assert code(spans.interval_pairs, data, data, [(0, 3, 0, 3)], "") == "alignment_failed"
    assert code(spans.interval_pairs, b"ab", b"ba", [(0, 1, 0, 1)], "equal") == "alignment_failed"


def test_10104_migration_needs_exactly_one_whole_pair():
    old, new = "x \u00a7a y".encode(), "\u00a7a y".encode()
    oh, nh = canon.sha256_hex(old), canon.sha256_hex(new)
    pairs = spans.interval_pairs(old, new, [(2, 7, 0, 5)], "equal")
    texts = {oh: old, nh: new}
    assert spans.migrate_span((oh, 2, 5), pairs, texts) == (nh, 0, 3)
    assert spans.migrate_span((oh, 2, 5), iter(pairs)) == (nh, 0, 3)
    assert code(spans.migrate_span, (oh, 0, 5), pairs) == "unresolved_alignment"
    assert code(spans.migrate_span, (oh, 2, 5), pairs + pairs) == "unresolved_alignment"
    assert code(spans.migrate_span, (oh, 2, 5), []) == "unresolved_alignment"
    assert code(spans.migrate_span, (oh, True, 5), pairs) == "span_not_integer"
    assert code(spans.migrate_span, (oh + "\n", 2, 5), pairs) == "span_unregistered_text"
    assert code(spans.migrate_span, (oh, 2), pairs) == "span_form"
    forged = [dict(pairs[0], new_start=-2, new_end=3)]
    assert code(spans.migrate_span, (oh, 2, 5), forged) == "alignment_failed"
    forged = [dict(pairs[0], new_start=1, new_end=6)]
    assert spans.migrate_span((oh, 2, 5), forged) == (nh, 1, 4)
    assert code(spans.migrate_span, (oh, 2, 5), forged, texts) == "alignment_failed"
    assert code(spans.migrate_span, (oh, 2, 5), [dict(pairs[0], extra=1)]) == "alignment_failed"
    assert code(spans.migrate_span, (oh, 2, 5), [7]) == "alignment_failed"


def test_span_checks_and_character_offsets():
    data = "\u00a7a".encode()
    th = canon.sha256_hex(data)
    assert spans.check_span((th, 0, 2), {th: data}) == "\u00a7".encode()
    assert spans.check_span((th, 3, 3), {th: data}) == b""
    assert code(spans.check_span, (th, 1, 3), {th: data}) == "span_utf8_boundary"
    assert code(spans.check_span, (th, 0, 4), {th: data}) == "span_out_of_range"
    assert code(spans.check_span, (th, False, 2), {th: data}) == "span_not_integer"
    assert code(spans.check_span, (th, 0, 2), {}) == "span_unregistered_text"
    assert code(spans.check_span, (th, 0, 2), {th: data}, "characters") == "span_unit"
    assert spans.chars_to_bytes(data, 1, 2) == (2, 3)
    assert code(spans.chars_to_bytes, data, 1, 3) == "span_out_of_range"
    assert code(spans.chars_to_bytes, data, True, 2) == "span_not_integer"
    assert code(spans.chars_to_bytes, b"\xff", 0, 1) == "not_utf8"


def _stone(**k):
    from compiler.ids import tombstone as t
    args = dict(subject="d" * 64, subject_kind="source", on="2026-01-01", observed_at="2026-01-01T00:00:00Z",
                date_basis="publisher", reason="licence", by=None, text_retained=False)
    args.update(k)
    return t.tombstone(*[args[f] for f in t.FIELDS])


def test_10101_revocation_cannot_be_undone_through_any_reference():
    from compiler.ids.tombstone import Tombstones
    key = "d" * 64
    for route in ("input", "return", "of", "rows"):
        record = _stone()
        ledger = Tombstones()
        result = ledger.add(record)
        candidate = {"input": record, "return": result, "of": ledger.of(key)[0], "rows": ledger.rows[0]}[route]
        candidate["text_retained"] = True
        assert code(ledger.check_served, [key]) == "revoked_text_served", route
        assert ledger.revoked(key)
    ledger.add(_stone(text_retained=True, reason="publisher_removed"))   # a later retaining row reopens nothing
    assert ledger.revoked(key) and len(ledger.of(key)) == 2
    ledger._rows[0] = canon.frozen(dict(_stone(), text_retained=True))   # tampering is noticed, not believed
    assert code(ledger.revoked, key) == "tombstone_changed"


def test_10101_tombstone_rows_are_checked_on_the_way_in():
    from compiler.ids.tombstone import Tombstones
    ledger, good = Tombstones(), _stone()
    assert code(ledger.add, dict(good, text_retained=True)) == "tombstone_changed"
    assert code(ledger.add, dict(good, extra=1)) == "tombstone_changed"
    assert code(ledger.add, [good]) == "tombstone_changed"
    ledger.add(good)
    ledger.add(dict(good))                                # the same row again is not a second row
    assert len(ledger.rows) == 1 and ledger.ids == {good["tombstone_id"]}
    assert code(ledger.check_served, ["d" * 64 + "\n"]) == "bad_source_key"
    assert ledger.check_served(iter(["e" * 64])) is None
    assert ledger.check_extends([good]) is None
    assert code(ledger.check_extends, [_stone(subject="e" * 64)]) == "tombstone_removed"
    assert code(ledger.check_extends, [dict(good, text_retained=True)]) == "tombstone_changed"
    assert code(ledger.check_extends, [7]) == "tombstone_changed"


def test_40105_tombstone_dates_and_subjects():
    for bad in BAD_DAYS:
        assert code(_stone, on=bad) == "tombstone_date", bad
    for bad in ("2026-02-29T00:00:00Z", "2024-01-01T25:77:00Z", "2024-01-01T00:00:00Z\n", "yesterday", None):
        assert code(_stone, observed_at=bad) == "tombstone_observed_at", bad
    assert code(_stone, subject="d" * 64 + "\n") == "tombstone_subject"
    assert code(_stone, subject="p:0000001aa\n", subject_kind="provision", reason="removed") == "tombstone_subject"
    assert code(_stone, subject="w:0000001aa", subject_kind="provision", reason="removed") == "tombstone_subject"
    assert code(_stone, subject_kind="node") == "tombstone_subject"
    assert code(_stone, on=None) == "tombstone_date"
    assert _stone(on=None, date_basis="first_seen_absent")["on"] is None
    assert code(_stone, date_basis="guess") == "tombstone_date_basis"
    assert code(_stone, text_retained=1) == "tombstone_text_retained"
    assert code(_stone, reason="because") == "tombstone_reason"
    assert code(_stone, by="a\nb") == "tombstone_by"
    assert code(_stone, subject="p:0000001aa", subject_kind="provision", reason="repealed") == "tombstone_by"
    assert _stone(subject="p:0000001aa", subject_kind="provision", reason="repealed", by="xx/act/2026/1")["by"]


def test_40118_empty_span_adds_no_word_boundary():
    for value in ("\u7b2c\u5341\u516b\u6761", "\u0627\u0644\u0645\u0627\u062f\u0629", "article", "\u0110i\u1ec1u"):
        data = value.encode()
        m = len(value[:1].encode())
        h, e = keys.text_key(data), keys.text_key(b"")
        texts = {h: data, e: b""}
        cut = [(h, 0, m), (h, m, len(data))]
        assert keys.enacted_text(texts, cut) == value
        assert keys.enacted_text(texts, [cut[0], (e, 0, 0), cut[1]]) == value
        assert keys.enacted_text(texts, [(e, 0, 0), cut[0], (h, m, m), cut[1], (e, 0, 0)]) == value
        assert keys.pexpr_key(keys.enacted_text(texts, [cut[0], (e, 0, 0), cut[1]])) == keys.pexpr_key(value)
    data = b"one two three"
    h = keys.text_key(data)
    # an empty span is checked like any other before it is left out
    assert code(keys.enacted_text, {h: data}, [(h, 0, 3), (H, 0, 0)]) == "span_unregistered_text"
    assert code(keys.enacted_text, {h: data}, [(h, 0, 3), (h, 20, 20)]) == "span_out_of_range"
    # a real gap between two spans stays a word boundary, with or without an empty span in it
    assert keys.enacted_text({h: data}, [(h, 0, 3), (h, 8, 13)]) == "one three"
    assert keys.enacted_text({h: data}, [(h, 0, 3), (h, 5, 5), (h, 8, 13)]) == "one three"
    # no words at all is a legal, empty enacted text (a heading-only or repealed provision)
    assert keys.enacted_text({h: data}, [(h, 4, 4)]) == "" == keys.enacted_text({h: data}, [])


def test_40119_unordered_collections_are_rejected_everywhere():
    data = b"not permitted"
    h = keys.text_key(data)
    kids = [("article", keys.subtree_key(keys.content_key(s), "article", [])) for s in ("first", "last")]
    top = keys.content_key("")
    for form in (set, frozenset):
        assert code(keys.enacted_text, {h: data}, form([(h, 0, 3), (h, 4, 13)])) == "span_form"
        assert code(keys.subtree_key, top, "part", form(kids)) == "bad_child"
        assert code(keys.node_key, tree(), form([1, 2])) == "bad_ord"
        assert code(keys.rendition_key, "x:0000001aa", "plain_text", form([(H, "identity@1")])) == "no_components"
        assert code(canon.digest, "node", form(["a", "b"])) == "bad_part"
        assert code(spans.check_page_map, data, form([(1, 0, 3), (2, 3, 13)])) == "bad_page_map"
        assert code(spans.interval_pairs, data, data, form([(0, 3, 0, 3), (4, 13, 4, 13)]), "m") == "alignment_failed"
    # a mapping, its key and item views, and a bare string are not ordered lists either
    by_kind = dict(kids)
    for bad in (by_kind, by_kind.keys(), by_kind.items(), "ab"):
        assert code(keys.subtree_key, top, "part", bad) == "bad_child"
    assert code(keys.enacted_text, {h: data}, {(h, 0, 3): 1}) == "span_form"
    assert code(keys.node_key, tree(), "12") == "bad_ord"
    # ordered one-pass iterators stay legal and hash exactly like the list
    assert keys.subtree_key(top, "part", iter(kids)) == keys.subtree_key(top, "part", kids)
    assert keys.subtree_key(top, "part", (k for k in kids)) == keys.subtree_key(top, "part", tuple(kids))
    assert keys.subtree_key(top, "part", kids) != keys.subtree_key(top, "part", kids[::-1])
    assert keys.enacted_text({h: data}, iter([(h, 0, 3), (h, 4, 13)])) == "not permitted"
    assert keys.enacted_text({h: data}, [(h, 4, 13), (h, 0, 3)]) == "permitted not"
    assert keys.node_key(tree(), iter([1, 2])) == keys.node_key(tree(), [1, 2])


# ---- flag 10103: the key registry ----
from compiler.ids import registry  # noqa: E402

STONE = canon.hashed_key("tombstone", ["x"])


def test_10103_registry_rows_are_private():
    r = registry.Registry()
    k = r.mint("provision", "first_seen", "1")
    pin, before = r.head(), r.snapshot()
    r.require(k)["kind"] = "work"
    r.rows[0]["kind"] = "work"
    r.keys[k]["kind"] = "work"
    r.head()["seq"] = 7
    assert r.require(k)["kind"] == "provision" and r.snapshot() == before and r.head() == pin
    assert r.verify_against(pin) == pin
    # a change made behind the interface is found when the chain is read again
    r._rows[0] = r._rows[0].replace(b'"provision"', b'"work"')
    assert code(r.verify_against, pin) == "registry_chain"
    assert code(r.snapshot) == "registry_chain"


def test_10103_pin_form_and_append_only():
    r = registry.Registry()
    r.mint("work", "test", 1)
    pin = r.head()
    r.mint("expression", "first_seen", "g")
    r.verify_against(pin)
    r.verify_against({"seq": 0, "hash": registry.GENESIS})
    h = pin["hash"]
    for bad in (None, {}, {"seq": 1}, {"seq": True, "hash": h}, {"seq": "1", "hash": h}, {"seq": -1, "hash": h},
                {"seq": 1.0, "hash": h}, {"seq": 1, "hash": h + "\n"}, dict(pin, extra=1), [1, h]):
        assert code(r.verify_against, bad) == "registry_pin", bad
    assert code(r.verify_against, {"seq": 3, "hash": h}) == "registry_not_append_only"
    assert code(r.verify_against, {"seq": 2, "hash": h}) == "registry_not_append_only"
    other = registry.Registry()
    other.mint("work", "other", 1)
    assert code(other.verify_against, pin) == "registry_not_append_only"


def test_10103_mint_and_retire_arguments():
    r = registry.Registry()
    for bad in (("statute", "first_seen", "1"), (["work"], "first_seen", "1"), ("work", "", "1"), ("work", None, "1"),
                ("work", "first_seen", ""), ("work", "first_seen", None), ("work", "first_seen", True),
                ("work", "first_seen", 1.5), ("work", "first_seen", -1)):
        with pytest.raises(IdentityError):
            r.mint(*bad)
    assert r.head() == {"seq": 0, "hash": registry.GENESIS} and r.snapshot() == b""
    k = r.mint("provision", "first_seen", "1")
    assert canon.is_minted(k, "provision")
    assert code(r.retire, "p:0000009zz", STONE, "2") == "unregistered_key"
    assert code(r.retire, k, "gone", "2") == "bad_retire"
    r.retire(k, STONE, "2")
    assert code(r.retire, k, STONE, "3") == "already_retired"
    assert k in r.retired and r.is_retired(k) and r.require(k, "provision")["key"] == k
    assert code(r.require, k, "work") == "unregistered_key" and r.kind_of(k) == "provision"
    again = r.mint("provision", "first_seen", "3")
    assert again != k and len({k, again} | set(r.keys)) == 2


def _three():
    r = registry.Registry()
    a = r.mint("work", "first_seen", "g1")
    b = r.mint("provision", "first_seen", "g1")
    r.retire(b, STONE, "g2")
    return r, a, b


def test_10103_blob_is_read_strictly_and_replayed():
    r, a, b = _three()
    blob = r.snapshot()
    again = registry.from_blob(blob)
    assert again.snapshot() == blob and again.head() == r.head() and again.is_retired(b)
    assert again.mint("work", "first_seen", "g3") not in (a, b)
    lines = blob.split(b"\n")[:-1]
    row = canon.thawed(lines[1])
    faults = {
        "cut": blob[:-1], "blank": blob + b"\n", "spaces": blob.replace(b'":', b'": ', 1),
        "dropped": b"\n".join(lines[1:]) + b"\n", "reordered": b"\n".join([lines[1], lines[0], lines[2]]) + b"\n",
        "edited": blob.replace(b'"first_seen"', b'"split"', 1), "twice": blob + lines[1] + b"\n",
        "not_json": blob + b"{\n", "not_a_row": blob + b"[1]\n", "bom": b"\xef\xbb\xbf" + blob,
        "float": blob.replace(b'"seq":1}', b'"seq":1.0}', 1), "str": blob.decode(),
        "bool_seq": canon.frozen(dict(canon.thawed(lines[0]), seq=True)) + b"\n",
        "extra_field": canon.frozen(dict(row, note="x")) + b"\n", "crlf": blob.replace(b"\n", b"\r\n"),
    }
    for name, bad in faults.items():
        assert bad != blob, name
        with pytest.raises(IdentityError) as e:
            registry.from_blob(bad)
        assert e.value.code in ("registry_blob", "registry_row", "registry_chain", "key_reused",
                                "key_not_minted_here", "bad_retire", "registry_op"), name


def test_10103_file_round_trip(tmp_path):
    p = str(tmp_path / "registry.jsonl")
    r = registry.Registry(p)
    a = r.mint("work", "first_seen", "g1")
    r.retire(a, STONE, "g2")
    again = registry.Registry(p)
    assert again.snapshot() == r.snapshot() == open(p, "rb").read() and again.head() == r.head()
    with open(p, "ab") as f:
        f.write(b'{"op":"mint"}\n')
    with pytest.raises(IdentityError):
        registry.Registry(p)


def test_10103_successor_is_true_or_false_only():
    r, a, b = _three()
    prev = r.snapshot()
    r.mint("expression", "first_seen", "g3")
    new = r.snapshot()
    assert registry.is_successor(prev, new) is True and registry.is_successor(prev, prev) is True
    assert registry.is_successor(b"", new) is True and registry.is_successor(b"", b"") is True
    assert registry.is_successor(new, prev) is False
    fork = registry.from_blob(prev)
    fork.mint("work", "first_seen", "g3")
    assert registry.is_successor(prev, fork.snapshot()) is True and registry.is_successor(new, fork.snapshot()) is False
    for bad in (None, "x", 5, new[:-1], new + b"x\n", [new]):
        assert registry.is_successor(prev, bad) is False and registry.is_successor(bad, new) is False
    assert registry.mark(new) == {"registry_snapshot": canon.sha256_hex(new), "registry_rows": 4,
                                  "registry_head": r.head()["hash"]}
