import hashlib,json,random,re
H=lambda b:hashlib.sha256(b).hexdigest()
name='sc492-food';release='20261219.1';seed=492190411
phrase='direktiv 2000/13/EF'
bridge='forskrifter/2014/for-2014-11-28-1497#par:1'
target='food-information-regulation#art:53'
call=r'som definert i (?:henholdsvis )?artikkel (?:[1-9]\d?(?: nr\. \d+(?: bokstav [a-z]\))?)?|[1-9]\d? og [1-9]\d?) i direktiv 2000/13/EF\b'
def trigger(t):
 if t.count(phrase)!=1 or re.search('oppheving|overgang|opphevet|tidligere|endring av direktiv|før den',t,re.I):return
 m=re.search(call,t)
 if m:return m[0]
def key(v,w):return 'nofood:'+H(('no|'+v+'|'+w).encode())[:32]
def draw(keys):
 frame=sorted(set(keys));return dict(seed=seed,frame=frame,sample=random.Random(seed).sample(frame,min(1,len(frame))),metric='both independent normal readers yes; no replacement')
if __name__=='__main__':
 frame={}
 for a,u,m,n,p,w,t,i in map(json.loads,open('extra')):
  if u=='no' and n=='2000/13' and trigger(t):frame[key(m['prov'],trigger(t))]=m['prov']
 print(json.dumps(dict(draw(frame),provisions=frame)))
