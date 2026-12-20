from boxes import *
import subprocess,sys,re
ROOT=HERE.parents[1];bulk=ROOT/'formal-bulk'
J=lambda o:json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':'))
contexts={h['sample']:h for h in rows('sample.jsonl')}
contexts.update({h['sample']:h for h in rows('pieces.jsonl')if h['sample']in keys})
blind={}
for name in ['review.tsv','control.tsv']:
 for l in (REG/name).read_text().splitlines():
  i,r,why=l.split('\t',2);assert int(i) not in blind;blind[int(i)]=r
labels=dict(band='The second printed integer range starts other than one after the first end',cal='The printed day is impossible in the Gregorian calendar',week='The printed weekday differs from the Gregorian weekday')
scope=dict(band='first two leading increasing closed integer ranges, printed order, same integer scale only; no completeness claim',cal='one displayed date, Gregorian 1600-2199, no claim about legal effect',week='one displayed weekday and date together, Gregorian 1600-2199, Monday zero, no claim about legal effect')
# No verdict in context input; pin to a unique verbatim occurrence around the anchor, not an asserted tuple.
def context(i):
 t=get(i);a=anchors[i];h=contexts[i];txt=h['text'];s=h['start'];assert txt[s:h['stop']]==t
 data=P(a['path']).read_bytes();p=a['start'];q=a['end'];before=txt[:s];after=txt[h['stop']:]
 def variants(u):return [u.encode(),u.replace('\n','\r\n').encode()]
 assert any(data[:p].endswith(v)for v in variants(before)) and any(data[q:].startswith(v)for v in variants(after))
 return before,after,h['g'].split('|')[1]

def evidence(ids,mutate=True):
 texts=[];lines=[]
 for i in ids:
  pre,post,l=context(i);t=get(i);k=keys[i]
  for m in [t,*(changes(i,t)if mutate else [])]:
   texts.append((i,m));lines.append(J([pre+m+post,l,k,len(pre),len(pre)+len(m)]))
 res=subprocess.run([str(ROOT.parent/'venv/bin/python'),'-B',str(HERE/'channel.py')],cwd=bulk,text=True,input='\n'.join(lines)+'\n',capture_output=True,timeout=15,check=True)
 out={i:[]for i in ids}
 for (i,m),line in zip(texts,res.stdout.splitlines(),strict=True):
  op=parse(m,keys[i]);ans=decide(op);v=json.loads(line)
  assert J(v)==J([[op,ans]]),'L014 production absent or disagreement'
  # Issue the claim against production operands, compare to the independent arithmetic.
  out[i].append((v[0][0],ans,H(m.encode())))
 for i,v in out.items():
  assert blind[i]==str(int(v[0][1])),'L001 panel disagrees'
  assert v[0][2]==H(get(i).encode()),'L018'

  if mutate:assert len({x[2] for x in v})==21 and {x[1]for x in v[1:]}=={True,False},'L011'
 return out

def rootnode(i):return 'raw:'+anchors[i]['span']
def names(i,lean=False):
 raw=rootnode(i)
 g={raw:[], 'forest.cells/dates':[raw], 'fragment':[raw], 'calendar/ranges':['fragment'], 'review':[raw]}
 for x in ['Lean'] if lean else ['Z3','cvc5']:g[x]=['forest.cells/dates']
 g['agreement']=['calendar/ranges','review']+(['Lean'] if lean else ['Z3','cvc5'])
 return g
def digests(lean=False):
 files=[bulk/(k+'.py') for k in ('rules','forest','numbering')]+[HERE/k for k in ('source.py','channel.py','boxes.py','cards.py','main.py','run')]+[REG/k for k in ('review.tsv','control.tsv','anchors.jsonl','sample.jsonl','control.jsonl','pieces.jsonl')]
 files.extend(bulk/k for k in 'common.py scope.re gate.so deps/dates.json deps/regions.json deps/pairs.json deps/ref/cite_forms.yaml deps/eu_cite.py deps/shared.py'.split())
 if lean:files.extend([HERE/'Bridges.lean', HERE/'general.py'] + [REG/('Seal.'+x) for x in ('lean','olean')]+[ROOT/'formal/Juris'/(k+'.'+x)for k in ('Checks','Literal','Reading','Intervals')for x in ('lean','olean')])
 return {str(p.relative_to(ROOT)):H(p.read_bytes())for p in files}

def card(i,twin):
 k=keys[i];op=parse(get(i),k);ans=decide(op)
 return dict(kind='SMT',id=i,witness=anchors[i],failure=anchors[twin],sentence=labels[k]+('.'if ans else ': no.'),scope=scope[k],falsifier=labels[k]+(': no.'if ans else '.'),extracted='forest.cells/dates',checked='fragment + calendar/ranges + blind panel',graph=names(i),failureGraph=names(twin),uses='Triaging printed '+k+' fragments only',direction='SAT alert; require opposite UNSAT'if ans else 'UNSAT alert; require feasible opposite',facts=op,expected=ans,tools=digests(),statement=H(program(op).encode()))

if __name__=='__main__':
 out=HERE/'cards';out.mkdir(exist_ok=True);ops={}
 for i in keys:
  try:ops[i]=evidence([i])[i][0][:2]
  except AssertionError:continue
 print(len(ops))
 good=[]
 for i,(op,ans)in ops.items():
  if program(op) in good:continue
  twin=next(j for j,(o,r)in ops.items()if r!=ans and o[0]==op[0]);good.append(program(op))
  (out/f'{i}.json').write_text(J(card(i,twin))+'\n');(out/f'{i}.smt2').write_text(program(op))
