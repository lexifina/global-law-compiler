"""Route candidates are not findings of text, date or legal equivalence."""
import unittest

from eu_routes import act_candidate


class Routes(unittest.TestCase):
    def test_year_number_and_class(self):
        for name, code in [('regulation', 'R'), ('directive', 'L'), ('decision', 'D')]:
            self.assertEqual(act_candidate('2:eu/' + name + '/1964/432'), '31964' + code + '0432')

    def test_reject_suffix_scope_and_unsupported_instrument(self):
        for route in ('2:eu/decision/2019/22-01', '2:eu/agreement-body-act/2021/1',
                      '2:eu/directive/2020/337/1', '2:other/decision/2019/22',
                      '2:eu/directive/２０２０/337', '2:eu/regulation/2019/20001'):
            self.assertIsNone(act_candidate(route))
