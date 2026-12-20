"""A repeated printed label is not necessarily a repeated address."""
import hashlib
import unittest

from test_global_adjacent_quotes import CASES
from tlg_expected import known

try:
    from compiler.tests.shared import absorb
except ModuleNotFoundError as exc:
    if exc.name not in ("compiler.tests.shared", "compiler.tests.shared.absorb"):
        raise
    absorb = None


def repeats(body, contexts):
    first = "Art. 1. " + body + "\n"
    chunks = [first.encode() for _ in contexts]
    raw = b"".join(chunks)
    h = hashlib.sha256(raw).hexdigest()
    rows = [dict(tree_id="T", kind="instrument", node_key="root",
                 segments=[[h, 0, len(raw)]], ext={"lang": "fr-Latn"})]
    start = 0
    for i, ((language, scope), chunk) in enumerate(zip(contexts, chunks)):
        ext = {}
        if language:
            ext["block_lang"] = language
        if scope:
            ext["scope"] = [scope]
        rows.append(dict(tree_id="T", kind="provision", parent_key="root",
                         node_key=str(i), label_raw="Art. 1.", ext=ext,
                         segments=[[h, start, start + len(chunk)]]))
        start += len(chunk)
    return [hit.node_key for hit in absorb.scan_tree(rows, {h: raw}.get)
            if hit.cls == "dup_label" and hit.conf == "high"]


@unittest.skipUnless(absorb, "requires shared absorption screen")
class ParallelScope(unittest.TestCase):
    def test_repeated_in_same_block(self):
        for name, text in CASES.items():
            with self.subTest(name=name):
                for ctx in ((None, None), ("de", None), (None, "ann:1")):
                    self.assertEqual(repeats(text, [ctx, ctx]), ["1"])

    def check_split(self, context):
        for name, text in CASES.items():
            with self.subTest(name=name):
                self.assertEqual(repeats(text, [(None, None), context, context]), ["2"])

    @known("FLAG-40243")
    def test_parallel_language(self):
        self.check_split(("de", None))

    @known("FLAG-40243")
    def test_annex_restart(self):
        self.check_split((None, "ann:1"))

    @known("FLAG-40243")
    def test_quote_restart(self):
        self.check_split((None, "quote:_1"))
