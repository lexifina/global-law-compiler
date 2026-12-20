"""Whole-token witnesses in both directions, synthetic data only."""
import unittest
from tlg_expected import known

from fixtures import synth as s
from glcv.checks import run_all
from test_global_quote_owner import CASES


DIGITS = ('123', '١٢٣', '۱۲۳', '१२३', '๑๒๓', '１２３', '፩፪፫')


def probe(value, header, citation, marker='J3 to L0', scheme='docket',
          mask='[X]', separate=True, changed=False, quoted=False, fault=None):
    b = s.Builder()
    label = ('Section 3' if marker == 'J3 to L2' else CASES[marker]).encode()
    act = label + b' incorporates Art. 2 and codifies ruling ' + citation.encode()
    src, aid = b.source(act, 'synthetic/legislation')
    text = b.text(src, aid, act)
    extent = (0, len(act))
    _, law = b.tree('w:sample/later', '2024-02-01', text, s.N('instrument', extent, [
        s.N('provision', extent, label_raw=label.decode(), label_source='text')]))
    key = next(k for k, v in law.items() if v['kind'] == 'provision')
    b.add('reference', dict(ref_id='to-court', from_key=key,
                            span=[text, len(act)-len(citation.encode()), len(act)],
                            role='citation', temporal_mode='unstated',
                            resolution='resolved', cited_as=scheme, target_decision='c/1'))
    # The earlier instrument, not the later codification, is cited by the court.
    work = 'w:other/treaty' if marker in ('L0', 'J3 to L0') else 'w:other/act'
    earlier = b'Art. 2 ' + label
    src, aid = b.source(earlier, 'synthetic/earlier')
    earlier_text = b.text(src, aid, earlier)
    full = (0, len(earlier))
    b.tree(work, '2023-01-01', earlier_text, s.N('instrument', full, [
        s.N('provision', full, label_raw='Art. 2', label_source='text')]))
    pos = act.index(b'Art. 2', len(label))
    b.add('reference', dict(ref_id='incorporated', from_key=key,
                            span=[text, pos, pos+6], role='citation', temporal_mode='unstated',
                            resolution='resolved', target_instrument=work))
    head = header.encode() + b' ' + mask.encode()
    parts = [head, label, b'Order']
    if separate:
        parts.extend([b'Agree', label if quoted else b'Disagree'])
    data = b'\n'.join(parts)
    src, aid = b.source(data, 'synthetic/decision')
    text = b.text(src, aid, data)
    start, children = 0, []
    for part, kind in zip(parts, ('header', 'reasoning', 'operative_part', 'opinion', 'opinion')):
        span = (start, start+len(part))
        if kind == 'header':
            at = len(header.encode())+1
            children.append(s.N(kind, span, [s.N('paragraph', (0, at-1)),
                                             s.N('party', (at, len(head)))]))
        elif quoted and kind == 'opinion' and part == label:
            quote_start = start
            children.append(s.N(kind, span, [s.N('quote', span, [s.N('paragraph', span)])]))
        else:
            children.append(s.N(kind, span, [s.N('paragraph', span)]))
        start = span[1]+1
    tid, nodes = b.tree('w:sample/j', '2024-01-02', text,
                        s.N('decision', (0, len(data)), children))
    b.add('decision', dict(decision_id='c/1', court_id='c', decision_type='judgment',
                           held_form='full_text', tree_id=tid, decision_date='2024-01-02',
                           official_ids=[[scheme, value]]))
    kinds = iter(('concurrence', 'dissent'))
    for k, node in nodes.items():
        node['ord_source'] = 'file_order'
        if node['kind'] == 'party':
            b.add('party', dict(node=k, name_span=[text, at, len(head)],
                                name_raw='[different]' if changed else mask))
        if node['kind'] == 'opinion':
            b.add('opinion', dict(node=k, opinion_type=next(kinds)))
        if node['kind'] == 'reasoning':
            b.add('reference', dict(ref_id='to-law', from_key=k,
                                    span=[text, len(head)+1, len(head)+1+len(label)],
                                    role='citation', temporal_mode='unstated',
                                    resolution='resolved', target_instrument=work))
    if quoted:
        inner = next(k for k, v in nodes.items() if v['kind'] == 'paragraph'
                     and v['segments'][0][1] == quote_start)
        opinion = next(k for k, v in nodes.items() if v['kind'] == 'opinion'
                       and v['segments'][0][1] == quote_start)
        at_quote = len(head)+1 if fault == 'span' else quote_start
        b.add('reference', dict(ref_id='dissent', from_key=opinion if fault == 'owner' else inner,
                                span=[text, at_quote, at_quote+len(label)], role='citation',
                                temporal_mode='static', resolution='resolved', target_instrument=work,
                                static_date='2023-02-29' if fault == 'day' else '2023-01-01'))
        if fault == 'kind':
            nodes[opinion]['kind'] = 'heading'
    bundle = b.finish()
    if fault == 'rights':
        bundle.rows('acquisition')[-1]['licence'] = 'unknown'
    elif fault == 'record':
        bundle.tables['opinion'].pop()
    bundle.manifest['releasable'] = True
    return {row['check'] for row in run_all(bundle)[0] if not row['ok']}


class Docket(unittest.TestCase):
    def test_complete(self):
        for marker in CASES:
            for value, scheme in [('ECLI:XX:YY:2024:1', 'ecli')] + [(d, 'docket') for d in DIGITS]:
                with self.subTest(marker=marker, value=value):
                    self.assertEqual(set(), probe(value, value, value, marker, scheme))

    def test_mask(self):
        for mask in ('[X]', 'A…', '＊＊＊', 'س.س.', 'פלוני', '████'):
            for separate in (False, True):
                with self.subTest(mask=mask, separate=separate):
                    args = dict(marker='J3 to L2', mask=mask, separate=separate)
                    self.assertEqual(set(), probe('123', '123', '123', **args))
                    self.assertIn('K03_parties', probe('123', '123', '123', changed=True, **args))

    @known("FLAG-40147")
    def test_whole(self):
        for digits in DIGITS:
            for value in (digits[:2], digits[1:]):
                with self.subTest(header=digits, value=value):
                    self.assertIn('K05_official_ids', probe(value, digits, value))
                with self.subTest(citation=digits, value=value):
                    self.assertIn('K06_decision_citations', probe(value, value, digits))


class Dissent(unittest.TestCase):
    def test_repeated_authority(self):
        for marker in ('J3 to L0', 'J3 to L2'):
            for value in DIGITS:
                args = dict(marker=marker, quoted=True)
                with self.subTest(marker=marker, value=value):
                    self.assertEqual(set(), probe(value, value, value, **args))
                for fault, check in [('kind', 'C02_content_model'), ('record', 'K04_opinions'),
                                     ('span', 'C05_references'), ('owner', 'C05_references'),
                                     ('day', 'C05_references'), ('rights', 'C01_acquisition')]:
                    with self.subTest(marker=marker, value=value, fault=fault):
                        self.assertIn(check, probe(value, value, value, fault=fault, **args))

    @known("FLAG-40147")
    def test_quoted_layout_docket(self):
        for marker in ('J3 to L0', 'J3 to L2'):
            for digits in DIGITS:
                args = dict(marker=marker, quoted=True)
                for value in (digits[:2], digits[1:]):
                    with self.subTest(marker=marker, header=digits, value=value):
                        self.assertIn('K05_official_ids', probe(value, digits, value, **args))
                    with self.subTest(marker=marker, citation=digits, value=value):
                        self.assertIn('K06_decision_citations', probe(value, value, digits, **args))
