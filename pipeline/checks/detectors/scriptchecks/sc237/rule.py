import hashlib,json,random,re
H=lambda b:hashlib.sha256(b).hexdigest()
name='sc237-tomb';release='20261219.1';seed=237190430
def trigger(t):
 if re.search('jõustu|ülemineku|kehtetuks|varasem|enne |kuni ',t,re.I):return
 m=re.findall(r'käesoleva määruse § ([1-9][0-9]*) (alusel|lõikes [1-9][0-9]* sätestatud juhtudel)\.',t)
 if len(m)==1:return m[0][0],'käesoleva määruse § %s %s.'%m[0]
def hit(v,t,w,s):
 x=trigger(t)
 if not x or v==w or w!=v.split('#')[0]+'#par:'+x[0]:return
 if not re.fullmatch(r'\[Kehtetu - RT I 20\d\d-\d\d-\d\d \d+ \d+ 20\d\d-\d\d-\d\d\]',s):return
 if s[-11:-1]>'2026-12-16':return
 return x[1]
def key(v,z):return 'eetomb:'+H(('ee|'+v+'|'+z).encode())[:32]
def draw(frame):
 return dict(seed=seed,frame=frame,sample=random.Random(seed).sample(sorted(frame),min(len(frame),2)),metric='both independent normal readers yes; no replacement; pilot only')
if __name__=='__main__':
 import sys
 rows={(u,v):(t,b) for u,v,t,b in map(json.loads,sys.stdin)};frame={}
 for (u,v),(t,b) in rows.items():
  if b or not trigger(t):continue
  w=v.split('#')[0]+'#par:'+trigger(t)[0];s,dead=rows.get((u,w),('',False))
  if dead and (z:=hit(v,t,w,s)):frame[key(v,z)]=[u,v,w]
 print(json.dumps(draw(frame),sort_keys=True))
