"""A printed repeal placeholder is not merely a short clause ending in a verb."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


POSITIVE = ("Repealed.", "(Repealed)", "Derogado.", "(Derogada)", "Anulado.",
            "Izslēgts", "Zaudējis spēku", "删除", "废止")
NEGATIVE = ("Not repealed.", "is not repealed.", "no derogado.", "no anulada.",
            "Section 42 is repealed.", "Act 7 is repealed.", "No se declara derogado.",
            "nav izslēgts.", "nav zaudējis spēku.", "不得 删除。", "不予 废止。")


def state(adapter, text):
    unit = dict(unit="l:x", part="local", root=None, licence="t", corpus_repo="t",
                retrieved_from="x", commit="0" * 40)
    act = dict(act_id="a", corpus_path="a", title="t", stated=1, stated_pre=0)
    files = {"s-001.md": ("1. " + text + "\n").encode()}
    tree = adapter.build_act(unit, act, files)
    node, = [n for n in tree["node"] if n["kind"] == "provision"]
    return node["state_printed"]


class MarkerPolarity(unittest.TestCase):
    def setUp(self):
        try:
            adapter = frontend("landprov.adapter")
        except ModuleNotFoundError as exc:
            if exc.name == "lawlint":
                self.skipTest("landing engine required")
            raise
        try:
            frontend("landprov.ident")
        except RuntimeError as exc:
            if not str(exc).startswith("compiler.ids is not the pinned identity core"):
                raise
            self.skipTest(str(exc))
        self.adapter = adapter

    def test_state(self):
        for text in POSITIVE:
            with self.subTest(text=text):
                self.assertEqual(state(self.adapter, text), "repealed_marker")

    @known("FLAG-40208")
    def test_negatives(self):
        for text in NEGATIVE:
            with self.subTest(text=text):
                self.assertNotEqual(state(self.adapter, text), "repealed_marker")
