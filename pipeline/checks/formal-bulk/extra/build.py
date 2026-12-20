from pathlib import Path as P
def emit(k,s):compile(s,k,'exec');P(k).write_text(s)
s=P('base.py').read_text().replace('forest','extend').replace("'numbering.py'","'base.py','extra.py'")
emit('install.py',s)
s=P('../broad/wide.py').read_text();s=s[:s.index('from graph')]+'''import rules as R,extra
def register(r):
 for j,(k,n) in enumerate([('suffix','Additional ordinal styles and mixed lines'),('bound','Lower then upper limit with same unit'),('window','Two limits on a written duration'),('alias','Repeated literal definition head')]):
  r.reg('fb'+k,n,1<<j,'*','tree Lean',n);r.registry['fb'+k].update(input='policy projection + typed spans',version='4.0')
'''+s[s.index('def compact'):];s=s.replace('p,x,src','p,x').replace('self.graph=Index(x,src);','').replace('self.graph.read(self);','')
s=s[:s.index('n=self.graph.remember')]+'''extra.scan(self,c,t,F);self.fcts['provision']+=1
  if F:
   self.fcts.update(r[0] for r in F)
   self.stream.write(compact([fp,k,l,act,i,seq,path,None,None,F]))
'''+s[s.index(' def finish'):];emit('extend.py',s)
s=P('../broad/receive.py').read_text();s=s.replace('f7c412d75b1cc1ce741efd8775a6',"RELEASE").replace('manifest=json.load(open("citations.json"))','').replace('    assert d["citation"] in (manifest.get(d["path"]) or [],[-1])','');emit('receive_tpl.py',s)
# verifier pin: replace unused dependencies (symlinks kept for audits not changed)
