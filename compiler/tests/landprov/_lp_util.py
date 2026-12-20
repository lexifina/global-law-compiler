"""Shared helpers of the landprov regression tests: build one act from in-memory files and read node text."""
UNIT = {"unit": "s:test-x", "part": "sub", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def build(files, stated, single=None, unit="s:test-x", stated_pre=0):
    from compiler.frontends.landprov import adapter
    path = "acts/test/1" + ("/" + single if single else "")
    row = {"act_id": "acts/test/1", "corpus_path": path, "title": "t", "official_url": "https://example.invalid/a",
           "stated": stated, "stated_pre": stated_pre, "single_file": bool(single)}
    return adapter.build_act(dict(UNIT, unit=unit), row, files)


def text(out, n):
    """The node's text: its segment, or the hull of its role-marked pieces and its children's segments."""
    th, s, e = n["segments"][0][:3]
    if n["segments"][0][3] is not None:
        xs = [x for x in n["segments"] if x[0] == th] + [x for c in out["node"] if c["parent_key"] == n["node_key"]
                                                         for x in c["segments"] if x[0] == th]
        s, e = min(x[1] for x in xs), max(x[2] for x in xs)
    return out["_blobs"][th][s:e].decode("utf-8")


def kind(out, k, role=None):
    return [n for n in out["node"] if n["kind"] == k and (role is None or (n.get("ext") or {}).get("role") == role)]
