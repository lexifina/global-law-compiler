"""FLAG-20224: distinguish contiguous article titles from absent headings."""
import hashlib
from importlib.util import find_spec
import json
import unittest
import pytest

if find_spec('compiler.frontends.taxast') is None:
    raise unittest.SkipTest('requires taxast checkout')

from compiler.frontends.taxast import importer


class Designator(unittest.TestCase):
    def rows(self, cc, num, title, text, parser=None):
        raw = text.encode()
        source = dict(file='sample.txt', bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        if parser:
            source['parser'] = parser
        node = dict(id=f'{cc}/A/{num}', kind='section', parent=None, num=num, title=title,
                    text=text, text_sha1=importer.sha1_rule(text), span=dict(start=0, end=len(raw)),
                    repealed=False, in_force_from=None, amended_by=[], refs=[])
        doc = dict(format='taxast/1', cc=cc, act='A', title='A', lang='ja' if cc == 'JP' else 'en',
                   source=source, versions=[], nodes=[node], stats={})
        rows = importer.import_tree(json.dumps(doc).encode(), cc.lower() + '/a.json',
                                    '20261216b', raw)['nodes']
        return rows

    def headings(self, *args):
        return [r for r in self.rows(*args) if r['kind'] == 'heading']

    def test_unspaced_article(self):
        title = '第二項の規定に該当する場合'
        text = '第四百八十四条' + title + '\nColumn\n2\nSentence\n1\n同項に規定する計算の基礎となるべき税額'
        self.assertEqual(importer.title_at(title, text), (21, 60))
        rows = self.rows('JP', '484', title, text, 'p_single')
        self.assertFalse(any(r['kind'] == 'heading' and r['quality'] == 'ok' for r in rows))
        parent, = [r['ext']['tax'] for r in rows if r['kind'] == 'provision']
        self.assertEqual(parent.get('title'), title)
        self.assertEqual(parent.get('title_gap'), 'title_unproved')

    def test_dotted_gap_has_no_title(self):
        self.assertFalse(self.headings('UK', '9', '', '# Sch. 1B para. 9\n\n........\n'))

    def test_word_boundaries(self):
        self.assertIsNone(importer.title_at('rate', 'prorated'))
        self.assertEqual(importer.title_at('rate', '9 rate\n'), (2, 6))

    def test_script_boundaries(self):
        # Word adjacency alone must not exclude a printed title in these scripts.
        for prefix, title in [('มาตรา', 'ภาษี'), ('ມາດຕາ', 'ພາສີ'), ('条', '税額'),
                              ('条', 'かな'), ('第', '一条'), ('មាត្រា', 'ពន្ធ'), ('အခန်း', 'အခွန်')]:
            with self.subTest(title=title):
                self.assertEqual(importer.title_at(title, prefix + title),
                                 (len(prefix.encode()), len((prefix + title).encode())))
        for title, text in [('12', '123'), ('1', '21'), ('rate', '税rate'),
                            ('税額', 'a税額'), ('tax', 'taxation'), ('', '条')]:
            with self.subTest(text=text):
                self.assertIsNone(importer.title_at(title, text))
