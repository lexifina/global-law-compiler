import re,hashlib,random,json
H=lambda b:hashlib.sha256(b).hexdigest()
seed=491190400
name='sc491-dkdom'
release='20261219.1'
marker='Stk. 2. Lov nr. 429 af 31. maj 2000 om behandling af personoplysninger ophæves.'
when='Loven træder i kraft den 25. maj 2018.'
phrase='i overensstemmelse med lov om behandling af personoplysninger.'
def trigger(u,a,v,t,q,title,url,status='Valid'):
 if status!='Valid' or q!='ok' or u!='dk-retsinformation-secondary-law':return False
 if not re.fullmatch('bulk/lta/202[2-6]/[1-9][0-9]*',a) or not re.fullmatch(a+r'#par:\d+',v):return False
 if url!='https://www.retsinformation.dk/eli/'+a[5:]+'/xml':return False
 if re.search(r'(?i)færø|grønland|ændring|ophævelse|tidligere|hidtil|overgang|ikrafttræd',title+' '+t):return False
 return t.count(phrase)==1 and bool(re.search(r'\b(?:kan|skal)\b',t))
def draw(frame):
 keys=sorted(set(frame));return dict(seed=seed,frame=keys,sample=random.Random(seed).sample(keys,min(1,len(keys))))
def key(u,v):return 'dkdom:'+H((u+'|'+v+'|'+phrase).encode())[:32]
