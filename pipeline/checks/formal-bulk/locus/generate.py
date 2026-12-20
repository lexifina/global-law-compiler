from pathlib import Path as P
def write(f,s):
 compile(s,f,'exec');p=P(f+'.tmp');p.write_text(s);p.replace(f)
s=P('../broad/install.py').read_text().replace("'sibling.py','scripts.py','graph.py','lex.py'","'graph.py','route6.py','citations.json'")
write('install.py',s)
s=P('../broad/wide.py').read_text().replace('import rules as R,lex','import rules as R,route6')
a=s.index(' for j,');b=s.index('  r.reg',a);s=s[:a]+''' for j,(k,n,m) in enumerate([('locus','Citation path: held head and interior child','tree'),('tick','Time quantity in nonnegative domain','tree'),('scalar','Bounded physical quantity domain','tree'),('repeat','Adjacent lexical duplicates','script'),('lexicon','Explicit local glossary pointer: exact head in held act','tree')]):
'''+s[b:];s=s.replace('3.0','6.0').replace('Index(x,src)','route6.Sites(x,src)').replace("('walk','missing')","('locus','lexicon')")
a=s.index('  fp=key.hex()');b=s.index(' def finish',a);s=s[:a]+'''  fp=key.hex();c=fp,k,l,act,i,url;F=[];g=self.graph
  g.add(self,c,t,path,F);self.fcts['provision']+=1
  if F:self.fcts.update(r[0] for r in F)
  self.stream.write(compact([fp,k,l,act,i,seq,path,None,None,F]))
'''+s[b:]
s=s.replace('  stub=[g,fp',"  if f=='locus' and a==0:raise ValueError('initial')\n  stub=[g,fp")
write('wide.py',s)
