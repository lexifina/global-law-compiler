"""Calendar controls separate from any key assumption."""
import hashlib,sys
from pathlib import Path
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
def load(name,digest):
 b=Path('../tools/'+name+'.py').read_bytes();assert hashlib.sha256(b).hexdigest()==digest
 return b.decode()
def patch(s,x,y):
 assert s.count(x)==1;return s.replace(x,y)
s=load('date_limits1','f83b0daf606740c2320e70ddb8b1343ab46dae66496d4a2b40dbc880f6f7af00')
feb=load('date_limits2','7f644e1371c233d1e0132a6b831f6e5c18749b500639e22941b21e7812960d94')
ns={};exec(feb.split('exec(compile(')[0],ns)
s=patch(s,ns['old'],ns['new']);assert s.count('assert max(map(len,byA.values()))')==1
s=s.split('assert max(map(len,byA.values()))')[0]+'''
cnt.update(items=len(out),first_keys=len(byA),nonstars=sum(len(z)>1 for z in byA.values()),months=len(byMonth))
raw=(json.dumps(dict(summary=cnt,calendar=out),sort_keys=True,separators=(',',':'))+'\\n').encode()
if sys.argv[1]=='stage':
 with open('axes.json','xb') as f:f.write(raw)
else:assert Path('axes.json').read_bytes()==raw
print('Calendar only',dict(cnt))
'''
exec(compile(s,'axes','exec'),{})
s=load('coordinates_limits1','91322f3056f981682c8ad27ec13892b75072f53b381a32ebc918c0cfdc59cf23')
s=patch(s,'assert abs(a[j]-b[j])==1 and x','''wrap=u=='day of month' and (a[j],b[j])==(h,l)
 cnt['wrap']+=wrap
 assert (abs(a[j]-b[j])==1 or wrap) and x''')
exec(compile(s,'coordinates+wrap','exec'),{})
