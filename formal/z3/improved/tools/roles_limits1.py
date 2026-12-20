"""Mechanical PH role diagnostics only.
One post-inspection profile, not a blind reader, translation or legal fact.
Separate raw lexical scan from scope selection. No references to expected answers in scan.
"""
import collections as C, json, re, hashlib, gzip, sys
from pathlib import Path as P
assert __debug__
def sha(b): return hashlib.sha256(b).hexdigest()
def encode(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
base=P('/data/lint/corpora/philippines-law/constitution/constitution').resolve()
# Deliberately narrow markers. Spelling variants are visible in each cue, not normalized text.
cues=[('section',r'\b(?:Section|Seksyon|Sekyon) $'),
 ('paragraph',r'\b(?:paragraph \(?|Talatataan |Talataan (?:bilang )?)$'),
 ('paragraph-list-tail',r'\b(?:paragraphs|talaan) \([0-9]+\) (?:and|at) \($'),
 ('instrument',r'\b(?:Proclamation No\.|Proklamasyon Bilang) $'),
 ('year-context',r'\b(?:expiration in|pagwawakas sa|May,|Mayo,) $'),
 ('day-context',r'\b(?:January|Enero|February|Pebrero|June|Hunyo) $')]
heading=re.compile(r'^# (?:Article [IVXL]+, Section|Artikulo [IVXL]+, Seksyon) ([0-9]+)\n')
leader=re.compile(r'(?:SECTION|SEKSYON|SEKSYONS|SEKYON) ([0-9]+)\. ')

def role(text,m,h,l):
 start=m.start(); prefix=text[:start]
 if h.span(1)==m.span():return 'heading',h.start()
 if l:
  if l.span(1)==m.span():return 'leader',l.start()
  if start==l.end()+1 and text[l.end()]=='(' and text[m.end()]==')':return 'initial-item',l.start()
 for name,pat in cues:
  hit=re.search(pat,prefix)
  if hit:return name,hit.start()
 return 'other',start

def scan(raw):
 text=raw.decode();h=heading.match(text);assert h
 l=leader.match(text,h.end());ranks=C.Counter();out=[]
 for m in re.finditer('[0-9]+',text):
  cat,cu=role(text,m,h,l);ranks[cat]+=1
  a,b=[len(text[:i].encode()) for i in m.span()];u=len(text[:cu].encode())
  assert raw[a:b].decode()==m[0]
  out.append(dict(char=m.start(),span=[a,b],sha=sha(raw[a:b]),number=int(m[0]),role=cat,rank=ranks[cat],cue=[u,b],cue_sha=sha(raw[u:b])))
 return out

def load(d,lang):
 assert d['lang']==lang and d['cc']=='ph' and d['act_id']=='constitution/constitution'
 p=(P('/data/lint')/d['file']).resolve(); assert base in p.parents
 raw=p.read_bytes();assert d['start']==0 and d['end']==len(raw) and sha(raw)==d['sha']
 tokens=scan(raw)
 # second representation of whole tokens: byte transitions, no regex/character indices
 runs=[];prev=False
 for i,v in enumerate(raw+b' '):
  digit=48<=v<=57
  if digit and not prev:begin=i
  if prev and not digit:runs.append([begin,i])
  prev=digit
 assert runs==[t['span'] for t in tokens]
 return dict(file=d['file'],full_sha=sha(raw),tokens=tokens)

def key(t):return (t['role'],t['rank'])
def operands(r):
 assert r['second']['prov_id']==r['doc']['prov_id']+'~2'
 docs=[load(r[k],lang) for k,lang in [('doc','en'),('second','fil')]]
 scope=re.fullmatch(r'Candidate integer transcription for (heading|body|possible reference) at character (\d+) against character (\d+), if homologous\. Accept exactly (\d+) and (\d+) respectively\. Not legal eligibility\.',r['scope']);assert scope
 area=scope[1];selected=[]
 for j,doc in enumerate(docs):
  tokens=doc['tokens'];pos=int(scope[2+j]);v=int(scope[4+j]);t,=[t for t in tokens if t['char']==pos]
  assert t['number']==v and r['rules']['ab'[j]]==[[v,v]] and t['role']!='other'
  assert (area=='heading')==(t['role']=='heading')
  selected.append(t)
 return area,docs,selected

def aligned(src,other):
 # role plus occurrence within one file is only a mechanical candidate; no semantic assurance
 y,=[t for t in other['tokens'] if key(t)==key(src)]
 return y

def audit(row,stats):
 area,docs,(a,b)=operands(row);A,B=docs;bb=aligned(a,B);aa=aligned(b,A)
 crossed=key(a)!=key(b);v=a['number']!=b['number'];assert v==row['attack']['global_hit']
 stats['rows']+=1;stats['area:'+area]+=1;stats['crossed']+=crossed;stats['numerically_distinct']+=v
 stats['same_role_distinct']+=v and not crossed
 def pair(x,y):
  return dict(spans=[x['span'],y['span']],roles=[key(x),key(y)],different=x['number']!=y['number'])
 pairs=[pair(a,bb),pair(aa,b)]
 if crossed:
  assert not any(p['different'] for p in pairs)
  stats['cross_to_equal_pairs']+=2
 alternatives=[]
 for j,operand in enumerate((a,b)):
  for t in docs[j]['tokens']:
   if t['number']==operand['number'] and t!=operand:
    assert key(t)!=key(operand) and t['sha']==operand['sha']
    alternatives.append([j,t['span'],key(t)])
 stats['relocations']+=len(alternatives);stats['relocatable']+=bool(alternatives)
 return dict(id=row['id'],area=area,files=docs,selected=pair(a,b),matched_by_role=pairs,
  same_digits_other_position=alternatives,disposition='different role; reject join' if crossed else 'same lexical role only; unresolved semantics')

def main():
 phase,=sys.argv[1:];assert phase in ('stage','check')
 source=json.load(gzip.open('sources.json.gz'))['rows'];stats=C.Counter();out=b''.join(encode(audit(row,stats)) for row in source)
 name=P('roles.jsonl.gz');payload=gzip.compress(out,mtime=0)
 if phase=='stage':
  with name.open('xb') as f:f.write(payload)
 else:assert name.read_bytes()==payload
 print('Held roles',dict(stats))
if __name__=='__main__':main()
