import json, pathlib
root=pathlib.Path(__file__).resolve().parent
def read(f):return json.loads((root/f).read_text())
classes={}
def add(ops,kind,worst,start,verify,encoding):
 for op in ops.split():classes[op]=dict(problem_class=kind,weight=worst,decidable='record-dependent' if op in ('record','reader') else 'yes within stated bounds',route=[start,verify,'abstain and request evidence'],encoding=encoding)
add('dup skip repeat','sequence','sort O(n log n); scanning adjacent tokens O(n)','single scan','sort or rescan','one sibling or token stream')
add('omit','string alignment','O(n) for one deletion, quadratic general edit distance','first divergence','delete and replay','one token insertion in comparator')
add('balance','grammar','linear time, unbounded counter','prefix depth','erase matched pairs','one bracket alphabet')
add('ne length short','literal','linear in input length','literal check','independent recount','two normalized values or field width')
add('date weekday','calendar','bounded constant time','Gregorian library','leap rule and day count','civil date, proleptic Gregorian')
add('sum gt capacity','linear integers','linear sums; unit capacity by counting, not matching','integer arithmetic','reverse check','scaled exact integers')
add('product','rational powers','polynomial in expanded bits; unbounded integer polynomial feasibility undecidable','exact fractions','integer recurrence','bounded exponent, no floating point')
add('absent sets subset','lookup','O(n log n) sorting','set index','ordered scan','finite closed inventory')
add('gap overlap empty','intervals','O(n log n) sort; conjunctive emptiness linear','endpoint sweep','independent cut or pair test','closed integer intervals, adjust strict bounds before lock')
add('outside','dated versions','constant after ordered lookup O(log n)','version membership','two differences','closed days, not open-ended unknowns')
add('sat','Boolean feasibility','NP-complete existence, coNP-complete impossibility','CaDiCaL','Z3','signed clauses; unnamed auxiliaries disallowed')
add('diff','difference constraints','O(VE) relaxation','Bellman-Ford','Z3 difference logic','negative cycles; integer ticks')
add('clash limit floor neither both','same case','constant after join; explicit cross product worst quadratic','join exact scope','finite case replay','one fully grounded common case only')
add('cycle reach','graph','O(V+E) traversal','topological or breadth first walk','separate graph library','directed pairs, separate answer dependencies from references')
add('fixed','simultaneous rules','signed functional graph linear by parity; bounded truth search exponential','finite enumeration','two Z3 model queries','Boolean copy or negate and constants, not stable models')
add('defeat','priorities','maximum linear, general propositional normal stable existence NP-complete','highest active rank','explicit defeat','active strict ranks with ties, not arbitrary defaults')
add('record reader','external evidence','not determined by text alone; unrestricted first order validity undecidable','reader','independent source','no machine verdict')
T={}
for line in (root/'types.tsv').read_text().splitlines():
 s,need,example=line.split('|');w,id,op,name=s.split(' ',3);T[id]=dict(id=id,wave=int(w),op=op,question=name,requires=need,example=example,**classes[op])
DB='''duplicateDesignation labels
expired sunset extension
staleName name
dateImpossible calendar
dateMismatch record_date
emptyBody body
truncatedBody truncation
failedAmendment amendment
refToInactive ended replacement reliance
refToMissing missing pinpoint
refToNotYet ended
wrongReference destination locator
extraWord doubled
figureSlip figures calendar weekday year
punctuation brackets
danglingRef missing pinpoint
designationGap skipped
heldUnconstitutional judgment'''
def parse(s):return {k:v for k,*v in (l.split() for l in s.splitlines())}
engine=parse('''numbering labels skipped
figures figures calendar weekday year
outdated name sunset extension
punctuation doubled brackets
wording figures brackets name doubled
citations locator pinpoint missing
refs missing pinpoint ended locator destination
refdata name ended
notes labels amendment locator
names name
eu ended replacement
jud-ids labels
jud-body body truncation
jud-dates calendar record_date
jud-refs missing ended pinpoint''')
options=parse('''w02-a ended replacement reliance
w12-a treaty reservations
w11-a minimum implementation
w09-a recursion solutions replacement
w05-a parallel polarity meaning
w10-a fine fees
w06-a ceiling clocks
w04-a bands overlap
w12-b neither both
w09-b duties precedence
w10-b powers
w03-a locator destination pinpoint
w04-b impossible feasibility clocks
w01-b calendar weekday year clocks
w08-a omission spelling
w07-a labels skipped
w01-a figures direction totals intention''')
theories={'intl':['treaty reservations clocks','minimum implementation','neither both','treaty_date eu_date ended replacement'],'nation':['eligibility ceiling judgment','powers wages','fine fees','ended recursion solutions']}
def generate():
 import duckdb
 c=duckdb.connect(str(root/'../../db/errors.duckdb'),read_only=True,config={'threads':1});rows=c.execute('select family,kind,detector,count(*) from faults group by all order by 1,2,3').fetchall();c.close()
 kinds=parse(DB);assert all(k in kinds and d in engine for _,k,d,_ in rows)
 opts=read('wlform-options.json')['questions'];assert set(options)=={r['id'] for r in opts}
 cross=[dict(source=r['id'],question=r['question'],methods={x['id']:x['name'] for x in r['options']},types=options[r['id']]) for r in opts]
 for name,ids in theories.items():
  for r,s in zip(read('wlform-'+name+'.json')['kinds'],ids,strict=True):cross.append(dict(source=name,question=r['name'],types=s.split()))
 for a in list(engine.values())+list(kinds.values())+[r['types'] for r in cross]:assert set(a)<=T.keys()
 d=dict(types=list(T.values()),engine=engine,db_and_spec=kinds,snapshot=rows,crosswalk=cross,waves={str(i):[k for k,v in T.items() if v['wave']==i] for i in range(13)},structure=read('shape.json'),scope='Engine fault emitters, not OCR and quality vetoes. Cases probes W1..12: figures, ended, locator, impossible, parallel, constitutional, labels, doubled, recursion, federal, eu_date, treaty_date. See evidence requirements per type. Input options are strategies, not truth predicates. Width bounds: degeneracy to min-degree elimination on distinct within-act linked ids; depth on index paths; shared targets are a syntactic proxy, not latent legal variables. See measure.py.')
 (root/'map.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));print(len(T),len(rows),sum(len(r.get('methods',[])) for r in cross))
if __name__=='__main__':generate()
