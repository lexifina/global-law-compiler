"""scoped audit; algorithm controls only, no new admission."""
import sys,re,json,hashlib,collections,random
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in [['create'],['check']]
root=P('..').resolve() if sys.argv[1]=='check' else P('../z3-kit-bands-im-c34cd1ef0365').resolve()
sys.path.insert(0,str(root.parent/'tools'))
import holdout1 as ho,band_fold1 as fold,mixed_plain1 as m
H=lambda b:hashlib.sha256(b).hexdigest()
def lines(name):return [json.loads(b) for b in (root/(name+'.jsonl')).read_bytes().splitlines()]
assert H((root/'manifest.jsonl').read_bytes())=='838245d052c40223aca76c8cbedd4fb9f917ead38cf71558dbdbb93fc4fae980'
assert H((root/'ids').read_bytes())=='c34cd1ef036555d5c327015775d8a35dbf2fbbda37e99ddb60bf2ccbd53034c0'
fold.check(False)
I=(root/'ids').read_text().splitlines(); assert len(I)==len(set(I))==126
C=collections.Counter();loc=collections.Counter();panels={};keys={};seen={};reports=[]
def parse(q,c,a):
 d=q['doc'];b=(P('/data/lint')/d['file']).read_bytes();assert d['cc']=='im' and d['part']=='national' and H(b)==d['sha']==c['span']['full']
 start,end=d['start'],d['end'];w=c['span']['char_projection'];i,j=w['start'],w['end'];assert H(b[i:j])==w['sha']
 def span(l,h):
  assert start<=l<h<=end
  return {'begin':l,'end':h,'utf8':b[l:h].decode(),'sha256':H(b[l:h])}
 def find(pattern,lo,hi):
  x=re.compile(pattern.encode()).search(b,lo,hi);assert x
  return span(*x.span())
 x,y=q['rules']['rows'];u=q['unit'].split(';')[0];p=b[i:j];v=a['veto'];assert not a['admit']
 if u=='£':
  assert v!='outside currency grammar';return 'currency',{'see':'../axes.jsonl','result':v}
 assert v=='outside currency grammar'
 if u=='percent':
  assert p=='≤75% to >75%'.encode() and (x,y)==([0,75],[76,77]);kind='change language'
  before=find(r'changing from',start,i);after=find(r'where that change is a change of ≥10%',j,end)
  # Crossing a seam need not satisfy the separate size phrase. No legal definition of change assumed.
  assert 75<=75<76 and 76-75<10<=76-66
  o={'before':before,'phrase':span(i,j),'after':after,'result':'Veto treating change language as a static partition. On a synthetic difference model 75→76 and 66→76 both cross but only the latter changes by at least ten points; not a finding on the meaning of change.'}
 elif u=='people' and p.startswith(b'<'):
  kind='members';assert p.startswith(b'<100 ') and p.endswith('≥100'.encode()) and (x,y)==([0,99],[100,101])
  o={'heading':find(r'Number of\s+members',start,i),'left':span(i,i+4),'right':span(j-len('≥100'.encode()),j),'result':'Candidate member-count split only. Right token contains no terminal count; 101 is a producer cap.'}
 else:
  kind='employees';assert u=='people'
  l=re.match(rb'(\d+) to (\d+)\s+employees',p);r=re.search(rb'(?:([0-9]+) to (\d+)|>(\d+))\Z',p);assert l and r and l.end()<r.start()
  assert x==list(map(int,l.groups()))
  right=find(r'\s+employees',j,end);assert right['begin']==j
  if r[3]:
   assert y[0]==int(r[3])+1;claim='Open-ended right token; supplied upper bound is not in the token.'
  else:
   assert y==[int(r[1]),int(r[2])];claim='Bounded numeral pair only; intervening table columns and applicability not validated.'
  o={'left':span(i,i+l.end()),'right':span(i+r.start(),right['end']),'result':claim}
 return kind,o

# Inputs stripped of expected sign, type of control, producer witness, legal metadata and event order.
def enqueue(i,label,d,r,answer):
 tag=H((label+'|'+i).encode());assert tag not in panels
 panels[tag]=(tuple(d),tuple(map(tuple,r['rows'])))
 keys[tag]=(i,label,tuple(map(tuple,answer)))

def by_ticks(d,rows):
 # Separate literal implementation, only for this finite panel.
 bad=[];assert 0<=d[1]-d[0]<1000
 for t in range(d[0],d[1]+1):
  n=0
  for a,b in rows:
   if a<=t<=b:n+=1
  if n==1:continue
  if bad and bad[-1][1]+1==t:bad[-1]=(bad[-1][0],t)
  else:bad.append((t,t))
 return tuple(bad)

def by_sets(d,rows):return m.runs('bands',list(d),dict(rows=[list(row) for row in rows]))

def masked(fun):
 return {t:fun(*panels[t]) for t in sorted(panels)}

def add_pair(i,k):
 # Independent fresh fixture/case keys from existing generator, one of each parity per receipt.
 for bit in (0,1):
  d,n,p,y=ho.fresh('bands',2*k+bit);assert y and d[0]<y[0][0]<d[1]
  name=['missing','double'][bit];enqueue(i,name+' clean',d,n,[]);enqueue(i,name+' fault',d,p,y)
 # Restricted to disjoint rows. For supplied-domain erasure use positive and clean completions independent of original endpoints.

def erase(i,d):
 l,h=d;assert h-l>=3
 # Both rows and the domain survive; the first bound is chosen solely from the domain.
 for n,t in [('closed',l+1),('gap',l+2)]:
  enqueue(i,'erased '+n,d,dict(rows=[[l,l],[t,h]]),[] if n=='closed' else [[l+1,l+1]])
 return {'clean':[[l,l],[l+1,h]],'fault':[[l,l],[l+2,h]],'replay':f'Tick {l+1} belongs to the right row of the clean completion and to neither row after its start moves one step.'}
for k,(i,s,c,a,r,mf,quality) in enumerate(zip(I,*map(lines,['sources','cards','axes','profiles','manifest','quality']),strict=True)):
 assert all(z['original_id']==i for z in (s,c,a,r,mf));assert quality==mf['official_unchanged'] and quality['id']==i
 assert mf['q_before']==mf['q_after']==quality['q']==0 and mf['points']==quality['points']
 assert mf['new_id'] is None and mf['disposition']=='retired_plain' and quality['remaining']==['L014']
 assert not any((mf['excellent_before'],mf['excellent_after'],quality['excellent'])) and quality['failed']
 assert mf['gates']=={x:quality[x] for x in ('verified','failed')};assert len(mf['angles'])==5
 q=s['record']['question'];d=q['domain'];rows=q['rules']['rows'];hit=bool(c['base']['answer']);core=s['lift']['core']
 assert q['second'] is None and s['route']['count']=='plain' and s['route']['reported']==hit
 assert s['lift']['erased']==s['lift']['erased_axis']==['sat','sat'] and s['attack']['erased_opposite']=='sat'
 assert s['lift']['box']==s['attack']['box']=='sat' and c['background']['valid'] and c['swapped_fails']
 assert s['provenance']['global_twin']!=hit and hit!=bool(c['twin']['answer'])
 assert (not core) if hit else set(core)==set(s['lift']['facts'])
 assert all(not b['hit'] for b in q['decided']) and s['attack']['replay']
 assert s['record']['id']==mf['question_id']
 prior=seen.setdefault(mf['question_id'],i);assert prior==mf['same_question_first'];C['first' if prior==i else 'duplicate']+=1
 kind,spans=parse(q,c,a);j=q['doc']['prov_id'].split('#')[-1];loc[j,kind,hit]+=1
 C[kind]+=1;local=[n for n,v in c['base']['fields'].items() if v['effect']!='global'];assert len(local)==2*int(hit)
 for side,obj in [('base',q),('twin',q['twin'])]:enqueue(i,side,d,obj['rules'],c[side]['answer'])
 add_pair(i,int(H(i.encode())[:15],16));erased=erase(i,d)
 # Test the stated domain as a premise too. Extend both outer ends independently.
 for label,new,answer in [('lower',[d[0]-1,d[1]],[[d[0]-1,d[0]-1]]+c['base']['answer']),('upper',[d[0],d[1]+1],c['base']['answer']+[[d[1]+1,d[1]+1]])]:
  enqueue(i,'axis '+label,new,q['rules'],answer)
 # Static audit notes are not licence to assign a score. Distinguish an unverified gate from a demonstrated fault.
 labels={
 'L001':'Narrow claim only: '+s['audit_actual'],
 'L002':'Not constant on erased completions; twin.x alone suffices for both supplied signs.',
 'L003':'Shared producer input; two algorithms below are not two legal readers.',
 'L004':'Cannot certify producer independence. Synthetic fault keys constructed before either replay, not learned from solver.',
 'L005':'Satisfiable box; first domain tick lies in exactly one row.',
 'L006':'Supplied ordered endpoints decide the result. No necessity for legal premises established.',
 'L007':'Exactly-one tested at every integer of this finite domain, not whether the clauses govern.',
 'L008':'Calculation on supplied endpoints; reject as legal evidence.',
 'L009':'First receipt in this seal class: '+prior,
 'L010':'Existing plain route4 consumer; no independent downstream proof use certified.',
 'L011':'Global result reverses, not just a local edit.',
 'L012':'Historical facts block SAT; the first tick is a constructive example.',
 'L013':'Positive base: no unsat core expected.' if hit else 'Negative base: lifted core names all four locked endpoints, not provisions.',
 'L014':'Block. Second reading absent.',
 'L015':'Unit, guards and legal axis not established facts; see byte screen.',
 'L016':('Local-only base fields under single release: '+','.join(local)) if local else 'All base fields globally sensitive singly in schema; not a test of all textual assumptions.',
 'L017':'Not a comparison of two singleton evaluations, but consecutive-endpoint arithmetic suffices.',
 'L018':'Full hash and projected bytes match; no conclusion on semantic binding.',
 'L019':'Both signs possible on explicit erasure of four endpoints, fixed domain.'}
 assert set(labels)==set(mf['defects'])=={f'L{x:03}' for x in range(1,20)}
 reports.append(dict(original_id=i,status='complete',outcome='retired_plain',locator=j,category=kind,screen=spans,erasure=erased,tests=labels,global_hit=hit,official_credit=False))
assert len(panels)==len(keys)==1260
# Independent algorithms, no expectations passed; controls decoded only after both are run.
A=masked(by_ticks);B=masked(by_sets);scores={};byid=collections.defaultdict(dict)
for name,ans in [('enumeration',A),('interval algebra',B)]:
 tally=collections.Counter()
 for t,(i,label,want) in keys.items():
  got=ans[t];tally['hit' if want and got else 'miss' if want else 'false' if got else 'clean']+=1
  assert got==want,(i,label,name)
  if name=='enumeration':byid[i][label]=dict(tag=t,domain=panels[t][0],rows=panels[t][1],expected=want,ticks=A[t],sets=B[t])
 scores[name]=dict(tally)
assert A==B
for out in reports:
 t=byid[out['original_id']];assert len(t)==10;out['panel']=t
for l in sorted(next(iter(byid.values()))):
 scores[l]=sum(bool(r[l]['expected']) for r in byid.values())
summary=dict(counts=C,scores=scores,unique_panels=len(set(panels.values())),locators=[[*k,n] for k,n in sorted(loc.items())])
def emit(n,b):
 if sys.argv[1]=='create':
  with open(n,'xb') as f:f.write(b)
 else:assert P(n).read_bytes()==b
emit('scope.jsonl',''.join(m.enc(z)+'\n' for z in reports).encode());emit('totals.json',(m.enc(summary)+'\n').encode())
print(m.enc(summary))
