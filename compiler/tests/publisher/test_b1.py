"""B1 sample rule and count check (compiler/frontends/publisher/b1.py)."""
import hashlib
import random
from compiler.frontends.publisher import b1


def test_draw_is_order_free_and_the_reader_redraw():
    ids = ["c:%d" % i for i in range(500)]
    a = b1.draw(ids, n=20, seed=7)
    assert a == b1.draw(list(reversed(ids)) + ids[:5], n=20, seed=7)
    assert a == sorted(a) and len(a) == 20
    # the harness reader (glcv.baseline.bundle_row) redraws random.Random(seed).sample(eligible, n)
    # from the bundle's eligible list, which b1 writes in id order
    assert a == sorted(random.Random(7).sample(sorted(ids), 20))


def test_draw_int_seed_of_the_bundle():
    assert isinstance(b1.SEED, int)


def test_draw_seed_changes_sample_and_small_pool():
    ids = ["c:%d" % i for i in range(500)]
    assert b1.draw(ids, n=20, seed=1) != b1.draw(ids, n=20, seed=2)
    assert b1.draw(ids[:3], n=20) == sorted(ids[:3])


def test_list_hash_known_answer():
    assert b1.list_hash(["a", "b"]) == hashlib.sha256(b"a\nb\n").hexdigest()
    assert b1.list_hash([]) == hashlib.sha256(b"").hexdigest()


def test_count_check_lists_exceptions_and_skips_unstated():
    st = [dict(collection="x", id="1", stated=3, provisions=3),
          dict(collection="x", id="2", stated=4, provisions=2),
          dict(collection="y", id="3", stated=None, provisions=7)]
    c = b1.count_check(st)
    assert (c["trees"], c["stated"], c["equal"], c["no_stated_count"]) == (3, 2, 1, 1)
    assert c["ratio"] == 0.5
    assert c["exceptions"] == [dict(id="x:2", stated=4, provisions=2)]
    assert c["by_collection"]["y"] == dict(trees=1, stated=0, equal=0)


def test_count_check_none_stated_has_no_ratio():
    assert b1.count_check([dict(collection="y", id="3", stated=None, provisions=1)])["ratio"] is None


def test_pick_seed_skips_draws_without_stated_ids_and_is_deterministic():
    ids = ["c:%03d" % i for i in range(300)]
    st = {"c:007"}
    sd, tried = b1.pick_seed(ids, st, seed0=100, n=10, tries=500)
    # every seed before the chosen one drew no stated id; the chosen one drew at least one
    assert [s for s, _ in tried] == list(range(100, sd + 1))
    assert all(g == 0 for _, g in tried[:-1]) and tried[-1][1] >= 1
    assert "c:007" in b1.draw(ids, 10, sd)
    assert (sd, tried) == b1.pick_seed(ids, st, seed0=100, n=10, tries=500)
    # the first seed is kept when its draw already holds a stated id
    first = b1.draw(ids, 10, 100)[0]
    assert b1.pick_seed(ids, {first}, seed0=100, n=10) == (100, [(100, 1)])


def test_pick_seed_gives_up_when_nothing_is_stated():
    import pytest
    with pytest.raises(ValueError):
        b1.pick_seed(["c:1", "c:2", "c:3"], set(), seed0=1, n=2, tries=3)


def test_precommitted_first_seed():
    assert b1.SEED0 == 20261216005 and b1.SEED_LABEL == "glc-f-publisher/B1/5"


def test_precommitted_hashes_are_pinned():
    for h in (b1.PRECOMMIT_SHA256, b1.ELIGIBLE_SHA256, b1.STATED_SHA256):
        assert len(h) == 64 and int(h, 16) >= 0
    assert b1.list_hash(["a", "b"]) == hashlib.sha256(b"a\nb\n").hexdigest()
