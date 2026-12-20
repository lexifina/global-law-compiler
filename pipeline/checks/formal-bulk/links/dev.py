"""Reconstruct development positions in-memory; emit only constrained syntax and resolution signatures."""
from pathlib import Path
import json,re,graph,sys
from collections import Counter,defaultdict
h=Path('../links');keys=json.loads((h/'keys.json').read_text());out={};cols=Counter();foreign=Counter()
lex=re.compile(r'(?i)(?<!\w)(?:art\w{0,7}|[s§]ec\w{0,8}|subsec\w{0,8}|par\w{0,9}|ust|art|rozp\w{0,8}|pkt|prz\w{0,8}|inciso|punkt\w{0,6}|[a-z]*gesetz\w*|[a-z]*code|loi|ley|law|act|lei|decreto|decree|chapter|chapitre|titre|ordonnance|regulations?|décret|al[ií]nea|lit|paragraph\w*|l\.|l[’\x27]article|rule|order|annexe?|annex|schedule|no|n[roº°]|del|clause|глава|статья|ст\.|стать\w{1,3}|čl\w{0,6}|odst|abs\w{0,4}|lettre|esta|this|desta|presente|de|do|da|dans|du|n|[lrd])[.°ºª]?\b|[§№条條項号款第조항호]|[().\-/]|\d{1,6}')
def calc(fp,t,l,i,k,a,p,d,cands):
 z=[]
 for m in lex.finditer(t):
  w=m[0].lower();w='#' if w.isdecimal() else w if len(w)<4 or w in ('esta','this','desta','presente') else w[:4]+'*';z.append((m.start(),w))
 out[fp]=e={'m':z[:55],'cit':[],'path':[],'admit':False};cands[i]=(fp,t,a,e)
def merge(p,d,cands):
 if not cands:return
 q=graph.cstat(p,d);assert not q or q[0]>=0
 if q:
  for i,a,b,raw,act,j,path,r,gr in graph.joined(p/'citations.parquet',cands):
   fp,t,owner,e=cands[i]
   if a is None or a<0 or not b or b<=a or not raw or t[a:b]!=raw:continue
   e['cit'].append([a,b,r,bool(j),i==j,act==owner,bool(act),len(path or ()),gr]);e['admit']=True
  for fp,t,a,e in cands.values():e['index']=True
s=Path('pick.py').read_text();s=s[:s.index(' json.dump([total')]
s=s.replace('pos=[];N=', 'cands={};pos=[];N=').replace('     out.append(', '     calc(fp,t,l,i,k,a,p,d,cands);out.append(').replace('  assert not pos','  assert not pos;merge(p,d,cands)').replace('out=[]','out0=[]').replace('out.append','out0.append').replace('shuffle(out)','shuffle(out0)').replace('len(out)','len(out0)')
exec(compile(s+' return out0\n','pick.py','exec'),globals());rows=run(1320);assert [z[-1] for z in keys]==[z[-1] for z in rows];assert len(keys)==len(out)
json.dump([out[x[-1]] for x in keys],(h/'dev.json').open('w'))
