from families import *
import json,hashlib,random,re,sys
name='sc237-cross';release='20261219.1';seed=237190431
H=lambda b:hashlib.sha256(b).hexdigest()
def trigger(v,w,t,title,s):
 if v.split('#')[0]==w.split('#')[0] or s!='[Kehtetu]':return
 if not (v.startswith('seadused/') and w.startswith('seadused/')):return
 m=re.fullmatch(r'seadused/[^#]+#para:([0-9]+)',w)
 if not m:return
 phrase=external('ee',title,m[1]);
 if not phrase:return
 p=r'(?<!\w)'+re.escape(phrase)+r' lõikes [1-9][0-9]* nimetatud komisjon\.'
 hits=re.findall(p,t,re.I)
 if len(hits)==1 and not re.search(r'varem|enne |kuni |kehtinud|üleminek',t,re.I):return hits[0]
def key(v,w,z):return 'eecommission:'+H(('ee|'+v+'|'+w+'|'+z).encode())[:32]
def draw(frame):return dict(seed=seed,frame=frame,sample=random.Random(seed).sample(sorted(frame),min(len(frame),1)),metric='both independent normal readers yes; no replacement')
if __name__=='__main__':
 rows=list(map(json.loads,open('ee.jsonl')));frame={}
 for v,_,t,b in rows:
  if b or 'nimetatud komisjon.' not in t:continue
  for w,title,s,dead in rows:
   if dead and (z:=trigger(v,w,t,title,s)):frame[key(v,w,z)]=[v,w]
 print(json.dumps(draw(frame),sort_keys=True))
