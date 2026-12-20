from pathlib import Path
import sys,collections,hashlib,json,re
R=Path('/data/lint');src=sys.argv[1];q=json.load(open(src+'.json'));ids=json.load(open(src+'.ids'));refs=[]
def matched(d,x):
 p=d['part'];u=d['unit'];sub=R/('' if p=='national' else p);repo=json.load(open(sub/'index'/u/'META.json'))['corpus_repo'];f=x['file'];t=x['snippet']
 for candidate in [sub/'corpora'/repo,R/'corpora'/repo,sub/'corpora'/u]:
  y=(candidate/f).resolve()
  if not y.is_relative_to(R) or re.search(r'(?i)lii|coe[-]ecthr|lec?ychile|\.bcn\.cl|\.bka\.gv',str(y)) or any((g/'SEALED.md').exists() for g in y.parents):continue
  if not y.is_file() or y.stat().st_size>12000000:continue
  s=y.read_text();m='exact' if t in s else 'spaces folded' if ' '.join(t.split()) in ' '.join(s.split()) else 'none'
  if m=='none' and d['words'] in s:m='phrase only'
  if m!='none':return dict(path=str(y),source_hash=hashlib.sha256(s.encode()).hexdigest(),mode=m,url_match=bool(d['url'] and d['url'] in s))
 return {}
for i,d in enumerate(q):
 x=ids.get(d['tag']);
 if not x:continue
 ms=matched(d,x)
 if not ms:print('not matched',i,d['cc'],x['file'][:75]);continue
 refs.append(dict(i=i,tag=d['tag'],**{k:v for k,v in x.items() if k!='snippet'},**ms))
print(len(refs),collections.Counter((q[r['i']]['cc'],r['mode'],r['url_match']) for r in refs));json.dump(refs,open(src+'.quotes','w'))
