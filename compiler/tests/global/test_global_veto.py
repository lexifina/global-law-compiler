"""Ledger controls. Supply only the reviewed Python parser, not a shell script."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


@unittest.skipUnless(os.getenv('GLC_REVIEWED_VETO_PY'), 'external parser required')
class Veto(unittest.TestCase):
    branch = 'glc-p1-uk'
    other = 'glc-p2-ee'
    flag = dict(id='FLAG-test', status='open', severity='breaks', branch=branch)
    record = dict(branch=branch, commit='a'*40, verifier='glc-verify', **{'pass': True})

    def check(self, expected, flags=None, record=None):
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        with tempfile.TemporaryDirectory() as d:
            Path(d, 'a').write_text(json.dumps(self.record if record is None else record))
            Path(d, 'f').write_text(json.dumps([] if flags is None else flags))
            proc = subprocess.run([sys.executable, '-IB', str(parser), self.branch, 'a', 'f'],
                                  cwd=d, text=True, capture_output=True, timeout=5, check=True)
            self.assertEqual(proc.stdout.partition('\t')[0], expected, proc.stdout)

    def test_valid(self):
        for rows in [[], [dict(self.flag, branch=self.other)], [dict(self.flag, status='reconciled')]]:
            with self.subTest(rows=rows):
                self.check('OK', rows)

    def test_veto(self):
        for value in (self.branch, [self.branch, self.other], self.branch+','+self.other,
                      [self.branch+','+self.other], [self.branch+' '+self.other]):
            with self.subTest(branch=value):
                self.check('REFUSE', [dict(self.flag, branch=value)])

    def test_ledger_shape(self):
        for change in (dict(severity=None), dict(severity=[]), dict(branch=None, branches=[None]),
                       dict(branch=[{}])):
            with self.subTest(change=change):
                self.check('REFUSE', [self.flag | change])

    def test_acceptance_shape(self):
        for change in ({'pass': 'true'}, dict(verifier='glc-verify-other'), dict(branch=self.other),
                       dict(commit='a'*40+' glc-verify', verifier='glc-tlg')):
            with self.subTest(change=change):
                self.check('REFUSE', record=self.record | change)

    def test_baseline_ledger(self):
        receipt = dict(self.record, stage='B1', verifier='glc-verify2')
        for field in ('branch', 'branches'):
            for value, result in (([self.other], 'OK'), ([self.other, self.branch], 'REFUSE'),
                                  ([self.other + ',' + self.branch], 'REFUSE'),
                                  ([self.other + ' ' + self.branch], 'REFUSE')):
                flag = dict(self.flag)
                del flag['branch']
                flag[field] = value
                with self.subTest(field=field, value=value):
                    self.check('OK', [dict(flag, severity='risk')], receipt)
                    self.check(result, [flag], receipt)

    def test_delimiter_parity(self):
        receipt = dict(self.record, stage='B1', verifier='glc-verify5')
        for field in ('branch', 'branches'):
            for sep in (';', '\t', '\u00a0', '\u3000', ' ,; '):
                value = self.other + sep + self.branch
                with self.subTest(field=field, separator=repr(sep)):
                    row = {k: v for k, v in self.flag.items() if k != 'branch'}
                    self.check('REFUSE', [row | {field: value}], receipt)
                    self.check('OK', [row | {field: [value], 'status': 'reconciled'}], receipt)
                    self.check('REFUSE', [row | {field: [value]}], receipt)
