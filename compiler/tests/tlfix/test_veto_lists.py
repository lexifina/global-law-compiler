"""Run against the reviewed, extracted Python ledger reader, never the shell."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


@unittest.skipUnless(os.getenv('GLC_REVIEWED_VETO_PY'), 'supply reviewed reader')
class ListTokens(unittest.TestCase):
    def test_both_positions(self):
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        pair = ('glc-p1-uk', 'glc-p2-ee')
        with tempfile.TemporaryDirectory() as tmp:
            receipt, ledger = Path(tmp, 'a'), Path(tmp, 'f')
            for branch in (*pair, 'glc-f-courts'):
                receipt.write_text(json.dumps({
                    'branch': branch, 'commit': 'a' * 40, 'pass': True,
                    'stage': 'B1', 'verifier': 'glc-verify5',
                }))
                for key in ('branch', 'branches'):
                    for sep in (',', ' ', ';\u00a0'):
                        with self.subTest(branch=branch, key=key, sep=sep):
                            ledger.write_text(json.dumps([{
                                'id': 'F', 'status': 'open', 'severity': 'breaks',
                                key: ['glc-p4-pl', sep.join(pair)],
                            }]))
                            result = subprocess.run(
                                [sys.executable, '-IB', str(parser), branch, 'a', 'f'],
                                cwd=tmp, text=True, capture_output=True, timeout=5, check=True,
                            )
                            expected = 'REFUSE' if branch in pair else 'OK'
                            self.assertEqual(result.stdout.partition('\t')[0], expected)

    def test_separator_only_item_is_malformed_even_with_valid_sibling(self):
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        branch = 'glc-f-courts'
        with tempfile.TemporaryDirectory() as tmp:
            receipt, ledger = Path(tmp, 'a'), Path(tmp, 'f')
            receipt.write_text(json.dumps({
                'branch': branch, 'commit': 'a' * 40, 'pass': True,
                'stage': 'B1', 'verifier': 'glc-verify5',
            }))
            for key in ('branch', 'branches'):
                for item in (',', ';', '\u3000,\u00a0;\t', 'glc-p1-uk;glc-p2-ee'):
                    with self.subTest(key=key, item=item):
                        ledger.write_text(json.dumps({'flags': [{
                            'id': 'F', 'status': 'open', 'severity': 'breaks',
                            key: ['glc-p4-pl', item],
                        }]}))
                        result = subprocess.run(
                            [sys.executable, '-IB', str(parser), branch, 'a', 'f'],
                            cwd=tmp, text=True, capture_output=True, timeout=5, check=True,
                        )
                        if item.startswith('glc-'):
                            self.assertTrue(result.stdout.startswith('OK\t'), result.stdout)
                        else:
                            self.assertTrue(result.stdout.startswith('REFUSE\t'), result.stdout)
                            self.assertIn('branch fields malformed', result.stdout)

    def test_joint_fields_veto_names_the_target_not_a_malformed_row(self):
        """Rejecting every composite as malformed would also block unrelated jobs."""
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        targets = ('glc-core-id', 'glc-verify', 'glc-f-courts-repo')
        with tempfile.TemporaryDirectory() as tmp:
            receipt, ledger = Path(tmp, 'a'), Path(tmp, 'f')
            for branch in (*targets, 'glc-f-courts'):
                receipt.write_text(json.dumps({
                    'branch': branch, 'commit': 'a' * 40, 'pass': True,
                    'stage': 'B1', 'verifier': 'glc-tloga' if branch == 'glc-verify' else 'glc-verify5',
                }))
                for fields in (('branch', 'branches'), ('branches', 'branch')):
                    with self.subTest(branch=branch, fields=fields):
                        ledger.write_text(json.dumps({'flags': [{
                            'id': 'F', 'status': 'open', 'severity': 'breaks',
                            fields[0]: 'glc-p1-uk', fields[1]: ['; '.join(targets)],
                        }]}))
                        result = subprocess.run(
                            [sys.executable, '-IB', str(parser), branch, 'a', 'f'],
                            cwd=tmp, text=True, capture_output=True, timeout=5, check=True,
                        )
                        if branch in targets:
                            self.assertTrue(result.stdout.startswith('REFUSE\t'), result.stdout)
                            self.assertIn(f'F: open breaks flag on {branch}', result.stdout)
                        else:
                            self.assertTrue(result.stdout.startswith('OK\t'), result.stdout)

    def test_validate_each_token_after_splitting(self):
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        branch = 'glc-p2-ee'
        with tempfile.TemporaryDirectory() as tmp:
            receipt, ledger = Path(tmp, 'a'), Path(tmp, 'f')
            receipt.write_text(json.dumps({
                'branch': branch, 'commit': 'a' * 40, 'pass': True,
                'stage': 'B1', 'verifier': 'glc-verify5',
            }))
            for key in ('branch', 'branches'):
                for token in ('glc-p1-uk|glc-p2-ee', 'glc-p2-ee/', 'not-a-branch',
                              'glc-p2-ee\u200b', 'glc-', 'main', 'glc-p2-ee-2'):
                    scalar = 'glc-p4-pl; ' + token
                    for value in (scalar, ['glc-core-id', scalar]):
                        with self.subTest(key=key, value=value):
                            ledger.write_text(json.dumps([{
                                'id': 'F', 'status': 'open', 'severity': 'breaks', key: value,
                            }]))
                            result = subprocess.run(
                                [sys.executable, '-IB', str(parser), branch, 'a', 'f'],
                                cwd=tmp, text=True, capture_output=True, timeout=5, check=True,
                            )
                            if token in ('main', 'glc-p2-ee-2'):
                                self.assertTrue(result.stdout.startswith('OK\t'), result.stdout)
                            else:
                                self.assertIn('REFUSE\t', result.stdout)
                                self.assertIn('branch fields malformed', result.stdout)

    def test_malformed_field_is_not_hidden_by_valid_peer(self):
        """Missing is optional; an explicit name field must contain valid names."""
        parser = Path(os.environ['GLC_REVIEWED_VETO_PY']).resolve(strict=True)
        branch = 'glc-p2-ee'
        with tempfile.TemporaryDirectory() as tmp:
            receipt, ledger = Path(tmp, 'a'), Path(tmp, 'f')
            receipt.write_text(json.dumps({
                'branch': branch, 'commit': 'a' * 40, 'pass': True,
                'stage': 'B1', 'verifier': 'glc-verify5',
            }))
            for key, peer in (('branch', 'branches'), ('branches', 'branch')):
                for value in (None, ',;\u202f', [';'], 'glc-p1-uk', ['glc-p1-uk']):
                    with self.subTest(key=key, value=value):
                        ledger.write_text(json.dumps([{
                            'id': 'F', 'status': 'open', 'severity': 'breaks',
                            key: value, peer: ['glc-core-id,glc-verify'],
                        }]))
                        result = subprocess.run(
                            [sys.executable, '-IB', str(parser), branch, 'a', 'f'],
                            cwd=tmp, text=True, capture_output=True, timeout=5, check=True,
                        )
                        if value in ('glc-p1-uk', ['glc-p1-uk']):
                            self.assertTrue(result.stdout.startswith('OK\t'), result.stdout)
                        else:
                            self.assertIn('F: branch fields malformed', result.stdout)
