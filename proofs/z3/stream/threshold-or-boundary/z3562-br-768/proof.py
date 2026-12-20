# proof-id: pf-cd8fe135f29d
"""DL 768/1969 art 8 §2(b). Exact rational rates, not currency rounding."""
import sys, json, hashlib, pathlib, re, z3
assert z3.get_version_string()=='5.5.0'
h=lambda b:hashlib.sha256(b).hexdigest()
path=pathlib.Path
assert h(path('prereg/1.md').read_bytes())=='b66107ca784cfdaeec83da982dfeef40700831f4a0cf424ff8b2ec11d6c87107'
x=json.loads(path('binding.json').read_bytes()); assert x['resolution']['status']=='RESOLVED'
p=x['record']['places'][0]; assert p['provision_key']=='p:009xjqh81'
assert x['record']['artefact']['file_sha256']==h(path(__file__).read_bytes())
b=path('art8.md').read_bytes(); assert h(b)==x['file_sha256'] and h(b[:960])==p['text_sha256']
q=b[p['span']['start']:p['span']['end']];assert h(q)==p['quote_sha256'] and q.decode()==p['quote']
# §2: monthly aggregate base; (a) insurance distinct, outside this one fee.
assert 'O pagamento mensal das cotas de amortização e juros será acrescido de:' in b.decode()
m=re.fullmatch(r'b\) taxa de administração do contrato, no valor de (\d+)% \((\w+) por cento\) sôbre as cotas de amortização e juros\.',q.decode())
num=int(m[1]);word={'dois':2}[m[2]]
base,fee=z3.Reals('base fee')
# Positive amortization + interest payment for one instalment sale. No upper bound.
# Both strings occupy one exact value slot. No independent interest or insurance rate here.
clauses=[base>0,100*fee==num*base,100*fee==word*base]
seed=int(sys.argv[1]);print('seed',seed)
for drop in [None,1,2,0]:
 s=z3.Solver();s.set(random_seed=seed)
 for j,c in enumerate(clauses):
  if j!=drop:s.assert_and_track(c,('positive','20%','dois por cento')[j])
 r=s.check();assert r==(z3.unsat if drop==None else z3.sat)
 if drop is None:print('original',r,s.unsat_core());continue
 if drop:s.add(base==100);assert s.check()==z3.sat
 model=s.model();print('delete',drop,r,'base',model[base],'fee',model[fee]);assert z3.is_true(model.eval(fee==[0,2,20][drop]))
print('PASS')
