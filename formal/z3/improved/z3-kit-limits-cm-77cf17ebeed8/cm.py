"""Mechanical third-party input checks, no source text output."""
from pathlib import Path as P
import re,gzip,sys,json,itertools,collections
sys.path.insert(0,str(P('../tools').resolve()))
from reforder1 import H
from share_window1 import wire
assert __debug__

def field(raw,a,b):return dict(start=a,end=b,sha=H(raw[a:b]))
def nums(raw):
 # As in roles_limits1, scan code points, then independently check byte transitions.
 text=raw.decode('utf8');digits=[];j=0
 for match in re.finditer(r'[0-9]+',text):
  s,t=match.span();a,b=[len(text[:i].encode()) for i in (s,t)]
  digits.append(dict(**field(raw,a,b),char=s,value=int(match[0])))
 runs=[]
 for yes,g in itertools.groupby(raw,lambda i:48<=i<=57):
  bs=bytes(g)
  if yes:
   value=0
   for i in bs:value=value*10+(i-48)
   runs.append(dict(**field(raw,j,j+len(bs)),char=len(raw[:j].decode()),value=value))
  j+=len(bs)
 assert runs==digits;return runs

def read(rows):
 c=collections.Counter();items=[];files=set();focus=[]
 for r in rows:
  scope=re.fullmatch(r'Candidate integer transcription for (heading|possible reference|body|editorial change) at character (\d+) against character (\d+), if homologous\. Accept exactly (\d+) and (\d+) respectively\. Not legal eligibility\.',r['scope']);assert scope
  cat=scope[1];c[cat]+=1;pair=[];vs=[];src=[]
  assert r['provenance']['src']==r['provenance']['second']=='match' and r['provenance']['permitted_source_hash']
  for j,(tag,lang) in enumerate([('doc','fr'),('second','en')]):
   d=r[tag];f=d['file'];assert d['lang']==lang and d['cc']=='cm' and d['part']=='national' and f not in files
   assert re.fullmatch('corpora/cameroon-law/constitution/'+('en/' if j else '')+r'art-[0-9]+\.md',f)
   raw=(P('/data/lint')/f).read_bytes();src.append(raw);files.add(f)
   assert field(raw,0,len(raw))=={k:d[k] for k in ('start','end','sha')}
   tokens=nums(raw);q,=[t for t in tokens if t['char']==int(scope[2+j])]
   a=q['start'];b=q['end'];n=q['value'];vs.append(n)
   assert n==int(scope[4+j]) and r['rules']['ab'[j]]==[[n,n]]
   assert (cat=='heading')==(raw[:a]==b'# Article ')
   clones=[t for t in tokens if t['sha']==q['sha'] and t!=q]
   c['digest_ambiguous']+=bool(clones);c['digest_decoys']+=len(clones)
   wrong=q['char'];c['offset_shifted']+=wrong!=a;c['silent_shift']+=wrong!=a and raw[wrong:wrong+b-a]==raw[a:b]
   # Plant a one-digit edit, and separate it from a clean same-length nonnumeric edit.
   changed=raw[:b-1]+bytes([48+(raw[b-1]-47)%10])+raw[b:];control=b'!'+raw[1:]
   for label,data,fault in [('stable',control,False),('fault',changed,True)]:
    u,=[t for t in nums(data) if t['char']==q['char']];assert (u['value']!=n)==fault and (u['sha']!=q['sha'])==fault
    assert H(data)!=d['sha'];c[label]+=1
   pair.append(dict(file=f,sha=d['sha'],operand=q,aliases=clones,rank=tokens.index(q)))
  assert pair[0]['file'].split('/')[-1]==pair[1]['file'].split('/')[-1]
  c['different_ranks']+=pair[0]['rank']!=pair[1]['rank']
  items.append(dict(id=r['id'],category=cat,files=pair))
  if vs[0]!=vs[1]:focus.append((items[-1],src))
 assert len(files)==132 and len(focus)==1
 return dict(stats=c,items=items),focus[0]

def windows(item,src):
 import release_window1 as w
 from limits1 import run
 # Inspect only the two held files of the designated hit. Literal cues, no equivalence assumption.
 assert item['files'][0]['file'].endswith('/art-006.md')
 rows=[];bindings=[]
 for j,raw in enumerate(src):
  texts=raw.decode().splitlines(keepends=True);vals=[];bind=[]
  for index,formula in [('3',[
    r'vingt \((\d+)\) jours au moins et cinquante \((\d+)\) jours au plus avant',
    r'not less than (\d+) \(twenty\) days and not more than (\d+) \(fifty\) days before']),
    (['6','4'][j],[r'vingt \((\d+)\) jours au moins et cent vingt \((\d+)\) jours au plus après',
    r'not less than (\d+) \(twenty\) days and not more than (\d+) \(forty\) days after'])]:
   line,=[s for s in texts if s.startswith('('+index+') ')];a=raw.index(line.encode());m,=re.finditer(formula[j].encode(),line.encode());pp=[]
   for k in [1,2]:
    t,=[t for t in nums(raw) if t['start']==a+m.start(k) and t['end']==a+m.end(k)]
    pp.append(t)
   bind.append(dict(paragraph=index,context=field(raw,a,a+len(line.encode())),band=field(raw,a+m.start(),a+m.end()),digits=pp))
   vals.append([p['value'] for p in pp])
  assert bind[1]['digits'][1]==item['files'][j]['operand']
  rows.append(vals);bindings.append(bind)
 clean,case=[p+q for p,q in zip(*rows)];assert clean[:2]==clean[2:]
 result=[]
 for name,z in [('matched before',clean),('conditional after',case),('reversed sensitivity',case[2:]+case[:2])]:
  a,b,c,d=z;intervals=run(0,max(b,d),*z);card={x for x in range(max(b,d)+1) if (a<=x<=b)!=(c<=x<=d)}
  assert card=={x for seq in intervals for i,k in seq for x in range(i,k+1)}
  # Compare release thresholds to all feasible integral decisions with delays x=0..max+1.
  panel=[]
  for reset in [False,True]:
   adaptive=fixed=-1;prev=None;firstempty=None;firstgap=None
   for x in range(max(b,d)+2):
    possible={t for t in range(c,d+1) if t>=x and a<=t-(x if reset else 0)<=b}
    prev=possible if prev is None else prev&possible
    if prev:fixed=x
    if not possible and firstempty is None:firstempty=x
    if firstempty is None:
     adaptive=x
     if not prev and firstgap is None:firstgap=x
     assert min(possible)==w.day(w.Ints,a,c,x,reset)
   assert (fixed,adaptive)==w.thresholds(*z,reset)
   panel.append(dict(reset=reset,fixed=fixed,adaptive=adaptive,first_empty=firstempty,first_gap=firstgap))
  result.append(dict(name=name,z=z,only=intervals,first=min(card,default=None),panel=panel))
 return dict(id=item['id'],anchors=bindings,windows=result)

def main():
 from release_window1 import suite
 from impossible1 import Z3
 mode,=sys.argv[1:];assert mode in ('plan','stage','check')
 def save(name,b):
  if mode=='check' or P(name).exists():assert P(name).read_bytes()==b,name
  else:
   with open(name,'xb') as f:f.write(b)
 db=suite();smt=db.data.encode();save('release.smt2',smt)
 save('release-plan.json',wire(dict(z3=Z3,stream=H(smt),queries=db.db))+b'\n')
 if mode=='plan':return
 out=P('release.out').read_bytes();assert out==db.answers()
 r,f=read(json.load(gzip.open('sources.json.gz'))['rows']);save('addresses.json.gz',gzip.compress(wire(r),mtime=0))
 w=windows(*f);save('bands.json',wire(w)+b'\n')
 print('addresses',dict(r['stats']));print('bands',w['windows']);print('SMT',sum(len(x['users']) for x in db.db.values()),len(db.db),collections.Counter(out.split()),H(smt),H(out))
if __name__=='__main__':main()
