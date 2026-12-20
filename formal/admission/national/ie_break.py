import re,subprocess,pathlib
raw=pathlib.Path('Spread.lean').read_text().splitlines()
lines=['import Quota','import Scatter','open Roster Trade']; expected=set()
for line in raw:
 if line.startswith('def xs'):lines.append(line)
 elif line.startswith('theorem win') or line.startswith('theorem fail'):
  name=re.search(r'xs\d+',line)[0]
  expected.add(len(lines)+1)
  claim='test '+name
  if line.startswith('theorem win'):claim='¬ '+claim; via='mt (complete _ _ _ _ _ _).mp (by decide)'
  else:via='(complete _ _ _ _ _ _).mpr (by decide)'
  lines.append('example : '+claim+' := '+via)
if len(expected)!=36:raise ValueError('coverage')
q=subprocess.run(['lean','-j1','--stdin'],input='\n'.join(lines)+'\n',text=True,stdout=subprocess.PIPE,timeout=45)
err=re.findall(r'^<stdin>:(\d+):\d+: error: (.*)',q.stdout,re.M)
if q.returncode!=1 or {int(i)for i,e in err}!=expected or len(err)!=36 or not all('decide' in e for i,e in err):
 print(err[:3]);raise ValueError('attack')
print(len(expected),'opposite labels refused by decide')
