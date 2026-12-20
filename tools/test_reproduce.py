"""Run with python -m unittest discover -s tools -p test_reproduce.py.

The guide tests (class Guide) need the repository around this folder; in a workspace holding only
reproduce.py and this file they are skipped."""
import contextlib
import hashlib
import importlib
import io
import re
import tempfile
import unittest
from pathlib import Path

import reproduce as r

HERE = Path(__file__).resolve().parent
PAGES = HERE.parent / 'docs' / 'reproduce'
PARTS = ('What it does', 'What you need', 'Run it on a small public sample', 'Expected output', 'Scale it up',
         'Limits', 'Where the code lives')


def optional(name):
    try:
        return importlib.import_module(name)
    except ImportError:
        return None


blocks, scan, edb = optional('guide_blocks'), optional('scan_modules'), optional('errors_db')


class Digests:
    def put_file(self, p):
        return hashlib.sha256(p.read_bytes()).hexdigest()


class Reproduction(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)

    def test_filter_and_order(self):
        for rel in ('b.md', '.git/d.md', 'a/b.md', 'a/a.md', 'a/b.txt'):
            path = self.root / rel
            path.parent.mkdir(exist_ok=True)
            path.touch()
        self.assertEqual(r.select(self.root, ['.'], lambda s: s.endswith('.md')),
                         ['a/a.md', 'a/b.md', 'b.md'])

    def test_schema_is_a_build_input(self):
        with self.assertRaisesRegex(ValueError, 'schema/core'):
            r.require_schema(self.root)
        d = self.root / 'schema/core'
        d.mkdir(parents=True)
        for i in range(9):
            (d / f'{i}.txt').touch()
        r.require_schema(self.root)
        (d / '1.txt').unlink()
        with self.assertRaises(ValueError):
            r.require_schema(self.root)

    def test_blob_names_and_order(self):
        for data in (b'x', b'y'):
            (self.root / hashlib.sha256(data).hexdigest()).write_bytes(data)
        paths = sorted(self.root.iterdir())
        index = (paths[0].name + '\n' + paths[1].name + '\n').encode()
        self.assertEqual(r.put_blobs(Digests(), reversed(paths)),
                         {'count': 2, 'index_sha256': hashlib.sha256(index).hexdigest()})
        paths[1].write_bytes(b'z')
        with self.assertRaisesRegex(ValueError, 'wrong blob'):
            r.put_blobs(Digests(), paths)

    def test_check_denominators_and_failures(self):
        rows = [dict(check=n, num=1, den=1, ok=True, examples=[]) for n in r.REQUIRED]
        with contextlib.redirect_stderr(io.StringIO()):
            r.validate(rows + [dict(check='optional', num=0, den=0, ok=True)])
            with self.assertRaisesRegex(ValueError, 'missing or empty'):
                r.validate(rows[1:])
            for changes in (dict(den=0, num=0), dict(num=0), dict(ok=False)):
                with self.subTest(changes=changes), self.assertRaises(ValueError):
                    r.validate([dict(rows[0], **changes)] + rows[1:])


class Guide(unittest.TestCase):
    """The guide pages (docs/reproduce), their links and the small tools they use."""

    def pages(self):
        if not PAGES.is_dir():
            self.skipTest('guide pages not beside this folder')
        return sorted(PAGES.glob('*.md'))

    def test_pages_share_one_structure(self):
        pages = self.pages()
        index = (PAGES.parent / 'REPRODUCE.md').read_text(encoding='utf-8')
        for page in pages:
            with self.subTest(page=page.name):
                text = page.read_text(encoding='utf-8')
                heads = re.findall(r'^## (.+)$', re.sub(r'^```.*?^```', '', text, flags=re.M | re.S), re.M)
                self.assertEqual(heads, list(PARTS))
                self.assertIn(f'(reproduce/{page.name}', index)

    def test_relative_links_resolve(self):
        for page in self.pages() + [PAGES.parent / 'REPRODUCE.md']:
            text = re.sub(r'^```.*?^```', '', page.read_text(encoding='utf-8'), flags=re.M | re.S)
            for target in re.findall(r'\]\(([^)\s]+)\)', text):
                path = target.split('#')[0]
                if not path or re.match(r'[a-z]+:', path) or 'examples/bill-lint' in path:
                    continue
                with self.subTest(page=page.name, link=target):
                    self.assertTrue((page.parent / path).exists())

    def test_bash_blocks_in_order(self):
        if blocks is None:
            self.skipTest('guide_blocks.py not beside this file')
        md = '```bash\necho 1\n```\n```sh\necho no\n```\n```text\n1\n```\n```bash\necho 2\n```\n'
        self.assertEqual(blocks.blocks(md), ['echo 1\n', 'echo 2\n'])

    def test_modules_flag_known_slips(self):
        if scan is None or not scan.MODULES.is_dir():
            self.skipTest('pipeline/checks/modules not available')
        mods = scan.load(scan.STANDALONE)
        def checks(text, lang):
            return [r['check'] for r in scan.scan_text(mods, text, lang)]
        self.assertIn('impossible', checks("au moins 4 ans et moins de 4 ans d'ancienneté", 'fr'))
        self.assertIn('gaps', checks('d) De 200 a 499 assalariats: 9 membres.\ne) A les empreses de més de 500 '
                                     'assalariats: 11 membres.', 'ca'))
        self.assertEqual(checks('The Minister shall publish the list of approved bodies.', 'en'), [])

    def test_counting_rule(self):
        if edb is None:
            self.skipTest('errors_db.py not beside this file')
        votes = {'a': [('r1', 'error', 'no'), ('r2', 'error', 'no')],
                 'b': [('r1', 'error', 'yes'), ('r2', 'error', 'no')],
                 'c': [('r1', 'error', 'no'), ('r2', 'not_error', 'no')],
                 'd': [('r1', 'unsure', 'no')], 'e': [('r1', 'error', 'no')]}
        got = {k: edb.status(k, votes, {'e': 'yes'}, set()) for k in 'abcdef'}
        self.assertEqual(got, dict(a='copy', b='once', c='rejected', d='flag', e='official', f='flag'))
        self.assertEqual(edb.status('a', votes, {}, {'a'}), 'withdrawn')
        if optional('duckdb') is None:
            self.skipTest('duckdb not installed: views not built')
        with tempfile.TemporaryDirectory() as d:
            rows = [edb.from_fault(dict(id=k, kind='extraWord', words='the the')) for k in 'abcde'] * 2
            con = edb.build(rows, votes, {'e': 'yes'}, set(), str(Path(d) / 'e.duckdb'))
            self.assertEqual(con.sql('select * from v_total').fetchall(), [(2, 0, 2, 1, 1)])
            self.assertEqual(con.sql('select * from v_errors_by_kind').fetchall(), [('Repeated word', 2)])
            con.close()
