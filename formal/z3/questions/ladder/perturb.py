"""Ensure salient perturbations actually break arguments."""
import re, subprocess, tempfile, resource, hashlib, json
from pathlib import Path
D=Path('ladder')
original=(D/'Cut.lean').read_text().split('end Schedule')[0]
mutations=[('arithmetic','u * factor r x y','u * factor r (100-x) y','theorem inRow'),
 ('scope','(s : atRow x = atRow z)','(s : atRow x = atRow x)','theorem joins'),
 ('joins','p x ≠ p (x+1)','p x = p (x+1)','def gap'),
 ('gap upper','target < f q','target ≤ f q',None),
 ('gap lower','f (q-1) < target','f (q-1) ≤ target',None)]
s='import Std\n';offset=[]
for j,(label,a,b,end) in enumerate(mutations):
    text=(original if end==None else original.split(end)[0]).replace("/--","/-")
    assert text.count(a)==1
    offset.append(s.count('\n')+1)
    s+=text.split('namespace Schedule')[1].replace(a,b).join([f'namespace V{j}\n',f'\nend V{j}\n'])
offset.append(s.count('\n')+1)
with tempfile.TemporaryDirectory(dir=D) as td:
    p=Path(td)/'Tests.lean';p.write_text(s)
    r=subprocess.run([str(Path.home()/'.elan/bin/lean'),'-j1',str(p)],text=True,capture_output=True,timeout=90)
    usage=resource.getrusage(-1)
    errs=re.findall(r'Tests.lean:(\d+):\d+: error[^:]*: ([^\n]*)',r.stdout)
    assert r.returncode==1 and errs,(r.returncode,r.stdout[:450]);failure={}
    for lo,hi,(label,*_) in zip(offset,offset[1:],mutations):
        reasons=[(int(k)-lo,v[:120]) for k,v in errs if lo<=int(k)<hi]
        assert reasons and not any(re.search('unexpected|unknown|heartbeats|recursion depth|invalid |failed to synthesize|already been|ambiguous|expected token',v,re.I) for k,v in reasons),(label,reasons,r.stdout[:220])
        failure[label]=reasons[0]
    print(json.dumps(dict(cpu=usage.ru_utime+usage.ru_stime,rss=usage.ru_maxrss,
        digest=hashlib.sha256(s.encode()).hexdigest(),failure=failure)))
