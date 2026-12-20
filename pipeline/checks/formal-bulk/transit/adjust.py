from pathlib import Path
def put(p,s):
 p=Path(p);compile(s,str(p),'exec') if p.suffix=='.py' else None
 t=p.with_suffix('.writing');t.write_text(s);t.replace(p)
def setfile(p,*pairs):
 s=Path(p).read_text()
 for x,y in pairs:assert x in s,x;s=s.replace(x,y,1)
 put(p,s)
setfile('combine.py',('def broad():', '''methods.update(pin='singleton locator equality',year='width equality',head='folded digest membership',change='integer direction',written='lexical integer equality',expiry='date check',corridor='integer interval',steps='integer adjacency')
def broad():'''),("'fblocus','fblexicon'","'fblocus','fblexicon','fbpin'"),("name=='locus':","name in ('transit','locus'):"),(' return types,out', ''' if Path.cwd().name=='transit':
  out['definition']='V7. H initial unquoted term; M announcement; I measured span; B successive spans; W duration pair; T date boundary; Y adjacent year widths; pointer = J singleton literal comparison (not target resolution).'
  out['rows']+=primitive['pointer']
  for n,g in zip(('pointer','H','M','I','B','T','W','Y'),('pin','head','change','corridor','steps','expiry','written','year')):assert primitive[n]==sub(questions,'fb'+g)
  assert out['rows']==sum(questions.values())
 return types,out'''))
setfile('judgments.py',('folder={',"folder={**dict.fromkeys(('fbpin','fbyear','fbhead','fbchange','fbwritten','fbexpiry','fbcorridor','fbsteps'),'transit'),"),("if k in ('fblocus','fblexicon','fbtick','fbscalar'):","if k in ('fbpin','fbyear','fbhead','fbchange','fbwritten','fbexpiry','fbcorridor','fbsteps','fblocus','fblexicon','fbtick','fbscalar'):"))
setfile('connect.py',("if 'locus' in j else ()): ","if 'locus' in j else ())+(('transit',) if 'transit' in j else ()):\n"))
setfile('faults.py',("('v6',Path('locus'))]:","('v6',Path('locus')),('v7',Path('transit'))]:"))
setfile('publish.sh',('exec 4>locus/ingest.lock;flock 4','exec 4>locus/ingest.lock;flock 4\nexec 3>transit/ingest.lock;flock 3'))
setfile('anchor/scope.py',("'../locus']","'../locus','../transit']"),("'v5','v6']","'v5','v6','v7']"),("if t['v6']==t['units']","if t['v7']==t['v6']==t['units']"),("len(layers)==5 and nplans['v6']==78","len(layers)==6 and nplans['v7']==nplans['v6']==78"),("pinpoint=['fblocus']","pinpoint=['fblocus','fbpin'],figures=['fbwritten','fbchange'],calendar=['fbyear','fbexpiry'],bands=['fbsteps','fbcorridor']"))
