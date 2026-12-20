# Extend the private detect adapter to project the held tree columns once per batch.
from pathlib import Path
s=Path('attach.py').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1;s=s.replace(a,b)
sub('compile(s,', '''if plugin=='forest':
 sub("'forest.py','attach.py',","'forest.py','numbering.py','attach.py','install.py',")
 sub("cols=['act_id','prov_id','text']","cols=['act_id','prov_id','text','seq','path','label_raw']")
 sub("b.column('text')\\n", "b.column('text'),[b.column(z).to_pylist() if z in b.schema.names else [None]*len(b) for z in cols[3:]]\\n")
 sub("type=pa.string())", "type=pa.string()),[[node.get(z)] for z in ('seq','path','label_raw')]")
 sub('for ids,aa,t in','for ids,aa,t,extra in')
 sub('hook.add(key,k,l,a,i,txt,url)','hook.add(key,k,l,a,i,txt,url,extra[0][no],extra[1][no],extra[2][no])')
 sub('fast={k:sum(i for m,i in rescan.items() if m&v[\\'bit\\']) for k,v in r.registry.items()}','fast=hook.gates')
compile(s,''')
exec(compile(s,'attach.py','exec'))
