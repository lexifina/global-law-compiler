"""Exercise denial paths through the v3 CLI. No changes to trusted data or programs."""
from pathlib import Path as P
import tempfile,json,subprocess,copy,hashlib
b=P(__file__).resolve().parent;d=b/'cards';f=d/'2.smt2';c=json.loads((d/'2.json').read_bytes());out={}
def call(k,args,code):
 p=subprocess.run([str(b/'run'),*map(str,args)],capture_output=True,text=True,timeout=125)
 assert p.returncode in (1,2) and code in p.stdout,(k,p.stdout[:60]);out[k]=dict(rc=p.returncode,stdout=p.stdout[:256]);print(k,p.returncode,code)
with tempfile.TemporaryDirectory(dir=b)as root:
 t=P(root);card=t/'alt.json';prog=t/'alt.smt2';prog.write_bytes(f.read_bytes())
 call('no_card',[f],'NO-CARD');call('not_found',[f,card],'NO-CARD')
 card.write_text('{"id":2,"id":2}');call('duplicate_key',[f,card],'NO-CARD')
 card.write_text('{}');call('empty',[f,card],'NO-CARD')
 for k,label in [('foreign','PROFILE'),('stale_twin_graph','L014'),('cycle','L004'),('free','L015'),('trivial','L002'),('impossible','L012'),('text','L018'),('backend','L014'),('missing_edge','L003'),('exception','UNKNOWN'),('duplicate','L009')]:
  x=copy.deepcopy(c);p=f.read_text()
  if k=='foreign':x['kind']='Other'
  if k=='stale_twin_graph':x['failureGraph']=x['graph']
  if k=='cycle':x['graph']['review']=['agreement']
  if k=='free':p='(declare-const unused Int)\n'+p
  if k=='trivial':p+='(assert true)\n'
  if k=='impossible':p+='(assert false)\n'
  if k=='text':x['witness']['sha']='0'*64
  if k=='backend':x['tools']='z3'
  if k=='missing_edge':del x['graph']['calendar/ranges']
  if k=='exception':x['failure']=None
  if k=='duplicate':p=(d/'0.smt2').read_text()
  x['statement']=hashlib.sha256(p.encode()).hexdigest();card.write_text(json.dumps(x));prog.write_text(p);call(k,[prog,card],label)
(b/'edge.json').write_text(json.dumps(out,indent=1))
