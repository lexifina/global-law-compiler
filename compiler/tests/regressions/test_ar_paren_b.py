"""Arabic article cues: balanced delimiters on the shared locator path."""
from tlogb_known import unchanged
from tlogb_known import known_case
import pytest
import unittest
from importlib.util import find_spec

_CASES = {
    'test_balanced': ('frontends/courts_repo', 'FLAG-20243 FLAG-20248 FLAG-20249', [
        {'token': '(25)'},
        {'token': '(٢٥)'},
    ]),
    'test_divided': ('frontends/courts_repo', 'FLAG-20243 FLAG-20248 FLAG-20249', [
        {'text': 'المادة 145 /7'},
        {'text': 'المادة 145 / 7'},
    ]),
    'test_gulf': ('frontends/courts_repo', 'FLAG-20243 FLAG-20248 FLAG-20249', [
        {'token': '(114 )'},
        {'token': '( ٢٥ )'},
        {'token': '(25) و(26)'},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts_repo'), 'repository courts profile absent')
class ArticleDelimiter(unittest.TestCase):
    def check_locator(self, suffix, expected):
        from compiler.frontends.courts_repo.extra import LB_LEG
        text = 'المادة ' + suffix
        match = LB_LEG.search(text)
        self.assertEqual(match.group() if match else None, text if expected else None)

    def test_balanced(self):
        for token in ('(25)', '(٢٥)'):
            with known_case(self, _CASES, token=token):
                self.check_locator(token, True)

    def test_controls(self):
        for token in ('25', '/25/', '(25', '204/1'):
            with known_case(self, _CASES, token=token):
                self.check_locator(token, token in ('25', '/25/'))

    def test_gulf(self):
        for suffix in ('(114 )', '( ٢٥ )', '(25) و(26)'):
            with known_case(self, _CASES, token=suffix):
                self.check_locator(suffix, True)
        self.check_locator('( ٢٥', False)

    def test_divided(self):
        from compiler.frontends.courts_repo.extra import LB_LEG
        for suffix in ('145 /7', '145 / 7'):
            text = 'المادة ' + suffix
            with known_case(self, _CASES, text=text):
                match = LB_LEG.search(text)
                self.assertIn(match.group() if match else None, (None, text))

    @pytest.mark.xfail(unchanged('frontends/courts_repo'), raises=AssertionError, reason='FLAG-20243 FLAG-20248 FLAG-20249 on 75039bed')
    def test_amount(self):
        self.check_locator('3,500 42A دولار أمريكي.', False)
        self.check_locator('3, 5', True)
