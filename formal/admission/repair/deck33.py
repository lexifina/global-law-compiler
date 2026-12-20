from groups16 import *
def load(k):return json.load(open(k+'.json'))
def decks():
 a=load('link19'); h={t['id']for t in load('plus19')}; r=set(a['held'])-h;g=groups();need(len(r)==348 and sorted(set(g[i]for i in r))==sorted(l.split()[0]for l in open('held33.locks')),'scope')
 for name in ('first7','nation9','span8'):
  for x in load(name)['rows']:
   if x['id']in r:yield name,x
def classify(k,x):
 deck=x['deck'];t=x.get('type','')
 if x.get('changed')or t in ['labelled change','twin or variant']:return 'changed, variant or twin; not promoted to original'
 if t=='dated control'or t=='branch control':return t+'; no independent printed scenarios'
 if k=='first7':return {'Z1':'age probe only, no threshold','Z5':'population/signature scenario; bounds and seats not all anchored'}[deck]
 if k=='nation9':return {'F1':'binary bounds, not independent applicability','F2':'binary bounds, not independent applicability','N6':'version not recovered; web capture lost','X1':'Boolean identification, no threshold','hours:ee':'two frozen quantities and two post-exposure genitives; no blind replication'}[deck]
 if deck in ['B1','B2','B3','E3']:return 'Boolean scenario, not independent conditions'
 if deck in ['E1','E2']:return 'local loss test; domain floor assumed, not independently extracted'
 if deck=='notice':return 'notice and date applicability not independently read'
 raise Reject(deck)

def est(t):
 # Corpus-specific lexical profile after exposure; generalize to all two-part forms in this profile
 T='kaks kolm neli viis kuus seitse kaheksa üheksa'.split();G='kahe kolme nelja viie kuue seitsme kaheksa üheksa'.split();S='üks '+' '.join(T)
 a={}
 for seq,tail in [(T,'kümmend'),(G,'kümne')]:
  for j,o in enumerate(seq,2):a[o+tail]=j*10
 f=r'\b(?:([0-9]+)|('+'|'.join(a)+r')(?: ('+'|'.join(set(S.split()+['ühe']+G))+r'))?) (tunni|tundi|tunniks)\b';ones={q:n for r in [S.split(),['ühe']+G]for n,q in enumerate(r,1)}
 for m in re.finditer(f,t):
  n=int(m[1])if m[1]else a[m[2]]+ones.get(m[3],0);yield len(t[:m.start()].encode()),len(t[:m.end()].encode()),n

def checkee(x,stmt):
 s=load('link19')['index']['nation/hours:ee'];A=json.load(gzip.open('read19.gz'));out=[]
 for j,r in enumerate(s):
  b=held(r['file']);need(not blocked(b.decode())and not re.search('maksu|tollimaks',b.decode(),re.I),'scope');anchor(r,b);w=b[r['start']:r['end']];need(H(w)==r['key'],'slice');hits=list(est(w.decode()));need(len(hits)==[1,1,2][j],"occurrences")
  frozen=[(z['start_byte'],z['end_byte'],z['value']['n'])for z in A[r['key']] if z['role']=='quantity'and z['value']['unit']=='hour'];need(frozen==(hits[:1]if j else []),'freeze')
  for l,h,n in hits:out.append(dict(file=r['file'],sha=r['sha'],start=r['start']+l,end=r['start']+h,span=H(w[l:h]),n=n,unit='hour',frozen=(l,h,n)in frozen))
 need(len(out)==4 and len({z['n']for z in out})==1,'context difference');k=out[0]['n'];need(stmt==f'(assert (and (<= 0 x {k}) (> x {k})))','statement');return out

def make():
 a={}
 for k,x in decks():
  i=x['id'];f=x['file'];need(i not in a and re.fullmatch('formal-wave/wlform-(?:z3|intl|nation)/(?:ev/)?[A-Za-z0-9_.-]+.smt2',f),'path '+f);b=(ROOT/'work'/f).read_bytes();need(H(b)==x['sha'],'SMT');l=x['line'];stmt=b.decode().splitlines()[l-1];need(stmt,'empty');a[i]=dict(reason=classify(k,x),file=f,sha=x['sha'],line=l,line_sha=H(stmt.encode()),packet=k)
  if x['deck']=='hours:ee' and not x.get('changed'):a[i]['bindings']=checkee(x,stmt)
 need(len(a)==348 and sum('bindings'in q for q in a.values())==1,'size');return a
if __name__=='__main__':
 if 'emit'in sys.argv:check('held33.locks')
 a=make();print(collections.Counter(z['reason']for z in a.values()))
 for s,n in [('kolmkümmend kolm tundi',33),('kolmekümne kahe tunni',32),('99 tunniks',99),('kuuekümne tunni',60)]:
  (l,h,d),=est('§ '+s+'.');need(n==d and l==3 and h-l==len(s.encode()),'lex')
 print('4 constructed lexical examples')
 if 'emit'in sys.argv:json.dump(a,open('deck33.json','x'),sort_keys=True)
 else:need(a==load('deck33'),'drift')
