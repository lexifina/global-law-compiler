"""Recall probe: consecutive line-initial article numbers should have different owners.

Run with sample shard paths as arguments. Candidates need an original-text
check for quoted insertions, contents lists and article-per-file profiles.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest


LABELS = ("Article", "Art.", "Artículo", "Artigo", "Madde", "Pasal", "Điều",
          "Статья", "Стаття", "Член", "Άρθρο", "Հոդված", "მუხლი", "المادة",
          "ماده", "סעיף", "มาตรา", "धारा", "第", "제")
CN = "零一二三四五六七八九十"
RX = re.compile(r"(?im)^[^\S\n#]*(?:#+[ \t]*)?(?:\*\*)?(?P<label>" +
                "|".join(map(re.escape, LABELS)) +
                r")[ \t]*(?:\r?\n[ \t]*)?[(（]?[ \t]*(?P<num>\d{1,6}|[零一二三四五六七八九十百]+)"
                r"[ \t]*(?P<suffix>条|條|조)?(?!\d)")


def number(text):
    if text.isdecimal():
        return int(text)
    if "十" in text and text.count("十") == 1:
        a, b = text.split("十")
        if (not a or a in CN[:10]) and (not b or b in CN[:10]):
            return 10 * (CN.index(a) if a else 1) + (CN.index(b) if b else 0)
    return CN.index(text) if len(text) == 1 and text in CN else None


def runs(raw):
    text = raw.decode()
    last = byte = 0
    groups = collections.defaultdict(list)
    for m in RX.finditer(text):
        lab = m["label"].casefold()
        if lab in ("第", "제") and m["suffix"] not in (("条", "條") if lab == "第" else ("조",)):
            continue
        pos = m.start("label")
        byte += len(text[last:pos].encode())
        last = pos
        groups[lab].append((number(m["num"]), byte))
    for lab, values in groups.items():
        if len(values) >= 3 and all(n == i for i, (n, _) in enumerate(values, 1)):
            yield lab, [pos for _, pos in values]


def owners(offsets, intervals):
    # Prefer the narrowest enclosing provision. A single provision can
    # have several segments; count the owner, not its segment starts.
    result = set()
    for pos in offsets:
        hit = min(((b-a, key) for a, b, key in intervals if a <= pos < b), default=None)
        if hit:
            result.add(hit[1])
    return len(result)


def inspect_shard(path):
    for p in [*reversed(path.parents), path, path/"tables", path/"blobs"]:
        assert p.is_dir() and not p.is_symlink() and not (p/"SEALED.md").exists()
    file = path/"tables"/"node.jsonl"
    assert not file.is_symlink()
    data = collections.defaultdict(lambda: collections.defaultdict(list))
    units = {}
    with file.open() as stream:
        for n in map(json.loads, stream):
            t = n["tree_id"]
            if t not in units:
                units[t] = n.get("ext", {}).get("unit", "?")
            for h, a, b, *_ in n["segments"]:
                intervals = data[t][h]
                if n["kind"] == "provision":
                    intervals.append((a, b, n["node_key"]))
    total = collections.Counter(trees=len(data))
    for i, (t, blobs) in enumerate(data.items()):
        for h, intervals in blobs.items():
            file = path/"blobs"/h
            assert re.fullmatch("[a-f0-9]{64}", h) and not file.is_symlink()
            raw = file.read_bytes()
            assert hashlib.sha256(raw).hexdigest() == h
            total["texts"] += 1
            for lab, offsets in runs(raw):
                count = owners(offsets, intervals)
                total.update(runs=1, labels=len(offsets), owners=count,
                             hits=int(count != len(offsets)))
                print(units[t], i, h[:12], lab, len(offsets), count, *offsets[:4])
    print(path, total, file=sys.stderr)


class TestArticleRuns(unittest.TestCase):
    def test_recall(self):
        for label in LABELS:
            for sep, after in [("\n", "\n"), (" ", " - ")]:
                with self.subTest(label=label, sep=sep):
                    suffix = {"第": "条", "제": "조"}.get(label, "")
                    lines = [(label+sep+(CN[i] if label == "第" else str(i))+
                              suffix+after+"x"*190+"\n").encode() for i in range(1, 5)]
                    raw = b"".join(lines)
                    (_, points), = runs(raw)
                    self.assertEqual(points, [sum(map(len, lines[:i])) for i in range(4)])
                    intervals = list(zip(points, points[1:]+[len(raw)], range(4)))
                    self.assertEqual(owners(points, intervals), 4)
                    self.assertEqual(owners(points, [(0, len(raw), 1)]), 1)
                    self.assertEqual(owners(points, intervals[1:]), 3)

    def test_nonruns(self):
        for text in ["Article 1\nArticle 3\nArticle 4", "第一章\n第二章\n第三章",
                     "Madde 1\nMadde 2\nMadde 3\nMadde 1"]:
            self.assertFalse(list(runs(text.encode())))


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        inspect_shard(Path(arg).absolute())
