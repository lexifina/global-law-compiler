"""K06 checks the printed citation, not whether an official ID is canonical."""
from tlogb_known import unchanged
import pytest
from types import SimpleNamespace
import unittest


class PrintedCode(unittest.TestCase):
    def check_print(self, code, cut=0):
        from glcv.court import k06_decision_citations
        text = b'ECLI:' + code + b':2021:260421U10C2.20.0, on'
        row = dict(ref_id='r', cited_as='ecli', from_key='n', resolution='ambiguous',
                   span=['t', 0, len(text) - 4 - cut])
        bundle = SimpleNamespace(rows=lambda name: [row] if name == 'reference' else [])
        index = SimpleNamespace(b=bundle, by_key={'n': {}}, text_bytes=lambda _: text,
                                extent=lambda _: [('t', 0, len(text))])
        result = k06_decision_citations(index)
        self.assertEqual(result['den'], 1)
        self.assertEqual(result['ok'], cut == 0, result)

    @pytest.mark.xfail(unchanged('tests/glcv/court.py'), raises=AssertionError, reason='FLAG-20201 on 75039bed')
    def test_de_as_printed_in_nl(self):
        self.check_print(b'DE:BVerwG')

    @pytest.mark.xfail(unchanged('tests/glcv/court.py'), raises=AssertionError, reason='FLAG-20201 on 75039bed')
    def test_transfer(self):
        self.check_print(b'DE:BVerfG')

    @pytest.mark.xfail(unchanged('tests/glcv/court.py'), raises=AssertionError, reason='FLAG-20201 on 75039bed')
    def test_domestic_transfer(self):
        self.check_print(b"NL:RVs")
        self.check_print(b"NL:RVs", cut=2)

    def test_uppercase_control(self):
        self.check_print(b'DE:BVERWG')

    def test_incomplete(self):
        for code in (b'DE:BVERWG', b'DE:BVerwG', b'NL:RVS', b'FR:CCASS'):
            with self.subTest(code=code):
                self.check_print(code, cut=2)
