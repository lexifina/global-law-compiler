"""Operational LB recall through emission, not only a string matcher."""
from tlogb_known import unchanged
import pytest
import importlib.util
import subprocess
import sys
import unittest


@unittest.skipUnless(importlib.util.find_spec('compiler.frontends.courts_repo'), 'repository profile')
class Bridge(unittest.TestCase):
    @pytest.mark.xfail(unchanged('frontends/courts_repo'), raises=AssertionError, reason='FLAG-20241 on 75039bed')
    def test_wrapped_number(self):
        # Isolate installation of profile-specific emission rules.
        code = r'''
from compiler.frontends.courts_repo import run as R
import json
R.install()
court = 'lb-repo-civil-cassation'
rows = []
for sep in [' ', '\n\n', '\n\n# عنوان\n\n']:
    s = ('---\nnumber: "33"\ndecided: "1952-05-06"\n---\n\n'
         '# قرار\n\nوحيث ان المادة' + sep + '403 من القانون تطبق.\n')
    rec = dict(decision_id='1952/33', court_id=court, decided='1952-05-06',
               _path=R.COURTS[court]['folder'] + '/1952/33.md', _text=s)
    b, _ = R.CR.build_shard(court, [rec], 'probe')
    rows.append([s.encode()[i:j].decode() for r in b.rows('reference')
                 for h,i,j in [r['span']]])
print(json.dumps(rows))
'''
        import json
        rows = json.loads(subprocess.check_output([sys.executable, '-B', '-c', code]))
        self.assertEqual(rows[0], ['المادة 403'])
        self.assertEqual(rows[2], [])
        self.assertEqual(rows[1], ['المادة\n\n403'])
