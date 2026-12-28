"""Audit cards (P6: 50 independent cards each for Portugal and Switzerland): seeded, order-free sample, byte-exact spans."""
import hashlib, json, os


def _shard(root, court, shard, docs):
    d = root / court / shard
    (d / "tables").mkdir(parents=True); (d / "blobs").mkdir()
    st, nodes, refs, decs = [], [], [], []
    for i, text in enumerate(docs):
        b = text.encode("utf-8"); sha = hashlib.sha256(b).hexdigest(); tid = f"t:{court}{shard}{i}"
        (d / "blobs" / sha).write_bytes(b)
        st.append(dict(id=f"{shard}{i}", tree_id=tid, source_sha256=sha, held_form="full_text"))
        decs.append(dict(decision_id=f"{court}/{shard}{i}", tree_id=tid, decision_date="2020-01-01"))
        s = b.index("Fundamentação".encode()); a = b.index(b"artigo 13.")
        nodes += [dict(tree_id=tid, node_key=f"n:{tid}r", parent_key=None, kind="decision", ord=1, segments=[[sha, 0, len(b), None]]),
                  dict(tree_id=tid, node_key=f"n:{tid}f", parent_key=f"n:{tid}r", kind="reasoning", ord=2, segments=[[sha, s, len(b), None]]),
                  dict(tree_id=tid, node_key=f"n:{tid}p", parent_key=f"n:{tid}f", kind="paragraph", ord=3, segments=[[sha, s, len(b), None]])]
        refs.append(dict(from_key=f"n:{tid}p", ref_id=f"ref:{tid}", span=[sha, a, a + len(b"artigo 13.\xc2\xba")], cited_as="article", ext=dict(type="leg")))
    (d / "stats.jsonl").write_text("".join(json.dumps(r) + "\n" for r in st + [dict(id="bad", error="x")]))
    for name, rows in (("node", nodes), ("reference", refs), ("decision", decs)):
        (d / "tables" / f"{name}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    (d / "manifest.json").write_text("{}")


TEXT = "# Acórdão\n\nRELATÓRIO\n\nÉ pedido.\n\nFundamentação\n\nNos termos do artigo 13.º da CRP e da Lei n.º 5/2000, ç.\n"


def test_cards_seeded_and_byte_exact(tmp_path):
    from compiler.frontends.courts.cards import build
    for court in ("pt-tc", "pt-stj"):
        for s in ("s00", "s01"):
            _shard(tmp_path, court, s, [TEXT.replace("pedido", "pedido " + court + s + str(k)) for k in range(3)])
    (tmp_path / "pt-tc" / "s02.tmp").mkdir()
    out = tmp_path / "cards"
    keys = build(str(tmp_path), "pt", str(out), n=6, courts={"pt-tc": 3, "pt-stj": 3})
    assert len(keys) == 6 and [k["court"] for k in keys] == ["pt-tc"] * 3 + ["pt-stj"] * 3
    assert len({k["tree_id"] for k in keys}) == 6
    again = build(str(tmp_path), "pt", str(tmp_path / "c2"), n=6, courts={"pt-tc": 3, "pt-stj": 3})
    assert again == keys
    other = build(str(tmp_path), "pt", str(tmp_path / "c3"), n=6, seed="other", courts={"pt-tc": 3, "pt-stj": 3})
    assert [k["tree_id"] for k in other] != [k["tree_id"] for k in keys]
    md = (out / "pt.md").read_text(encoding="utf-8")
    assert md.count("### Card ") == 6 and "⟦artigo 13.º⟧" in md
    assert "reasoning@" in md and "«Fundamentação" in md
    assert "⟪Lei" in md  # the uncovered trigger after the extracted span
    assert "RELATÓRIO" in md  # heading line no boundary covers
    lines = (out / "pt_key.jsonl").read_text().splitlines()
    assert [json.loads(x) for x in lines] == keys


def test_quota_scaled_to_n(tmp_path):
    from compiler.frontends.courts.cards import build
    for court in ("pt-tc", "pt-stj", "pt-sta"):
        _shard(tmp_path, court, "s00", [TEXT + str(k) for k in range(3)])
    keys = build(str(tmp_path), "pt", str(tmp_path / "o"), n=5)
    assert len(keys) == 5


def test_context_is_read_from_the_text_the_spans_point_into(tmp_path):
    """A source received with CRLF has other offsets than its text; the card shows the text's bytes."""
    from compiler.frontends.courts.cards import build
    _shard(tmp_path, "pt-tc", "s00", [TEXT])
    d = tmp_path / "pt-tc" / "s00"
    raw = TEXT.replace("\n", "\r\n").encode("utf-8")
    src = hashlib.sha256(raw).hexdigest()
    (d / "blobs" / src).write_bytes(raw)
    rows = [json.loads(x) for x in (d / "stats.jsonl").read_text().splitlines()]
    rows[0]["source_sha256"] = src
    (d / "stats.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    keys = build(str(tmp_path), "pt", str(tmp_path / "o"), n=1, courts={"pt-tc": 1})
    md = (tmp_path / "o" / "pt.md").read_text(encoding="utf-8")
    assert "⟦artigo 13.º⟧" in md and "«Fundamentação" in md
    assert keys[0]["source_sha256"] == src
