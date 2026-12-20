"""National official origins only. Output aggregates only; neither readings nor judgments."""
import sys,collections,urllib.parse as u,os,re,json
sys.path.insert(0,'../strong-core')
import run1 as r,privacy as z
assert z.REV=='p2'
initial='jp nl pl cz si ee tw kr de fr br pt gb ie nz au ca us in sg mt ke za mx es hr hu is se fi gr dk no ro tt mu ng pk bb bd bz bm bw jo be lk it lu gh co ar uy hk jm na zm zw'.split()
def jobs(want):
 return [x for x in r.jobs() if x['part']=='national' and x['path']=='index/'+x['cc'] and x['cc'] not in z.BLOCK and x['cc'] in want and not r.bar.search(x['unit'])]
def host(v):
 s=u.urlsplit(v['url']);h=s.hostname
 if h and len(h)<80 and re.fullmatch('[a-z0-9.-]+',h) and s.scheme in ('https','http') and s.netloc.lower()==h:return h

def prep(x):
 r.ready();c=collections.Counter();d,b,p=r.inventory(x,c)
 assert p.resolve()==(r.base/'index'/x['cc']).resolve()
 d={a:v for a,v in d.items() if v['level']in ('acts','secondary','constitution') and host(v) and z.metaok(v['title']+' '+v['url'])}
 return c,d,b,p
if __name__=='__main__':
 xs=sorted(jobs(initial),key=lambda x:x['cc']); assert len(xs)==len(set(x['cc']for x in xs))
 for x in xs[int(sys.argv[1])::int(sys.argv[2])]:
  try:
   c,d,s,p=prep(x);print(x['cc'],len(d),','.join(h+':'+str(n) for h,n in collections.Counter(host(v) for v in d.values()).most_common(2)),flush=True)
  except Exception as e:print(x['cc'],type(e).__name__,flush=True)
