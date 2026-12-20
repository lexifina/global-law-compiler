import json,hashlib,pathlib,sys
p=pathlib.Path(sys.argv[1]).read_text().splitlines()
if p.pop(0)!="'useTest' depends on axioms: [propext, Classical.choice, Quot.sound]": raise ValueError('preamble')
s='['+'\n'.join(p).replace(']\n[','],[')+']'
a=json.loads(s); b=[json.loads(k) for k in pathlib.Path('row.expect').read_text().splitlines()]
if len(a)!=37 or any(len(x)!=16+5*x[0] or type(x[0]) is not int for x in a) or json.dumps(a)!=json.dumps(b):raise ValueError('data')
print('rosters',len(a),'numbers',sum(map(len,a)),hashlib.sha256(json.dumps(a).encode()).hexdigest())
