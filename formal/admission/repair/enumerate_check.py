"""Independent algorithm check. No Lean predictions or DP in this module."""
import gzip,json,itertools,collections,hashlib
if not __debug__:raise ValueError('enable assertions')
def read(f,k):
 a=list(map(json.loads,gzip.open(f+'.gz')));u={r[k]:r for r in a};assert len(a)==len(u);return u

def brute(a,b):
 for n in reversed(range(1+min(len(a),len(b)))):
  def groups(x):
   g=collections.defaultdict(list)
   for s in itertools.combinations(range(len(x)),n):g[tuple(x[i] for i in s)].append(s)
   return g
  l,r=groups(a),groups(b)
  out=[list(map(list,zip(i,j)))for z in set(l)&set(r)for i in l[z]for j in r[z]]
  if out:return sorted(out)

def check():
 v=read('witnesses','call');pairs=read('pairs','id');q=read('review','receipt');pr=read('applied','key');d=read('decisions','receipt');gg=read('digits','id')
 s={}
 for r in map(json.loads,gzip.open('streams.gz')):
  k=r['source']['source_key'];assert k not in s;s[k]=r
 assert q.keys()==d.keys()and len(q)==1632 and v.keys()==pairs.keys()and len(v)==474
 assert set(pr)=={n for x in v.values()for n in x['applied'].values()}and len(pr)==3657
 for k,c in v.items():
  p=pairs[k];a,b=p['a'],p['b'];w=c['findings'];z=brute(a,b);assert z==w['align']
  links=[i for i in range(len(a))if a[i]==b[0]]
  if links:assert links==w['lead_links']and 'review_lead' not in w
  else:assert w['review_lead']==b[0]
  assert w.get('left_only',[])==[i for i,x in enumerate(a)if x in set(a)-set(b)]
  assert w.get('right_only',[])==[i for i,x in enumerate(b)if x in set(b)-set(a)]
  assert w.get('extra',[])==sorted(next(iter(set(range(len(b)))-{j for i,j in y})) for y in z if len(y)==len(a)==len(b)-1)
  h=collections.defaultdict(list)
  for i,m in enumerate(a):h[m].append(i)
  assert sorted(w.get('homonyms',[]))==sorted(j for j in h.values()if len(j)>1)
  gaps=[];stops=[];ties=[];runs=[];r0=0
  for j in range(1,len(a)):
   delta=a[j]-a[j-1]
   if delta==1:continue
   runs.append([r0,j]);r0=j
   if delta<0:stops.append(j-1)
   elif not delta:ties.append(j-1)
   else:gaps.append([j-1,a[j-1]+1,a[j]-1])
  assert w['runs']==runs+[[r0,len(a)]]and gaps==w.get('gap_boundary',[])and ties==w.get('tied_boundary',[])and stops==w.get('restart_boundary',[])
  for i,l,r in p['links']:
   assert q[i]['call']==d[i]['call']==k and [l,r]==[q[i]['left'],q[i]['right']]
   for j,(src,n)in enumerate([(l,a),(r,b)]):
    t=s[src];loc=t['source']['locator'];fs=[f for f in t['fields'] if f['role']=='number'];assert [int(f['value'])for f in fs]==n
    if i not in gg:continue
    g=gg[i]['sides'][j];ix=d[i]['slot'][j];f=fs[ix];assert (ix,loc['file'],loc['sha'],src,f['value'],f['start_byte'],f['end_byte'],f['span'])==tuple(g[u]for u in 'index file sha key printed start end span'.split())
   if i not in gg:assert d[i]['action']=='stream only';continue
   x,y=d[i]['slot'];assert gg[i]['different']==(a[x]!=b[y]);tot=sum([x,y]in t for t in z)
   if tot==len(z):assert d[i]['action']==('whole integers equal'if a==b else 'equal local only')
   else:
    assert a[x]!=b[y]and d[i]['action']==('shift possible'if any(u==x or t==y for u,t in itertools.chain(*z))else 'both unpaired')
 print('OK pairs',len(v),'apps',len(pr),'tasks',len(d),'joined',len(set(q)&set(gg)),'ambiguous',sum(x['ambiguous']for x in d.values()),'solutions',sum(len(x['findings']['align'])for x in v.values()))
if __name__=='__main__':check()
