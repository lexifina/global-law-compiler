from pathlib import Path
r=Path('../subst');s=(r/'channel.py').read_text().replace('V6','V7').replace('Duplication and strict nonnegative domain checks','Measured spans, year widths, pointer parsing & word witnesses').replace('02506d1a02d6c0c7ddfc6593c71b','115ff98d1f322671ad60d269e973').replace('route6','route7').replace('locus','transit').replace('subst/','transfer/')
s=s.replace("dict(P='fbrepeat',T='fbtick',S='fbscalar')","dict(pointer='fbpin',W='fbwritten',M='fbchange',I='fbcorridor',Y='fbyear')")
s=s.replace("answer=seen[key][int(kind=='P')];C[kind]+=1","jump,dup=seen[key];answer=not dup if kind in ('pointer','W','Y') else jump;C[kind]+=1").replace("op[0]==(4 if k=='fbrepeat' else 7)","op[0]==(8 if k in ('fbpin','fbwritten') else 3 if k=='fbyear' else 7)")
a=s.index("  with gzip.open(u/'facts.gz')");b=s.index('     assert type(key',a)
s=s[:a]+'''  langmap={};visited=set()
  with gzip.open(u/'facts.gz') as f:
   for r in f:
    row=json.loads(r)
    if row[1]=='J':
     fp,_,a,c,x,y,_,_=row;lang=langmap[fp];zs=[['pointer',a,c,x,y]]
    else:
     assert len(row)==10
     fp,lang=row[0],row[2];zs=row[-1];assert langmap.setdefault(fp,lang)==lang
    for z in zs:
     kind=z[0]
     if kind not in types:continue
     k=types[kind];g=k+'|'+lang;q[g]+=1;n[kind]+=1;a,c=z[1:3]
     if last.get(g)!=fp and (kind!='pointer' or (g,fp) not in visited):s[g]+=1;last[g]=fp
     if kind=='pointer':visited.add((g,fp))
     if kind in ('W','pointer'):
      x,y=z[-2:];key=(x,y);op=(8,x,y)
     elif kind=='Y':
      x=z[-1];key=(x,4);op=(3,x,4)
     elif kind=='I':
      x,y=z[3:5];key=(y,x+1);op=(7,x,y)
     else:
      assert kind=='M'
      up,x,y=z[3:];l,h=(x,y) if up else (y,x);op=(7,l+1,h);key=(h,l+2)
'''+s[b:];Path('channel.py').write_text(s)
s=(r/'aggregate.py').read_text().replace('locus','transit').replace('Juris.dupTest [leftDigest,rightDigest]; Juris.jumps [value,lower+1] iff value<lower on integers.','Negated Juris.dupTest [x,y] tests inequality (word, pointer, year width). Juris.jumps [value,lower+1] iff value<lower on integers. Direction uses incremented lower bound.');Path('aggregate.py').write_text(s)
s=(r/'bind.py').read_text().replace('locus','transit').replace('route6','route7');a=s.index(' for m,k in');b=s.index('  t=by',a)
s=s[:a]+" for m,k in [('pointer','fbpin'),('W','fbwritten'),('M','fbchange'),('I','fbcorridor'),('Y','fbyear')]:\n"+s[b:];s=s.replace("'Juris.dupTest two token digests' if m=='P'","'negated Juris.dupTest two Int values' if m in ('pointer','W','Y')")
Path('bind.py').write_text(s)
