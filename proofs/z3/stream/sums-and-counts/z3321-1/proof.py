# proof-id: pf-f5fc7d89f605
"""Run python3 proof.py SEED beside places.jsonl. TR centre board membership only.
Three named membership routes (bits 1,2,4), all seven nonempty Venn regions.
An overlap consumes both quotas but adds only one member; no candidate supply
or compatibility restrictions. Even nonparticipating chair allowed as stress test.
"""
import sys,hashlib,json,z3 as z
from cvc5 import pythonic as c
seed=int(sys.argv[1]);z.set_param('smt.random_seed',seed);z.set_param('sat.random_seed',seed)
print('seed',seed,z.get_version())
for case,line in enumerate(open('places.jsonl'),1):
 if case>2:break
 r=json.loads(line);assert r['status']=='RESOLVED';a,b=r['files'];x,y=a['quoted'],b['quoted']
 assert r['record']['artefact']['file_sha256']==hashlib.sha256(open(__file__,'rb').read()).hexdigest()
 for f,p in zip(r['files'],r['record']['places']):
  assert hashlib.sha256(f['quoted'].encode()).hexdigest()==p['quote_sha256']
  assert f['key']==p['provision_key']
 assert [a['key'],b['key']]==[['p:023sna049','p:023sn9h51'],['p:023qfr733','p:023qfqtce']][case-1]
 assert ('çalışan iki öğretim elemanı' if case==1 else 'bir veya en çok iki kişi') in x
 assert 'müdür yardımcısı olarak görevlendirilir' in x
 assert ('Müdür, müdür yardımcıları ile' if case==1 else 'Müdürün başkanlığında, mevcut müdür yardımcısı/yardımcıları ile') in y
 assert 'görevlendirilen beş üye olmak üzere toplam dokuz üyeden oluşur' in y
 for test in ['full','no-total','no-deputy-limit','eight','chair-out']:
  for engine in (z,c):
   s=engine.Solver();v={m:engine.Int('region'+str(m)) for m in range(1,8)}
   for u in v.values():s.add(u>=0)
   director,dep,appointed=[sum(v[m] for m in v if m&bit) for bit in (1,2,4)]
   n=sum(v.values())
   s.add(director==(0 if test=='chair-out' else 1),appointed==5)
   s.add(dep>=(2 if case==1 else 1))
   if test!='no-deputy-limit':s.add(dep<=2)
   if test!='no-total':s.add(n==(8 if test=='eight' else 9))
   ans=str(s.check()); assert ans==('unsat' if test in ('full','chair-out') else 'sat')
   witness='' if ans=='unsat' else [str(s.model().eval(w)) for w in (director,dep,appointed,n)]
   print(case,test,engine.__name__,ans,witness)
