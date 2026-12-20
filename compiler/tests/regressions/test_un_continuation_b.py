"""FLAG-20234: a new left-column heading does not restart the right column."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Continuation(unittest.TestCase):
    def test_parallel(self):
        for lead, tail in [('1. Each State', '2. All vessels'),
                           ('1. Chaque Etat', '2. En mer')]:
            with self.subTest(tail=tail):
                lines = []
                for i in range(1, 10):
                    if i == 6:
                        lines.extend(['Article 6', 'The Parties shall'.ljust(62) + 'Article 10',
                                      'act in good faith.'.ljust(62) + lead])
                    elif i == 7:
                        lines.extend(['Article 7'.ljust(62) + 'and equipment',
                                      'The previous articles'.ljust(62) + tail,
                                      'shall apply.'.ljust(62) + 'in port.'])
                    else:
                        lines.extend([f'Article {i}', 'Each State shall notify the Parties.', ''])
                text = '\n'.join(lines).encode()
                rows = list(adapter.plan(text, [(1, 0, len(text))]))
                self.assertTrue(any(k == 'provision' for k, *_ in rows))
                pos = text.index(tail.encode())
                k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                self.assertTrue(k == 'unparsed' or (k == 'provision' and info[1] == 10),
                                (k, info))
