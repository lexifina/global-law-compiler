"""Operational checks over held legislative samples. No network fallback."""
import json
import os
from pathlib import Path
import unittest

from glcv.checks import day_retrieval


def rows(folder, table):
    d = Path(os.environ.get('GLC_TEST_STORE', '/data/lint/ast-store')) / folder / 'tables'
    for p in [*reversed(d.parents), d]:
        if p.is_symlink() or (p / 'SEALED.md').exists():
            raise unittest.SkipTest('restricted')
    path = d / (table + '.jsonl')
    if path.is_symlink() or not path.is_file():
        raise unittest.SkipTest('mount ' + folder)
    with path.open() as stream:
        yield from map(json.loads, stream)


class LegislativeSamples(unittest.TestCase):
    def test_greek_font_gap(self):
        if not os.getenv("GLC_RA_SAMPLE") and not os.getenv("GLC_TEST_STORE"):
            self.skipTest("historical snapshot: explicitly set GLC_TEST_STORE to replay")
        folder = os.getenv('GLC_RA_SAMPLE', 'glc-f-repo-act/b1-b8401c3/sample/s00')
        selected = {t['tree_id'] for t in rows(folder, 'tree')
                    if t['build_spec']['work'] == 'w:n:gr/laws/2025/5201/text-layer'}
        if not selected:
            self.skipTest('witness not sampled')
        import hashlib
        digest = 'ece4c8ac9ab18d718f84addd9c738f6fd49cb6a6d249053a15af6df04e412505'
        root = Path(os.environ.get('GLC_TEST_STORE', '/data/lint/ast-store')) / folder
        path = root / 'blobs' / digest
        if path.parent.is_symlink() or (path.parent / 'SEALED.md').exists() or path.is_symlink():
            self.skipTest('restricted')
        data = path.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
        start = data.index('Mvriµov10'.encode())
        covering = [n for n in rows(folder, 'node') if n['tree_id'] in selected
                    and any(h == digest and x <= start < y for h, x, y, *_ in n['segments'])]
        self.assertTrue(any(n['quality'] in ('unread', 'ocr_suspect', 'parse_partial', 'span_only')
                            or n['kind'] == 'unparsed' for n in covering),
                        [(n['kind'], n['quality']) for n in covering])

    def check_split(self, folder, address, minimum):
        trees = {t['tree_id'] for t in rows(folder, 'tree')
                 if t['build_spec']['work'].startswith(address)}
        if not trees:
            self.skipTest('witness not sampled')
        self.assertEqual(len(trees), 1)
        found = sum(n['tree_id'] in trees and n['kind'] == 'provision'
                    for n in rows(folder, 'node'))
        self.assertGreaterEqual(found, minimum, address)

    def test_pernambuco_inline_body(self):
        """FLAG-10238: title line carries three articles and a quoted amendment."""
        folder = os.getenv('GLC_BR_PE_SAMPLE', 'glc-f-land-act/gen3/s25')
        name = 'w:s:br-pe/acts/emenda-constitucional/1995/6'
        trees = {t['tree_id'] for t in rows(folder, 'tree') if t['build_spec']['work'] == name}
        if not trees:
            self.skipTest('witness not sampled')
        self.assertEqual(len(trees), 1)
        digest = 'edc7381a197b5be30a5a3bab602bc8b95543794ae760823a55556ea4eade5b66'
        blob = Path(os.environ.get('GLC_TEST_STORE', '/data/lint/ast-store')) / folder / 'blobs' / digest
        if blob.is_symlink() or blob.parent.is_symlink() or (blob.parent / 'SEALED.md').exists():
            self.skipTest('restricted')
        import hashlib
        data = blob.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), digest)
        provisions = [n for n in rows(folder, 'node') if n['tree_id'] in trees and n['kind'] == 'provision']
        owners = set()
        for i in range(1, 4):
            start = data.index(f'Art. {i}º'.encode())
            hits = [n['node_key'] for n in provisions if any(
                h == digest and a <= start < b for h, a, b, *_ in n['segments'])]
            self.assertEqual(len(hits), 1, (i, start, hits))
            owners.update(hits)
        self.assertEqual(len(owners), 3)

    def test_irish_body(self):
        for path in ['1999/341', '2011/333']:
            with self.subTest(path=path):
                self.check_split(os.getenv('GLC_IE_SAMPLE', 'glc-f-land-act/b1/trees'),
                                 'w:2:ie-statutory-instruments/acts/statutory-instrument/' + path, 2)

    def test_body(self):
        for address, minimum in [('gy/acts/1971/022-', 2), ('im/statutory-documents/2008/sd-0366-', 2),
                                 ('py/leyes/2021/6795-', 5), ('py/leyes/2006/3059-', 6),
                                 ('py/leyes/2010/4116-', 5), ('py/leyes/2010/4122-', 8),
                                 ('py/leyes/1994/0261-', 3), ('py/leyes/2014/5326-', 6)]:
            with self.subTest(address=address):
                self.check_split(os.getenv('GLC_REPO_SAMPLE', 'glc-f-repo-act/b1/s00'),
                                 'w:n:' + address, minimum)

    def test_acquisition_basis(self):
        for env, folder in [('LAND', 'glc-f-land-prov/b1/sample/s02'),
                            ('LAND2', 'glc-f-land-prov-2/b1/sample/s00'),
                            # the old glc-p8-pdf/b1 stays as it is: a recorded verdict is pinned to it
                            ('UN', 'glc-p8-pdf/b1-retrieval-times/trees')]:
            with self.subTest(folder=folder):
                acquisitions = list(rows(os.getenv('GLC_' + env + '_SAMPLE', folder), 'acquisition'))
                self.assertTrue(acquisitions)
                # UN treaty files whose fetch was recorded as a day state that day (day_retrieval: a real
                # day, marked as a day, in that holding only)
                missing = [a['acquisition_id'] for a in acquisitions
                           if not any(a.get(k) for k in ('commit', 'release', 'retrieved_at'))
                           and not day_retrieval(a)]
                self.assertEqual(len(missing), 0, missing[:2])

    def test_gazette_annex_siblings(self):
        folder = os.getenv('GLC_DE_SAMPLE', 'glc-f-gazette/gen2/s188')
        works = {r['tree_id']: r['build_spec']['work'] for r in rows(folder, 'tree')}
        selected = {t for t, w in works.items()
                    if w in {'w:2:de-bgbl/teil-1/2023/' + x for x in ('0115', '0199', '0265', '0277')}
                    or w in {'w:2:us-fr-r1/1995/95-4500', 'w:2:us-fr-r1/1999/99-26849',
                             'w:2:us-fr-r4/2022/2022-11090'}}
        self.check_siblings(folder, works, selected)

    def test_land_siblings(self):
        folder = os.getenv('GLC_LA_SAMPLE', 'glc-f-land-act/gen2/s101')
        works = {r['tree_id']: r['build_spec']['work'] for r in rows(folder, 'tree')}
        selected = {t for t, w in works.items()
                    if w in {'w:s:hk-doj-subsidiary-legislation/acts/regulation/2019/159k',
                             'w:l:id-kebumen-regency/acts/peraturan-bupati/2024/29',
                             'w:l:id-kebumen-regency/acts/peraturan-bupati/2024/30',
                             'w:l:ca-brampton/acts/bylaw/1980/209-1980'}}
        self.check_siblings(folder, works, selected)

    def check_siblings(self, folder, works, selected):
        if not selected:
            self.skipTest('witness not sampled')
        spans = {}
        for node in rows(folder, 'node'):
            tid = node['tree_id']
            if tid not in selected:
                continue
            for h, start, end, *_ in node['segments']:
                group = (tid, node['parent_key'], h)
                spans.setdefault(group, []).append((start, end, node['node_key']))
        for tid in selected:
            with self.subTest(work=works[tid]):
                groups = [sorted(s) for g, s in spans.items() if g[0] == tid]
                self.assertTrue(groups)
                for group in groups:
                    for i, (start, end, key) in enumerate(group):
                        for left, _, other in group[i+1:]:
                            if left >= end:
                                break
                            self.assertEqual(key, other, (start, end, left))

    def test_irish_numeric_arrangement(self):
        folder = os.getenv('GLC_IE_GEN_SAMPLE', 'glc-f-land-act/gen2/s98')
        for path in ('2025/482', '2026/198'):
            with self.subTest(path=path):
                self.check_split(folder,
                                 'w:2:ie-statutory-instruments/acts/statutory-instrument/' + path, 3)

    def test_awb_citations_inside_article_eight(self):
        if not os.getenv("GLC_NL_GEN_SAMPLE") and not os.getenv("GLC_TEST_STORE"):
            self.skipTest("historical snapshot: explicitly set GLC_TEST_STORE to replay")
        folder = os.getenv('GLC_NL_GEN_SAMPLE', 'glc-f-land-act/gen2/s00')
        digest = 'd1f2b57654c0419842f3958291b8ef612b918ef371d08d160db08b8e58fdc62a'
        starts = [x for n in rows(folder, 'node') if n['kind'] == 'provision'
                  for h, x, *_ in n['segments'][:1] if h == digest]
        if not starts:
            self.skipTest('witness not sampled')
        self.assertIn(4322, starts)
        self.assertFalse([x for x in starts if 4614 <= x < 5069])
