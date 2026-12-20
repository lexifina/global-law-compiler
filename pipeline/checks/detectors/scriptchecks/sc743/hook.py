from scan import *
H=lambda b:hashlib.sha256(b).hexdigest()
name='sc743-seil';release='20261219.1';seed=743190430
target='regulation/2016/424#art:47'
def witness(t):return 'Directive 2000/9/EC is repealed with effect from 21 April 2018.' in t and 'References to the repealed Directive shall be construed' in t
def trigger(t):
 if re.search(r'Übergang|Umsetzung|aufgehoben|vor dem|früher|2018|bis zum|geltenden Fassung vom',t,re.I):return
 m=re.search(r'\b(?:Artikel 4(?: Abs\. [12])?|Anhang(?:s)? (?:I|II|III|VIII)) der Richtlinie 2000/9/EG\b',t)
 if m:
  w=t[max(0,m.start()-105):m.end()+105].strip()
  if t.count(w)==1:return w
def code(u,v,w):return 'seil:'+H((u+'|'+v+'|'+w).encode())[:32]
def draw(keys):
 frame=sorted(set(keys));return dict(seed=seed,frame=frame,sample=random.Random(seed).sample(frame,min(3,len(frame))),metric='both independent normal readers yes; no replacement or redraw; one per provision')
if __name__=='__main__':
 frame={}
 for k,r,m,w in analyze(map(json.loads,gzip.open('rows.gz'))):
  u,a,v,t,*_=r
  if k=='L2000/9' and u.startswith('de-') and len(w)==1 and w[0][0][2]==target and witness(w[0][0][3]) and trigger(t):frame[code(u,v,trigger(t))]=[u,v]
 print(json.dumps(dict(draw(frame),provisions=frame),sort_keys=True))
