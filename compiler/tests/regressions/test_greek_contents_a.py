"""A separate contents list does not supply additional articles."""
import pytest
import unittest


class GreekContents(unittest.TestCase):
    def _check(self, has_contents):
        from compiler.frontends.scripts.b1 import read_marks
        body = "Άρθρο 1\nΑρχή.\nΆρθρο 2\nΤέλος.\n"
        contents = "ΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ\nΆρθρο 1\nΆρθρο 2\nΚΕΙΜΕΝΟ\n"
        prefix = contents if has_contents else ""
        text = (prefix + body).encode()
        marks = read_marks("el-Grek/1", text, "l:gr-local-diavgeia")
        self.assertEqual([a for a, _, lab in marks if lab.kind == "provision"],
                         [text.rindex(f"Άρθρο {i}".encode()) for i in (1, 2)])

    def test_control(self):
        self._check(False)

    @pytest.mark.xfail(reason="FLAG-10250", raises=AssertionError, strict=False)
    def test_contents_before_repeated_article_run(self):
        self._check(True)
