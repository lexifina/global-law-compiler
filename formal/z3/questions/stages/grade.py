from parse import *
import collections,time,hashlib,resource,sys
FIELDS='value unit stage actor action start mode'.split()
KEYS=['d w m','initial later after other both','pres gov king house speaker court auto other','sign decline respond refer present debate publish force deemed other','receipt passage return assent publication introduction decision other','due may late wait other']
def byid(rows):return {k+'.'+str(j):v for k,r in rows.items() for j,v in enumerate(r,1)}
def tagtext(t):
 it=itertools.count(1);return TAG.sub(lambda m:f'[[{next(it)}:{m[0]}]]',t)
def labels(file,src,keys):
 ans={}
 for s in open(file):
  if not s.strip():continue
  head,quote,note=map(str.strip,s.split('|'));k,*row=head.split();assert k not in ans and k in keys,k
  assert len(quote)>=6 and quote in tagtext(src[k.split('.')[0]]) and '[['+k.split('.')[1]+':' in quote,(k,quote)
  if row==['?']:ans[k]=None;continue
  assert len(row)==7 and row[0].isdigit() and all(a in b.split() for a,b in zip(row[1:],KEYS)),(k,row)
  ans[k]=tuple(row)
 assert set(ans)==set(keys),set(keys)-ans.keys();return ans

def compare(dst,gold):
 confusion=collections.Counter();bad={};field=collections.Counter()
 pairs=collections.defaultdict(list)
 for k,g in gold.items():
  p=dst[k];tag='skip' if g==p==None else 'miss' if not p else 'unsafe' if not g else 'exact' if p==g else 'wrong'
  confusion[tag]+=1
  if g and p:field.update(x for x,i,j in zip(FIELDS,g,p) if i==j)
  if g!=p:bad[k]=[g,p]
  pairs[k.split('.')[0]].append(k)
 meet=collections.Counter()
 for members in pairs.values():
  for i,j in itertools.combinations(members,2):
   def joined(d):
    a,b=d[i],d[j]
    if not (a and b) or 'other' in a or 'other' in b:return False
    # Recall prompt only: same slot, not proof of one event
    return a[1:6]==b[1:6]
   meet[(str(int(joined(gold)))+str(int(joined(dst))))]+=1
 return dict(tags=confusion,fields=field,bad=bad,slotPairs=meet)

def main():
 src=sources();rows=json.load(open('source'));assert all(hashlib.sha256(x['text'].encode()).hexdigest()==x['hash'] for x in rows)
 t=time.process_time();d=byid({k:run(s) for k,s in src.items()});dt=time.process_time()-t
 assert len(d)==40
 if '--write' in sys.argv:
  with open('predict','x') as f:json.dump(dict(cpu=dt,rows=d,peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),f)
  return
 assert json.load(open('predict'))['rows']==json.loads(json.dumps(d))
 a=labels('a',src,d);b=labels('b',src,d)
 g={k:v for k,v in a.items() if v==b[k]}
 print(json.dumps(dict(same=len(g),positive=sum(x!=None for x in g.values()),readerDisagreement={k:[a[k],b[k]] for k in a if k not in g},rule=compare(d,g),A=compare(d,a),B=compare(d,b))))
if __name__=='__main__':main()
