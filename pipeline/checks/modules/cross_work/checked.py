"""Count reached and sample after screening; broad only, not correction supplement."""
import gzip,json,pathlib,collections,random
P=pathlib.Path;L=json.load(open('cleanlog.json'));assert not L['errors'] and L['shards']==93
K=json.load(open('../types-text/broadout/contract.json'))['checks'];rows=[];S={};R={}
for k in ['na-07','na-08','na-13','na-14','na-16','na-17','promised','powers']:
 g=K[k]['langs'];good=[(p,v,l,n) for p,v,l,r,n in L['totals'] if not r and (g=='*' or l in g)];n=sum(a[-1] for a in good);C={a.split(':')[1]:b for a,b in L['bycc'].items() if a.startswith(k+':')};z=sum(C.values());x=L['raw'].get(k,0);assert x==z+sum(b for a,b in L['dropped'].items() if a.startswith(k+':'))
 rows.append(dict(k=k,n=n,langs=sorted(set(i[2] for i in good)),raw=x,kept=z,bycc=C));S[k]=[];R[k]=random.Random(1266+z);print(k,n,len(rows[-1]['langs']),x,z,collections.Counter(C).most_common(5))
A=collections.Counter();B=[]
for f in sorted(P('clean').glob('s*.gz')):
 for j,d in enumerate(map(json.loads,gzip.open(f))):
  k=d['k'];A[k]+=1;i=A[k];d['source_index']=f.name+':'+str(j)
  if len(S[k])<40:S[k].append(d)
  else:
   u=R[k].randrange(i)
   if u<40:S[k][u]=d
  if k!='powers':B.append(d)
for r in rows:assert A[r['k']]==r['kept']
json.dump(rows,open('reached.json','w'));json.dump(S,open('broad.review','w'),ensure_ascii=False);json.dump(B,open('other.review','w'),ensure_ascii=False)
