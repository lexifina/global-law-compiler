from words32 import *
def read(k):return json.load(open(k+'.json'))
def contains(p,a,b):return p['start']<=a<b<=p['end']
def member(p,m):
 lo,hi,h=m;need(contains(p,lo,hi) and H(held(p['file'])[lo:hi])==h,'membership')
def within(r,f):
 p=anchor(r,held(r['file']));need(contains(r,f['start'],f['end']),'window');w=held(r['file'])[f['start']:f['end']];need(H(w)==(f['span']if 'span'in f else f['sha']),'pin');return w.decode()
def agree(r):
 a=r['numbers'];n=a[0]['value'];need(all(x['value']==n for x in a),'mixed');return n

def assess():
 w={q['id']:q for q in read('wave5')};m=read('locations15');s=read('words32');need(doc()==s,'reread');out=[]
 for i,rr in refs():
  args=w[i]['args'];parts=[];ordflag=False;n=[]
  for j,r in enumerate(rr):
   a=s[r['file']];need(a['sha']==r['sha'],'origin');b=dict(file=r['file'],sha=r['sha']);
   if i.startswith('w01'):
    ((f,),)=w[i]['spans'];within(r,f);x=a['pairs'][0]
    for v in x:member(b|f,v['loc']);n.append(v['value'])
    parts.append(dict(**b,pair=x));continue
   f=m[i]['spans'][j];need(f['file']==r['file'] and f['sha']==r['sha'],'address');t=within(r,f)
   hits=[l for l in a['quantities'] if contains(f,*l['loc'][:2])];v,u=m[i]['operands'][j]
   if not hits:
    # manual annotation AFTER exposure, preserve ordinal role
    z,=re.finditer(r'\b(troisième|cinquième) année\b',t);k=f['start']+len(t[:z.start()].encode());g=z[0].encode();loc=[k,k+len(g),H(g)];member(f|b,loc);ordflag=True;need(u=='year','unit');n.append(str({'troisième':3,'cinquième':5}[z[1]]));parts.append(dict(**b,ordinal=loc));continue
   h,=hits;member(f|b,h['loc']);
   for l in h['numbers']:member(f|b,l['loc'])
   n.append(str(agree(h)));need(u==h['unit'] and n[-1]==v,'manual diff');parts.append(dict(**b,quantity=h))
  need(n==(args if len(args)==2 else args[::3]),'disagreement');out.append(dict(id=i,n=n,parts=parts,hold_ordinal=ordflag,disposition=m[i]['block']if i in m else 'printed pair only'))
 return out

def tests():
 for w,n in [('اثني عشر',12),('ستة',6),('quarante-et-trois',43),('quarante-et-deux',42)]:
  for k in [n,n+1]:
   l,=scan(f'– {w} ({k})')['pairs'];need([q['value']for q in l]==[n,k],'pair')
 for s,v in [('quince días',15),('seis horas',6),('onze jours',11),('15 ans',15)]:
  for n in (v,v+1):
   h,=scan(f'… ({n}) '+s)['quantities']
   try:y=agree(h)
   except Reject:need(v!=n,'false rejection')
   else:need(n==v==y,'false acceptance')
 for i,rr in refs():
  d=rr[0]
  try:anchor(d|{'sha':'0'*64},held(d['file']))
  except Reject:pass
  else:raise Reject('stale')
 print('8 pair tests,8 mixed checks,7 bad digests')
if __name__=='__main__':
 if 'emit'in sys.argv:locks()
 tests();a=assess();print(collections.Counter(x['hold_ordinal']for x in a));need(len(a)==7 and sum(x['hold_ordinal']for x in a)==3,'margins')
 if 'emit'in sys.argv:json.dump(a,open('adjudicate32.json','x'),sort_keys=True)
 else:need(a==read('adjudicate32'),'outputs')
