"""Synthetic bidirectional references. Verifier acceptance is not legal interpretation."""
import unittest
from tlg_expected import known
from fixtures import synth as s
from glcv.checks import run_all


def chain(number, multiple, ecli, fault=None, *, alternate_roles=False, continuation='', context='', ordinal='17', address=None):
    b = s.Builder()
    calls = []
    docket = 'ECLI:XX:ABC:2024:' + ordinal if ecli else 'R 17/24'
    form = 'ecli' if ecli else 'docket'
    label = 'Article ' + number

    def document(work, date, lines, kinds, court=False):
        data = '\n'.join(lines).encode()
        src, aid = b.source(data, 'fixtures/' + work)
        th = b.text(src, aid, data)
        pos = 0
        children = []
        for kind, line in zip(kinds, lines, strict=True):
            span = pos, pos + len(line.encode())
            pos = span[1] + 1
            if kind == 'provision':
                child = s.N(kind, span, label_raw=label, kind_native='article', label_source='text')
            elif kind == 'header':
                child = s.N(kind, span)
            else:
                child = s.N(kind, span, [s.N('paragraph', span)])
            children.append(child)
        root = s.N('decision' if court else 'instrument', (0, len(data)), children)
        tid, nodes = b.tree('w:fixture/' + work, date, th, root)
        for n in nodes.values():
            n['ord_source'] = 'file_order'
        if court:
            b.add('decision', dict(decision_id='j3/17', court_id='j3', decision_type='judgment',
                                   held_form='full_text', tree_id=tid, decision_date=date,
                                   official_ids=[[form, docket]]))
            for k, n in nodes.items():
                if n['kind'] == 'opinion':
                    typ = 'concurrence' if multiple == 'lead' and b.b.rows('opinion') else multiple
                    if alternate_roles:
                        typ = {"lead": "majority", "individual": "unspecified"}.get(typ, typ)
                    b.add('opinion', dict(node=k, opinion_type=typ or 'per_curiam'))
        return th, nodes, data

    def cite(src, token, target, start=0):
        th, nodes, data = src
        a = data.index(token.encode(), start)
        z = a + len(token.encode())
        owner, = [k for k, n in nodes.items() if n['kind'] in {'paragraph', 'provision'}
                  and any(l <= a < z <= u for _, l, u, *_ in n['segments'])]
        r = dict(ref_id='ref-' + str(len(calls)), from_key=owner, span=[th, a, z], role='citation',
                 temporal_mode='static', static_date='2024-04-01', resolution='resolved',
                 target_instrument='w:fixture/' + target)
        if target == 'j3':
            r.update(target_decision='j3/17', cited_as=form)
        else:
            r.update(target_path='#art:' + (number if address is None else address))
        calls.append(b.add('reference', r))
        return z

    for work, text in [('l0', 'Treaty'), ('l1', 'Constitution'), ('l2', 'Federal code'),
                       ('l3', 'Regulation'), ('l4', 'State statute'), ('l5', 'City by-law')]:
        document(work, '2024-01-01', [label + ' ' + text], ['provision'])
    ruling = document('j3', '2024-03-01', [docket, 'Reasons […]', 'Order […]',
                       ('Lead: treaty ' if multiple == 'lead' else 'I: treaty ') + label + '; code ' + label] + ([('Agree: code ' if multiple == 'lead' else 'II: code ') + label] if multiple else []),
                       ['header', 'reasoning', 'operative_part', 'opinion'] + ['opinion'] * bool(multiple), True)
    z = cite(ruling, label, 'l0')
    z = cite(ruling, label, 'l2', z)
    if multiple:
        cite(ruling, label, 'l2', z)
    for work, verb, target in [('federal', 'preempts state', 'l4'), ('state', 'supersedes city', 'l5'),
                               ('act', 'incorporates treaty', 'l0'), ('city', 'cites federal', 'l2'),
                               ('rule', 'cites constitution', 'l1'), ('local', 'cites regulation', 'l3')]:
        src = document(work, '2024-05-01', [label + ' ' + verb + ' ' + label], ['provision'])
        cite(src, label, target, len(label.encode()))
    for work, verb in [('statute', 'codifies rule of'), ('amendment', 'cites')]:
        src = document(work, '2024-05-01', [context + label + ' ' + verb + ' ' + docket + continuation], ['provision'])
        cite(src, docket, 'j3')
    bundle = b.finish()
    bundle.manifest['releasable'] = True
    if fault == 'time':
        calls[0]['static_date'] = '2023-12-31'
    elif fault == 'path':
        calls[1]['target_path'] = '#art:99999'
    elif fault == 'swapped':
        calls[-2]['target_instrument'] = 'w:fixture/l0'
    elif fault == 'opinion':
        bundle.tables['opinion'].pop()
    elif fault == 'foreign':
        calls[-1]['from_key'] = calls[0]['from_key']
    elif fault == 'rights':
        bundle.rows('acquisition')[-1]['licence'] = 'unknown'
    return [r for r in run_all(bundle)[0] if not r['ok']]


FAULTS = dict(time='C05_references', path='C05_references', swapped='K06_decision_citations',
              opinion='K04_opinions', foreign='C05_references', rights='C01_acquisition')


class Directed(unittest.TestCase):
    @known("FLAG-40153")
    def test_paths(self):
        for number in ('12', '٣', '१२', '十二', '๑๒', 'י״ב', '፲፪', '12bis'):
            for multiple in (None, 'individual', 'lead'):
                for ecli in (False, True):
                    with self.subTest(number=number, multiple=multiple, ecli=ecli):
                        self.assertFalse(chain(number, multiple, ecli))
                        for fault, check in FAULTS.items():
                            self.assertIn(check, [r['check'] for r in chain(number, multiple, ecli, fault)])
