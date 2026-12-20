"""Table 11: identical citations across quotation boundaries have different owners.
Synthetic labels exercise byte placement only, not interpretation or calendar conversion.
"""
import unittest
from fixtures import synth as s
from glcv.checks import run_all


CASES = {
    'common': 'section 3(1)', 'civil': 'art. 3 bis', 'Islamic': 'المادة ٣',
    'customary': 'rule III', 'mixed': 'artikel 3 ter', 'socialist': 'Điều 3',
    'Arabic-Indic RTL': 'بند ١٢', 'Devanagari': 'धारा १२', 'CJK': '第十二条',
    'Thai': 'มาตรา ๑๒', 'Cyrillic': 'ст. 12', 'Greek ordinal': 'άρθρο πρώτο',
    'Hebrew': 'סעיף י״ב', 'Ethiopic': 'አንቀጽ ፲፪', 'suffix': 'Art. 12 quater',
    'Hijri': '١٤٤٥ هـ', 'solar Persian': 'سال ۱۴۰۲', 'Buddhist': 'พ.ศ. ๒๕๖๗',
    'Japanese era': '令和六年', 'Ethiopian year': '፳፻፲፮ ዓ.ም.', 'Hebrew year': 'תשפ״ד',
    'L0': 'Art. 2 § 1', 'L1': 'clause II', 'L2 to court': 'ECLI:XX:YY:2024:1',
    'L3': 'reg. 12', 'L4': '§ 12(a)', 'L5': 'by-law 12', 'J1': 'Act 1 s.2',
    'J2': 'Art. 12', 'J3 to L0': 'art. 12 dyrektywy', 'J4': '§ 12 Abs. 1',
}


def failures(case, mode):
    label = CASES[case].encode()
    data = b'X ' + '« „'.encode() + label + '“ » '.encode() + label
    start = data.index(label)
    end = start + len(label)
    b = s.Builder()
    src, aid = b.source(data, 'synthetic/quote')
    txt = b.text(src, aid, data)
    decision = case.startswith('J')
    root, host = ('decision', 'reasoning') if decision else ('instrument', 'provision')
    inner = s.N('quote', (start-3, end+3), [s.N('paragraph', (start-3, end+3))])
    outer = s.N('quote', (2, len(data)-len(label)-1), [s.N('note', (2, start-3)), inner, s.N('note', (end+3, end+6))])
    extent = (0, len(data))
    tid, nodes = b.tree('w:sample/1', '2024-01-01', txt,
                        s.N(root, extent, [s.N(host, extent, [s.N('heading', (0, 2)), outer, s.N('paragraph', (end+7, len(data)))])]))
    if decision:
        b.add('decision', dict(decision_id='c/1', court_id='c', decision_type='judgment',
                               held_form='full_text', tree_id=tid, decision_date='2024-01-01'))
    for node in nodes.values():
        node['ord_source'] = 'file_order'
    owner = {'host': host, 'outer': 'quote', 'outside': host}.get(mode, 'paragraph')
    key = next(k for k, n in nodes.items() if n['kind'] == owner and (owner != 'paragraph' or n['segments'][0][1] < start))
    if mode == 'outside':
        start, end = data.rindex(label), len(data)
    assert data[start:end] == label
    b.add('reference', dict(ref_id='ref-1', from_key=key, span=[txt, start, end],
                            role='citation', temporal_mode='unstated', resolution='not_held',
                            explanation='not held'))
    bundle = b.finish()
    bundle.manifest['releasable'] = True
    if mode == 'rights':
        bundle.rows('acquisition')[0]['licence'] = 'unknown'
    return [r['check'] for r in run_all(bundle)[0] if not r['ok']]


class Ownership(unittest.TestCase):
    def expect(self, mode, expected):
        for case in CASES:
            with self.subTest(case=case):
                self.assertEqual(failures(case, mode), expected)

    def test_inside(self):
        self.expect('inside', [])

    def test_outside(self):
        self.expect('outside', [])

    def test_host(self):
        self.expect('host', ['C05_references'])

    def test_outer(self):
        self.expect('outer', ['C05_references'])

    def test_rights(self):
        self.expect('rights', ['C01_acquisition'])
