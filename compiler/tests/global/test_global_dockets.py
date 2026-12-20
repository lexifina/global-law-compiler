"""Tables 5, 15 and 21: repeated dockets are local, not decision IDs."""
import unittest
from fixtures import synth as s
from glcv.checks import run_all


def sample(second=False):
    b = s.Builder()
    s.decision(b)
    norm = '3-2-1-5-24'
    raw = b'3.2.1.5.24'
    if second:
        data = raw + b'\nOrder\n'
        src, aid = b.source(data, 'ee/rk/second.txt')
        txt = b.text(src, aid, data)
        tid, nodes = b.tree('w:ee-rk/second', '2024-03-12', txt,
                            s.N('decision', (0, len(data)), [
                                s.N('header', (0, len(raw))),
                                s.N('operative_part', (len(raw)+1, len(data)-1))]))
        for node in nodes.values():
            node['ord_source'] = 'file_order'
        b.add('decision', dict(decision_id='ee-rk/second', court_id='ee-rk',
                               decision_type='order', held_form='full_text',
                               tree_id=tid, decision_date='2024-03-12'))
    out = b.finish()
    out.manifest['inventory'] = [r['source_sha256'] for r in out.rows('source')]
    p = out.rows('party')[0]
    p['docket'] = norm
    start = s.DEC.encode().index(raw)
    out.tables['docket'] = [dict(decision='ee-rk/3-2-1-5-24', role='lead', number_norm=norm,
                                 number_raw=[p['name_span'][0], start, start+len(raw)])]
    if second:
        out.tables['docket'].append(dict(decision='ee-rk/second', role='lead',
                                         number_norm=norm, number_raw=[txt, 0, len(raw)]))
    return out


def failures(b):
    return [x['check'] for x in run_all(b)[0] if not x['ok']]


class Dockets(unittest.TestCase):
    def test_control(self):
        self.assertEqual([], failures(sample()))

    def test_order(self):
        b = sample(True)
        self.assertEqual([], failures(b))
        b.tables['docket'].reverse()
        self.assertEqual([], failures(b))

    def test_docket(self):
        for defect in ('missing', 'empty', 'foreign', 'role', 'no_role'):
            with self.subTest(defect=defect):
                b = sample(True)
                row, other = b.rows('docket')
                if defect == 'missing':
                    del row['number_raw']
                elif defect == 'empty':
                    row['number_raw'][2] = row['number_raw'][1]
                elif defect == 'foreign':
                    row['number_raw'] = list(other['number_raw'])
                elif defect == 'role':
                    row['role'] = 'appellant'
                else:
                    del row['role']
                self.assertTrue(failures(b))

    def test_form(self):
        for key, wrong in [('decision_type', 'opinion'), ('held_form', 'unknown')]:
            for value in (wrong, None):
                with self.subTest(key=key, value=value):
                    b = sample()
                    r = b.rows('decision')[0]
                    if value is None:
                        del r[key]
                    else:
                        r[key] = value
                    self.assertTrue(failures(b))


if __name__ == '__main__':
    unittest.main()
