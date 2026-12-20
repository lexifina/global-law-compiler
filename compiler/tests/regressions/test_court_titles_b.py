"""Gulf reports: distinguish appeal headings and consecutive items from body text."""
from importlib.util import find_spec
import unittest
from tlogb_known import known_case


if find_spec('compiler.frontends.courts_repo') is None:
    raise unittest.SkipTest('needs court repository frontend')


class Titles(unittest.TestCase):
    @unittest.skipUnless(find_spec('compiler.frontends.courts_repo.rules_qa'), 'needs Gulf rules')
    def test_boundaries(self):
        from compiler.frontends.courts_repo import rules_qa, rules_ae
        titles = ['ً أولا- في الطعن رقم 77 لسنة 2020: -', 'ً ثانيا- في الطعنينرقمي 80 ، 81 لسنة 2020: -']
        before = 'أولا: بإلزام الخصم.'
        ae = 'ae-repo-federal-supreme'
        qa = 'qa-repo-qicdrc'
        checks = [(ae, ['المحكمة', before, titles[0], 'حيث إن الطعن.', titles[1]], titles),
                  (qa, ['JUDGMENT', '1. Test.', 'The Submissions of the Parties',
                        'The Claimant’s Submissions', '2. Example.'], ['The Claimant’s Submissions']),
                  (qa, ['JUDGMENT', '.2نص', 'خلاصة.  .3تتمة', '.4نص'], ['.3تتمة'])]
        expected = {'test_boundaries': ('frontends/courts_repo', 'FLAG-20278/9',
                                        [dict(variant=i) for i in range(len(checks))])}
        for i, (court, lines, targets) in enumerate(checks):
            name = 'Court' if court == ae else 'Qatar International Court'
            raw = ('---\ncourt: ' + name + '\n---\n# Case\n' + '\n'.join(lines)).encode()
            units = rules_qa.units(raw, 'line')
            labels = (rules_ae if court == ae else rules_qa).classify(units, raw, {})['labels']
            kinds = {raw[l:r].decode(): k for (l, r, _), (_, k) in zip(units, labels, strict=True)}
            if court == ae:
                self.assertEqual(kinds.get(before), 'paragraph')
            with known_case(self, expected, variant=i):
                for t in targets:
                    self.assertEqual(kinds.get(t), 'heading' if i < 2 else 'paragraph', t)

    @unittest.skipUnless(find_spec('compiler.frontends.courts_repo.rules_qa'), 'needs Gulf rules')
    def test_adjacent_number(self):
        """FLAG-20286: the title does not subsume the next sequence number."""
        from compiler.frontends.courts_repo import rules_qa as qa
        raw = (b'---\ncourt: Qatar International Court\n---\n# Case\nJUDGMENT\n'
               b'1. Opening.\n2. Context.\nProcedural Background 3. The order.\n4. Next.')
        units = qa.units(raw, 'line')
        labels = qa.classify(units, raw, {})['labels']
        rows = {a: k for (a, _, _), (_, k) in zip(units, labels, strict=True)}
        for target in (b'2. Context', b'4. Next', b'3. The order'):
            self.assertEqual(rows.get(raw.index(target)), 'paragraph', target)
        self.assertEqual(rows.get(raw.index(b'Procedural')), 'heading')
