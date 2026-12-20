from ie_replay import *
import gzip,collections

def generate():
 counts=collections.Counter();buf='import Cut\nopen Trade\n'; seen=set(); marks=0
 for f in sorted(pathlib.Path('.').glob('ie-*.gz')):
  ys=json.load(gzip.open(f))['runs']
  for name,r in ys.items():
   check(sha(r['smt'].encode())==r['sha256'] and r['cvc5']==r['z3'] and r['z3'] in ('sat','unsat'),'run');counts['runs']+=1
   if r['z3']=='unsat':check('model'not in r,'unsat');continue
   m=r['model']; U=make(m); counts['models']+=1
   a,b,c,d=[score(U,[k for k in U if k[0] in mask])for mask in ('IAC','IBD','IAB','ICD')]
   h=[a[4],a[5],b[4],b[5],not all(c[4:]),not all(d[4:])]
   if name.startswith('drop'):
    check([j for j,v in enumerate(h)if not v]==[int(name[4:])],'different sole cause');counts['drop']+=1
   if 'trace'in r:
    check(all(h)and r['trace']==json.loads(json.dumps(trace(m))),'model');counts['trade']+=1
   row=' '.join('{n:='+str(m['n'+i])+',s:='+str(m['s'+i])+'}'for i in 'ABCDIO')
   if row in seen:continue
   seen.add(row);counts['unique']+=1;counts['pass'if all(h)else 'reject']+=1
   buf+='example : decide (hit '+row+') = '+str(all(h)).lower()+' := by decide\n'
 print(counts);check(counts['runs']==55 and counts['models']==37 and counts['drop']==18,'counts');return buf
if __name__=='__main__':
 b=generate();pathlib.Path('ExTemp.lean').write_text(b)
