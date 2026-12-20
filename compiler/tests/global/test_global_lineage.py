"""An address change is evidence, not a mutable link."""
import unittest
from compiler.ids.lineage import Lineage, event, IdentityError


STEP = ('w','v1','v2')


def change(day='2024-02-29', candidate=False):
    return event(*STEP,'renumbered',['a'],['b'],day,
                 'text_comparison' if candidate else 'publisher_marks',
                 {'text':'d'*64,'start':0,'end':1},999 if candidate else None)


class Changes(unittest.TestCase):
    def test_date(self):
        self.assertEqual(change()['date'],'2024-02-29')
        for day in ('2025-02-29','۲۰۲۴-02-29','2024-02-29\n'):
            with self.subTest(day=day), self.assertRaises(IdentityError):
                change(day)

    def test_candidate(self):
        row=change(candidate=True)
        log=Lineage([row])
        self.assertFalse(log.accepted(*STEP))
        row['state']='accepted'
        self.assertFalse(log.accepted(*STEP))

    def test_evidence(self):
        row=change()
        log=Lineage([row])
        row['evidence']['end']=0
        self.assertEqual(log.accepted(*STEP),[change()])

    def test_successor(self):
        log=Lineage([change()])
        log.accepted(*STEP)[0]['successors'][0]='c'
        self.assertEqual(log.accepted(*STEP),[change()])


if __name__=='__main__':
    unittest.main()
