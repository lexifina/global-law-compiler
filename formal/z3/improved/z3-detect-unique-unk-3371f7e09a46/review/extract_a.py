import ast
from pathlib import Path
s=Path('fixtures_test.py').read_text()
funcs=[n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name in ('parse','compare')]
assert [n.name for n in funcs]==['parse','compare']
tree=ast.parse(Path('../../../register/credit.py').read_text())
expr,=[n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='op' for t in n.targets)]
lam,=[v for k,v in zip(expr.keys,expr.values,strict=True) if isinstance(k,ast.Constant) and k.value=='unique']
assert ast.dump(lam)==ast.dump(ast.parse('lambda a,b:a==b',mode='eval').body)
print('import json,sys\nflag='+ast.unparse(lam))
for f in funcs:print(ast.get_source_segment(s,f))
print('''for l in sys.stdin:
 i,s=json.loads(l)
 try: out='-' if compare(s.splitlines()[1].encode()) else 'S'
 except (IndexError,AssertionError,ValueError): out='?'
 print(i,out)''')
