"""Join checked proof, anchors, question, literal transcript, numerical dispatch and interpretation sensitivity."""
from registry import *
from collections import Counter

def ledger():
 rows=load();raw=Path('results.tsv').read_bytes();need(raw==v.call('../bound/leaf',v.LEAF,bind(rows,load())).encode(),'literal out')
 out=v.checkout(rows,raw.decode());ids={};usage=[];freq=Counter();group={};sensitivity=[]
 summary=dict(parent=v.DATA,additional=SUP,leaf=v.LEAF,bulk=v.OLD,input=H(bind(rows,load()).encode()),output=H(raw),rows=len(rows),files=len({r['path'] for r in rows}),keys=len({r['provision'] for r in rows}))
 for m,l in v.MOD.items():
  selected=[r for r in rows if r['mode']==m];n=len({r['provision'] for r in selected});t=len({tuple(facts(r)[0]) for r in selected});vals=Counter(int(facts(r)[1]) for r in selected)
  need(min(n,t)>=100 and len(vals)==2,m+' coverage')
  summary[m]=dict(rows=len(selected),keys=n,tuples=t,flags=vals[1],clear=vals[0],files=len({r['path'] for r in selected}),bulk_output=v.prior(rows,m))
 for i,(line,r) in enumerate(zip(out,rows)):
  m=r['mode'];l=v.MOD[m];xs,b=facts(r);key=v.ID(r);mod='Source'+str(i//40);p=Path(mod+'.lean');s=gen.application(r)
  need(p.read_text().count(s)==1 and Path('SourceReview.lean').read_text().count(cmd(r))==1,'proof location')
  entry=dict(id=key,application='Use.'+key,module=mod,uses=[l+'.sent',l+'.correct','Held.'+m],source=r,tuple_id=v.D([m,xs]),fields=xs,bit=int(b),
   expectation=v.EXPECT[m] if m!='band' else 'two adjoining closed integer intervals exactly partition their hull',
   assumptions=v.assumptions(r),stdout=line,leaf=v.LEAF,bulk=v.OLD)
  usage.append(v.J(entry)+'\n');grp=(r['file'],tuple(a['start'] for a in r['spans']));need(key not in ids,'id');ids[key]=i
  if grp in group:print('reused starts',group[grp],i,r['label'])
  group[grp]=i
  if m=='band':
   a,h,c,d=xs;gap=c-h;alt=gap!=0
   need(b==(gap!=1),'difference');kind='shared' if not gap else 'joined' if gap==1 else 'jump' if gap>1 else 'overlap'
   freq[r['label'],kind]+=1
   sensitivity.append(f'{key}\t{r["label"]}\t{gap}\t{int(b)}\t{int(alt)}\t{v.assumptions(r)} alternative=endpoint-meeting\n')
 print(v.J(summary));print('unique start groups',len(group),'out of',len(rows));print('shape',sorted(freq.items()))
 Path('summary.json').write_text(v.J(summary)+'\n');Path('usage.jsonl').write_text(''.join(usage));Path('sensitivity.tsv').write_text(''.join(sensitivity))
if __name__=='__main__':ledger()
