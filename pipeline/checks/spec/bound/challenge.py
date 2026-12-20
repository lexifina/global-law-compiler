"""Private diagnostics, never submitted as sources, applications or independent votes."""
from verify import *
from copy import deepcopy

def edits(rows):
 # Two text edits per case: the first must flip and the second must preserve.
 # target outcome decided before calling either program; no source identity carried forward.
 cal=[r for r in rows if r['mode']=='cal' and not fact(r)[1]]
 wk=[r for r in rows if r['mode']=='week' and not fact(r)[1]]
 for n in range(20):
  a=cal[n];d,m,y=tokens(a)[0].split();i=fact(a)[0][2]
  yield a,[f'{32+n} {m} {y}'],[f'{i%28+1} {m} {y}']
  a=wk[n];x,_=fact(a);old=dt.date(*x[:3]);nextWeek=old+dt.timedelta(days=7)
  yield a,[calendar.day_name[(x[-1]+1)%7]+' '+tokens(a)[0].split(' ',1)[1]], [nextWeek.strftime('%A %-d %B %Y')]
  # Different edited final pairs from the first schedule rows. Test repeats and jumps separately.
  a=next(r for r in rows if r['label']=='Schedule 401');j=n+1
  yield a,['1','2',str(j+3) if j%2==0 else '2',str(j+4)],['1','2','3',*map(str,range(4,4+j))]
  # First row in the contents list ends at 49, next begins at 50.
  a=next(r for r in rows if r['label']=='Schedule 946');l,r=tokens(a);suffix=r.split(' ',1)[1]
  yield a,[l,f'{50+j}-{75+j} '+suffix],[l,f'50-{75+j} '+suffix]

def fixture(r,strings):
 t=deepcopy(r);t['issuer']='test';t['provision']='synthetic';t['path']='none';t['ref']='test';t['spans']=[]
 a=0;t['file']=H('\n'.join(strings).encode())
 for x in strings:
  z=a+len(x);t['spans'].append(dict(start=a,end=z,bytes=x,sha=H(x.encode()),near=''));a=z+1
 return t

def try_edits(rows):
 cases=[];diag=[];seen=set();counts=collections.Counter()
 for r,flip,keep in edits(rows):
  for change,text in [(True,flip),(False,keep)]:
   t=fixture(r,text);mode=t['mode'];expected=fact(r)[1]^change;xs,v=fact(t)
   need(ID(t) not in seen and tokens(r)!=text and v==expected,'edit generation');seen.add(ID(t));counts[mode,change]+=1
   cases.append(t);diag.append(dict(kind='synthetic',parent=ID(r),mode=mode,flip=change,edit=text,predict=int(expected),fields=xs))
 need(len(counts)==8 and set(counts.values())=={20},'edit balance')
 inp=''.join(map(frame,cases));out=call('./leaf',LEAF,inp)
 for e,line in zip(diag,checkout(cases,out),strict=True):e['observed']=line
 Path('edits.jsonl').write_text(''.join(J(e)+'\n' for e in diag));print('synthetic flips and stable',counts)

def refuse(name,fn,why):
 try:fn()
 except ValueError as e:
  need(str(e).startswith(why),(name,str(e))); print('rejected',name,why);return
 raise RuntimeError(name+' survived')

def attacks(rows):
 reg=set(map(ID,rows));a=next(r for r in rows if r['label']=='Schedule 946');b=next(r for r in rows if r['label']=='Schedule 401')
 for k,v,error in [('issuer','lawspec','shared/unknown author'),('issuer','UK-Lex','origin'),('checker','proof-audit','new field'),
  ('label','90.619','not a registered selection'),('provision',b['provision'],'not a registered selection'),('file',b['file'],'not a registered selection'),
  ('ref','forged','not a registered selection'),('path',b['path'],'not a registered selection'),('reading','corrected','new field'),('expected',1,'new field'),
  ('arguments',[12],'new field'),('assuming','False','new field'),('spans',[],'empty'),('spans',a['spans'][::-1],'order/length')]:
  refuse(k+'-'+str(v)[:13],lambda:bind({**a,k:v},reg),error)
 t=deepcopy(a);s=t['spans'][1];s['start']+=1;s['end']+=1;refuse('non-neighbours',lambda:bind(t,reg),'non-neighbours')
 t=deepcopy(b);t['spans'].pop(1);refuse('drop-middle',lambda:bind(t,reg),'not a registered selection')
 t=deepcopy(b);s=t['spans'][1];s['bytes']='9';refuse('edit',lambda:bind(t,reg),'unbound');s['sha']=H(b'9');refuse('rehash',lambda:bind(t,reg),'not a registered selection')
 out=Path('out.tsv').read_text();refuse('fake-trailer',lambda:checkout(rows,out.replace('end 233','end 232')),'completeness')
 refuse('reading-output',lambda:checkout(rows,out.replace('printed','proposal',1)),'row:')
 refuse('other-executable',lambda:call('../printed',LEAF,''),'hash ')
 t=rows[0];panel={i:a for i,*a in json.loads(Path('../panel.json').read_bytes())};panel[16][-1]=False
 refuse('changed-control',lambda:control(t,panel),'outside control')
 tests=[(a,['49-44 Part','50-54 Part']),(a,['44-49 Part','54-50 Part']),(a,tokens(a)[::-1]),(b,['1']),
  (b,['1','two','3']),(rows[0],['Sunday 31 April 2010']),(rows[0],['Tueday 7 May 2013']),(rows[2],['31 April 20X0'])]
 bad=[fixture(r,x) for r,x in tests];t=fixture(b,tokens(b));t['spans'].reverse();bad.append(t)
 lines=call('./leaf',LEAF,''.join(map(frame,bad))).splitlines();need(lines.pop()=='end 9','end')
 for r,line in zip(bad,lines,strict=True):
  need(line.split('\t')==[ID(r),r['mode'],'?','!',assumptions(r)],'guard');print('no answer',r['mode'],tokens(r))
 # Overlap is not an input error: first rows intersect, and the output must be positive.
 t=fixture(a,['44-49 Part','49-54 Part']);out=call('./leaf',LEAF,frame(t));checkout([t],out);need(fact(t)[1],'overlap');print('shared endpoint detected')
if __name__=='__main__':
 rows=load();try_edits(rows);attacks(rows)
