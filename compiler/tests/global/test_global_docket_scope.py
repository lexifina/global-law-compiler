"""One court at a time: never infer a cross-script, cross-day or cross-court duplicate."""
import unittest

try:
    from compiler.frontends.courts_repo import overlap
except (ImportError, ModuleNotFoundError):
    overlap = None


@unittest.skipIf(overlap is None, 'repository overlap adapter not installed')
class DocketScope(unittest.TestCase):
    def test_partition(self):
        for repo, court in overlap.JUD.items():
            for number in ('12', '١٢', '۱۲', '१२', '๑๒', '十二', '፲፪', 'י״ב'):
                for mode in ('one', 'two', 'other', 'day', 'spelling', 'missing'):
                    with self.subTest(repo=repo, token=number, mode=mode):
                        row = dict(court_id=repo, number=number, decided='2024-01-01',
                                   duplicate_of='stale')
                        case = dict(court_id=court, case_number=number+'/2024',
                                    date=row['decided'], decision_id='synthetic/1')
                        if mode == 'other':
                            case['court_id'] = next(k for k in overlap.JUD.values() if k != court)
                        elif mode == 'day':
                            case['date'] = '2024-01-02'
                        elif mode == 'spelling':
                            case['case_number'] = '12' if number != '12' else '١٢'
                        elif mode == 'missing':
                            row['number'] = case['case_number'] = ''
                        cases = [case]
                        if mode == 'two':
                            cases.append(dict(case, decision_id='synthetic/2',
                                              case_number=number+'/2023'))
                        counts = overlap.annotate([row], cases, court)
                        status = {'one': 'marked', 'two': 'ambiguous'}.get(mode, 'unmatched')
                        self.assertEqual(1, counts[status])
                        self.assertEqual('synthetic/1' if mode == 'one' else None,
                                         row.get('duplicate_of'))
