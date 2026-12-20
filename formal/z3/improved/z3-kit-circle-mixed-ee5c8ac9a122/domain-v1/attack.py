"""Corrupt only in-memory copies and require assertion failures in the consumer."""
import io,sys,json,contextlib,runpy
from unittest.mock import patch
from copy import deepcopy
assert __debug__
forms=json.load(open('forms.json'));key=next(k for k in forms if k.startswith('d817'))
def check(data):
 with patch('builtins.open',return_value=io.StringIO(json.dumps(data))),contextlib.redirect_stdout(io.StringIO()):
  runpy.run_path('verify.py')
check(forms)
for name in ('unsound set','missing set','irrelevant lock','swap contract','erase witness','bad point','bad toggle'):
 data=deepcopy(forms);f=data[key];profile=f['schema']['table'];c=profile['cores'][0]
 if name=='unsound set':c['keep'].pop()
 if name=='missing set':profile['cores'].pop()
 if name=='irrelevant lock':c['keep'].append('flip0')
 if name=='swap contract':f['schema']=f['relaxed']
 if name=='erase witness':del c['delete'][c['keep'][0]]
 if name=='bad point':c['delete'][c['keep'][0]]['points']=f['base']
 if name=='bad toggle':profile['release']['yes0_0_from']=f['relaxed']['table']['release']['yes0_0_from']
 assert data!=forms
 try:check(data)
 except AssertionError:continue
 raise ValueError(name)
print('Consumer accepted clean package; seven in-memory corruptions rejected.')
