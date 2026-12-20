from glcv import sample

ITEMS = [("i%03d" % i, ("C03", "provision", "uralic" if i % 2 else "germanic")) for i in range(200)]
ST = ("C03", "provision", "uralic")

def test_draw_reproducible_per_stratum_and_excludes():
    a = sample.draw(ITEMS, 30, "s1"); b = sample.draw(ITEMS, 30, "s1")
    assert a == b and len(a) == 2 and all(len(v) == 30 for v in a.values())
    c = sample.draw(ITEMS, 30, "s1", exclude=set(a[ST][:5]))
    assert not set(a[ST][:5]) & set(c[ST])

def test_receipt_has_no_gold():
    r = sample.receipt(sample.draw(ITEMS, 30, "s1"), "s1")
    assert set(r) == {"seed", "strata"} and all(set(s) == {"stratum", "n", "ids_sha256"} for s in r["strata"])

def test_scoring():
    ids = sample.draw(ITEMS, 30, "s1")[ST]
    assert sample.score(ids, None)["state"] == "pending"
    assert sample.score(ids, {i: ["right", "right"] for i in ids})["state"] == "pass"
    v = {i: ["right", "right"] for i in ids}
    for i in ids[:2]: v[i] = ["right", "wrong"]
    assert sample.score(ids, v)["state"] == "fail"       # 28/30 < 29
    v = {i: ["right", "right"] for i in ids}; v[ids[0]] = ["right", "wrong"]
    assert sample.score(ids, v)["state"] == "pass"       # 29/30
    assert sample.score(ids[:20], {i: ["right"] for i in ids[:20]})["state"] == "fail"  # n < 30
