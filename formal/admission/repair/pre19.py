from pathlib import Path
import hashlib,zlib,json,sys
from collections import defaultdict
from groups16 import check,groups
H=lambda x:hashlib.sha256(x).hexdigest()
load=lambda f:json.load(open(f+'.json'))
def get():
 pages={};anchors=defaultdict(list);source=Path('/data/lint');ids=set()
 def take(d,p):
  file=p['file'];b=(source/file).read_bytes();assert H(b)==p['sha'] and len(b)==p['size'];z=b[p['start']:p['end']];aux='plain'
  if 'stream_sha'in p:
   assert H(z)==p['stream_sha'];q=zlib.decompress(z);assert H(q)==p['inflated_sha'];z=b''.join(q[l:h]for l,h in p['ranges']);assert H(z)==p['literal_sha'];aux='literal'
  else:assert H(z)==p['span']
  t=z.decode();
  if p.get('encoding')=='cp1252 roundtrip':t=t.encode('cp1252').decode();aux='corrected'
  h=H(t.encode());pages[h]=t;anchors[d].append(dict(key=h,format=aux,file=file,sha=p['sha'],start=p['start'],end=p['end']))
 for f in ('first7','nation9','span8'):
  a=load(f);ids.update(r['id']for r in a['rows'])
  for k,v in a['decks'].items():
   if f=='first7':
    for p in v['segments']+([v['title']]if 'title'in v else []):take('first/'+k,p)
   elif f=='nation9':
    if v['corpus']:
     for p in v['spans']:take('nation/'+k,p)
   else:
    for side in v.get('side',{}).values():
     for p in side.get('parts',[side]):take('intl/'+k,dict(p,file=side['file']))
 assert len(ids)==432
 return dict(sorted(pages.items())),dict(anchors),ids
if __name__=='__main__':
 a,b,c=get(); print(len(a),len(b),len(c),sum(map(len,a.values())))
 if 'peek'in sys.argv:
  print(*[t[:124].replace('\n',' ')for h,t in a.items()],sep='\n')
 if 'run'in sys.argv:
  assert check('held19.locks')=={groups()[i]for i in c}
  import read19
  read19.run(a)
