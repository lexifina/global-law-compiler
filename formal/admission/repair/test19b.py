from plus19 import *
a,b,ids=get();f=json.load(gzip.open('read19.gz'));ref=set(load('link19')['held']);count=0;bad=0
for y in load('plus19'):
 k=y['deck'];r=next(w for w in load('first7'if k.startswith('first')else 'nation9')['rows']if w['id']==y['id']);t='\n'.join((Path('../..')/r['file']).read_text().splitlines()[r['line']-1:]).split('(check-sat)')[0]
 assert bind2(k,r,t,ref,a,b,f)['fields']==y['fields']
 for z in y['fields']:
  p=b[k][z['segment']];u=f[p['key']][z['field']];w=(Path('/data/lint')/p['file']).read_bytes()[z['start']:z['end']]
  assert w==a[p['key']].encode()[u['start_byte']:u['end_byte']] and z['n']==u['value']['n'];count+=1
 p=b[k][y['fields'][0]['segment']];tmp=dict(f);tmp[p['key']]=[]
 try:bind2(k,r,t,ref,a,b,tmp)
 except (IndexError,AssertionError):bad+=1;continue
 raise ValueError('missing accepted')
print('extra joins',count,'refusals',bad);assert bad==27
