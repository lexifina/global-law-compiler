"""One directed, quoted reference per graph. Supplied links, not inferred legal effects."""
import unittest

from fixtures import synth as s
from glcv.checks import run_all
from test_global_opinion_quote import CHECKS


EDGES = (
    ('J3', 'cites treaty', 'L0'), ('J3', 'cites code', 'L2'),
    ('L2', 'preempts state', 'L4'), ('L4', 'supersedes city', 'L5'),
    ('L2', 'incorporates treaty', 'L0'), ('L5', 'cites federal', 'L2'),
    ('L3', 'cites constitution', 'L1'), ('L5', 'cites regulation', 'L3'),
    ('L2', 'codifies rule of', 'J3'), ('L2', 'amendment cites', 'J3'),
)
NUMBERS = ('12bis', '٣', '१२', '十二', '๑๒', 'י״ב', '፲፪')


def probe(edge, number, ecli, fault, *, context=""):
    source, verb, target = edge
    judicial = {x for x in (source, target) if x.startswith('J')}
    assert len(judicial) <= 1
    witness = next(iter(judicial), 'J3')
    court_id = witness.lower()
    decision_id = court_id + '/17'
    b = s.Builder()
    form, docket = ('ecli', 'ECLI:XX:ABC:2024:17') if ecli else ('docket', 'R 17/24')
    label = 'Article ' + number
    token = docket if target == witness else label
    citation = (context + verb + ' ' + token).encode()
    prefix = 'w:fixture/'
    for name in dict.fromkeys((source, target, witness)):
        court = name == witness
        heading = (docket + '\nReasons […]\nOrder […]\n' if court else label + ' ').encode()
        body = citation if name == source else name.encode()
        data = heading + body
        src, aid = b.source(data, 'fixtures/' + name)
        th = b.text(src, aid, data)
        whole = 0, len(data)
        extent = len(heading), len(data)
        para = s.N('paragraph', extent)
        content = [s.N('quote', extent, [para])] if name == source else [para]
        if court:
            a, z, _ = [i for i, c in enumerate(heading) if c == 10]
            children = [s.N('header', (0, a)), s.N('opinion', extent, content)]
            for kind, bounds in [('reasoning', (a+1, z)), ('operative_part', (z+1, len(heading)-1))]:
                children.insert(-1, s.N(kind, bounds, [s.N('paragraph', bounds)]))
        else:
            children = [s.N('provision', whole, content, kind_native='article',
                            label_raw=label, label_source='text')]
        root = s.N('decision' if court else 'instrument', whole, children)
        tid, nodes = b.tree(prefix + name, '2024-05-01' if name == source else '2024-01-01', th, root)
        for k, n in nodes.items():
            n['ord_source'] = 'file_order'
            if n['kind'] == 'provision':
                instrument = n
            if n['kind'] == 'opinion':
                b.add('opinion', dict(node=k, opinion_type='dissent'))
            if name == source:
                if n['kind'] in ('opinion', 'provision'):
                    outer = k
                if n['kind'] == 'quote':
                    quote = n
                if n['kind'] == 'paragraph' and n['segments'][0][1] == extent[0]:
                    owner = k
                    span = [th, len(data)-len(token.encode()), len(data)]
        if court:
            b.add('decision', dict(decision_id=decision_id, court_id=court_id, decision_type='judgment',
                                   held_form='full_text', tree_id=tid, official_ids=[[form, docket]],
                                   decision_date='2024-05-01' if name == source else '2024-01-01'))
    ref = dict(ref_id='r', from_key=owner, span=span, role='citation', temporal_mode='static',
               static_date='2024-04-01', resolution='resolved', target_instrument=prefix + target)
    if target == witness:
        ref.update(target_decision=decision_id, cited_as=form)
    else:
        ref.update(target_path='#art:' + number)
    ref = b.add('reference', ref)
    bundle = b.finish()
    bundle.manifest['releasable'] = True
    if fault == 'kind':
        quote['kind'] = 'heading'
    elif fault == 'id':
        instrument['label_raw'] = 'absent-marker'
    elif fault == 'span':
        ref['span'] = [span[0], 0, 1]
    elif fault == 'date':
        ref['static_date'] = '2023-02-29'
    elif fault == 'ref':
        ref['target_instrument'] = owner
    elif fault == 'quote':
        ref['from_key'] = outer
    elif fault == 'opinion':
        bundle.tables['opinion'].clear()
    elif fault == 'rights':
        bundle.rows('acquisition')[0]['licence'] = 'unknown'
    return {r['check'] for r in run_all(bundle)[0] if not r['ok']}


class DirectionMatrix(unittest.TestCase):
    def test_quoted_links(self):
        for edge in EDGES:
            for number in NUMBERS:
                for ecli in (False, True):
                    with self.subTest(edge=edge, number=number, ecli=ecli):
                        self.assertEqual(set(), probe(edge, number, ecli, None))
                    for fault, check in CHECKS.items():
                        with self.subTest(edge=edge, number=number, ecli=ecli, fault=fault):
                            self.assertIn(check, probe(edge, number, ecli, fault))
