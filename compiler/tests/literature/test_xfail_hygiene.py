"""Suite invariant (EXP-30230): an expected failure must be reported as one.

pytest 9 reports a non-strict xfail test as XPASS when only its subTest
blocks fail, so a still-reproduced flag reads as fixed. A literature test
marked xfail therefore asserts once, without subTest.
"""
import ast
import pathlib
import unittest

HERE = pathlib.Path(__file__).parent


def offenders():
    found = []
    for path in sorted(HERE.glob('test_*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                marks = ' '.join(ast.unparse(d) for d in node.decorator_list)
                if 'xfail' in marks and 'subTest' in ast.unparse(node):
                    found.append(f'{path.name}::{node.name}')
    return found


class XfailHygiene(unittest.TestCase):
    def test_no_subtest_under_xfail(self):
        self.assertEqual(offenders(), [])

    def test_detector_sees_the_pattern(self):
        src = ('@pytest.mark.xfail(strict=False)\n'
               'def test_x(self):\n    with self.subTest(a=1):\n        pass\n')
        fn = ast.parse(src).body[0]
        self.assertIn('subTest', ast.unparse(fn))
        self.assertIn('xfail', ast.unparse(fn.decorator_list[0]))
