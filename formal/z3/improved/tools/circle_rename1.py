"""Reorder assumptions and blocks, name-change and split top-level assertions; feed only generated controls.smt2."""
import re,sys
s=sys.stdin.read().splitlines();assert s[-1]=='(exit)';print(s[0]);g=[]
for line in s[1:-1]:
 if line.startswith('; '):
  g.append([line]);continue
 line=re.sub(r'\b(?:x|flip\d+|(?:no|yes)\d+_\d+_(?:from|to))\b',lambda m:'var__'+m[0],line)
 if line.startswith('(assert (and '):
  assert line.endswith('))'); raw=line[len('(assert (and '):-2];buf='';level=0;xs=[]
  for c in raw+' ':
   if c==' ' and level==0:
    assert buf;xs.append(buf);buf='';continue
   level+=(c=='(')-(c==')');buf+=c
  assert level==0 and ' '.join(xs)==raw
  g[-1].extend('(assert '+x+')' for x in reversed(xs))
 else:g[-1].append(line)
for block in reversed(g):print(*block,sep='\n')
print('(exit)')
