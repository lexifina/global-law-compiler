from pathlib import Path as P
import hashlib
b=P('proofs/register');f=b/'totals.py';old='d2f6c9c8cf2f5ad00eb24329748c4d685358706c334dd1b53fb6358716ad52ad'
def verify():assert hashlib.sha256(f.read_bytes()).hexdigest()==old
verify();src=f.read_text();i=src.rindex('print(json.dumps(s,');src=src[:i]+''.join((b/k).read_text()for k in ('addF','add55'))+src[i:];compile(src,str(f),'exec');g=b/'totals.py.t55';g.write_text(src);verify();g.replace(f)
