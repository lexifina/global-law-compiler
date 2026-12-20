from pathlib import Path
s=Path('../locus/masked.py').read_text().replace('route6','route7').replace("name=='locus'","name=='transit'").replace("('fblocus','fblexicon','fbtick','fbscalar','fbrepeat')","('fbpin','fbwritten','fbchange','fbyear','fbexpiry','fbhead','fbsteps','fbcorridor')").replace("('fblocus','fblexicon')","('fbpin',)")
a=s.index(' if k==\'fblocus\':');b=s.index(' raise AssertionError(k)',a)
s=s[:a]+''' from kit import engine as E
 if k=='fbpin':return [cleanq(frag),z[2],m[0]]
 if k=='fbhead':
  # Never display the term itself, including on a matching digest.
  def shape(p,a,b):
   s=ds[p][0];tail=s[b:b+33];end=route7.cue.search(tail)
   return [cleanq(s[max(0,a-12):a]),len(s[a:b]),cleanq(tail[:end.end()]) if end else '?']
  return [shape(p,a,b),shape(*m) if m else '-']
 if k in ('fbsteps','fbcorridor','fbchange'):return [cleanq(frag),z[1:],cleanq(t[max(a-9,0):a]),cleanq(t[b:b+8])]
 if k=='fbwritten':
  # Only a kit single-numeral match, no novel term
  rx,d=route7.witnesses(E.loadcode(l));q=rx.fullmatch(frag);return [cleanq(t[max(a-18,0):a]),q[1],cleanq(frag[len(q[1]):]),z[1:],m[0]]
 if k=='fbyear':return [frag,t[m[1]:m[2]],cleanq(t[b:b+10])]
 if k=='fbexpiry':return [frag,z[1:]]
'''+s[b:]
s=s.replace('word=re.compile','keep.update("means shall mean has meaning defined refers désigne signifie entend significa entiende designa bedeutet bezeichnet oznacza intende betekent increase increased increases increasing raised reduced lowered decreased decreases decreasing decrease decreasing durations prior until after before working consecutive natural clear".split())\nword=re.compile')
compile(s,'masked.py','exec');Path('masked.py').write_text(s)
