"""Software evaluators. Request: opaque key -> rule arrays. Response: key -> two bits."""
import ast,json,sys
from pathlib import Path
assert __debug__
mode=sys.argv[1]
if mode=='interval':
    sys.path.insert(0,'../../tools')
    import mixed_plain1 as m
    def answer(r):
        y=m.runs('power',[0,1],r)
        return [m.at(t,y) for t in (0,1)]
else:
    assert mode in ('nested','inventory')
    fn,=[n for n in ast.parse(Path('../verify.py').read_bytes()).body
         if isinstance(n,ast.FunctionDef) and n.name=='vector']
    env={}
    exec(compile(ast.Module([fn],[]),'vector','exec'),env)
    def answer(r):return env['vector'](r,'exact' if mode=='nested' else 'no_window')
request=json.load(sys.stdin)
assert all(set(r)=={'acts','grants'} for r in request.values())
json.dump({k:answer(r) for k,r in request.items()},sys.stdout)
