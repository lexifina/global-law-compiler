'''Re-derive the exact app source, compare to independently compiled declarations.'''
from t8 import *
def check(d,run=True):
 names=set();seen={};signs=C.Counter();lines=C.defaultdict(list);docs=C.defaultdict(set)
 for x in data('applied'):
  th=x['theorem'];k=th.split('.')[1].split('_')[0];n=keys.index(k);sig=k,json.dumps(x['args']);assert sig not in seen and set(d['groups'][sig])==set(x['pairs']);seen[sig]=x
  assert th==f'Juris.{k}_spec' and x['name']not in names and re.fullmatch(r'StreamProof\.'+k.title()+r'\.case_[0-9]{4}',x['name']);names.add(x['name'])
  b=x['answer']=='true';assert x['answer']==str(b).lower() and x['pairs'];signs[k,b]+=1
  for p in x['pairs']:
   assert d['actual'][p][n]==b;docs[k].update(l for l,_ in d['docs'][p])
  args=[('(['+','.join(map(str,t))+'] : List Int)'if type(t)==list else f'({t} : Int)'if type(t)==int else t)for t in x['args']];a,z=(args+[None])[:2];assert ' '.join(args)==x['call']
  rhs=[f'¬ ∃ z ∈ {z}, z = {a}', f'∃ z, z ∈ {z} ∧ z ∉ {a}',f'¬ ∀ z, z ∈ {a} ↔ z ∈ {z}',f'∃ l z r, {a} = l ++ r ∧ {z} = l ++ z :: r',f'¬ {a}.Nodup',f'∃ l z r, {a} = l ++ z :: z :: r',f'∃ l i j r, {a} = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j',f'∃ l i j r, {z} = l ++ i :: j :: r ∧ StreamQ.drop i j = true'][n];assert rhs==x['spec']
  l=f"theorem {x['name']} : StreamQ.polarity {x['answer']} ({rhs}) :=\n  StreamQ.certify ({th} {x['call']}) (by decide)\n#print axioms {x['name']}\n";lines[k].append(l)
 assert set(seen)==set(d['groups'])and len(seen)==3657
 print(signs,{k:len(v)for k,v in docs.items()})
 for k in keys:
  prefix='Batch'+k.title();inputs=[(r/f'{prefix}{m}.lean').read_text()for m in range(6)]
  assert all(s.startswith('import Queue\n\n')for s in inputs);assert ''.join(s[len('import Queue\n\n'):].strip()+'\n' for s in inputs)==''.join(lines[k]),k
  if run:
   v=g/('App'+k.title());assert v.with_suffix('.lean').read_text()=='import Queue\n'+''.join(s[len('import Queue\n'):]for s in inputs)
   log=v.with_suffix('.log').read_text().splitlines();assert len(log)==len(lines[k])
   for l,b in zip(lines[k],log):
    name=l.split()[1];assert b.startswith("'"+name+"' depends on axioms: [") and b.endswith(']') and set(b.split('[')[-1][:-1].split(', '))<={'Classical.choice','propext','Quot.sound'},(name,b)
 print('all exact',run)
if __name__=='__main__':check(load(),not sys.argv[1:])
