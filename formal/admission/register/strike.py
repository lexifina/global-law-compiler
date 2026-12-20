from probe38 import *
ff=list(dict.fromkeys([p for s in G.values()for p in s]+list(P('formal/Juris').glob('*.lean'))));defs=set()
for f in ff:
 defs.update(re.findall(r'(?m)^ *(?:(?:private|noncomputable) )?(?:def|abbrev) (\w+)',f.read_text()))
S={};first={};dup={};entries={};cnt=collections.Counter();cache={}
for k in G:
 b=json.load(open(R/(k+'.38.json')));s=one(G[k],lambda ys,pre:''.join('#probe '+x['name']+'\n#print axioms '+x['name']+'\n'for x in ys));w=P(b['file']);assert w.read_text().replace('import Seal\n','import SealNext\n')==s and b['hash']==h(w)
 L=gzip.open(R/(k+'.38.gz'),'rt').read();assert not re.search(r'sorryAx|\bofReduce|\bnative|error:',L);assert len(b['info'])==len(re.findall('^DEPS ',L,re.M));S.update({v['id']:v for v in b['info']})
for x in A:
 if 'orig'in x:continue
 e=(x['statement'],x['proof']);n=x['id'];entries[n]=x
 if e in first:dup[n]=first[e]
 else:first[e]=n

def tok(d):return r"(?<![\w'.])"+re.escape(d)+r"(?![\w'])"
def variants(x):
 a=x['id'];n=x['name'];s=x['chunk'];q=S[a];t=s.split(n,1)[-1];vs=[]
 for v in sorted(set(re.findall(r"(?<![\w'.])(?:\w+\.)*\w+",t))):
  if v.split('.')[-1]not in defs or v==n:continue
  if not any(d==v or d.endswith('.'+v) for d in q['dependencies']):continue
  vs.append(('hide',v))
 for p,b in q['premises']:
  if re.fullmatch(r"\w+'*",p):vs.append(('remove',p))
 if n.startswith('q_') or x['ref']==70:vs.append(('flip',None))
 return vs

def run(k,check=False):
 obs=[];j=0
 def gen(ys,pre):
  nonlocal j
  seed='\n';start=pre.count('\n')+2
  for x in ys:
   a=x['id'];n=x['name']
   if a not in entries or a in dup:continue
   for kind,d in variants(x):
    j+=1;tag='Strike'+str(j);opaque='New'+tag
    orig=x['chunk'];s=orig.replace(n,tag,1);decl=''
    if kind=='hide':
     decl=f'#seal {d} qas {opaque}\n';s=re.sub(tok(d),opaque,s);assert opaque in s
    elif kind=='remove':
     s=re.sub(r'\('+re.escape(d)+r'\s*:\s*(?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)', '',s,1)
     if s==orig.replace(n,tag,1):continue
    else:
     t,u=headers(s)
     if x['ref']==70:t=re.sub(' = (some [0-9]+|none)$',lambda m:' = some 1' if m[1]=='none' else ' = none',t)
     elif '∃ t, Agrees'in t or '∃ xs, Agrees'in t:t=t[:t.index(':')+1]+' ¬ ('+x['statement'][1:]+')'
     else:t=re.sub(' (true|false)$',lambda m:' '+str(m[1]=='false').lower(),t)
     assert t!=headers(s)[0],orig;s=t+' := '+u
    text=decl+s+'\n#print axioms '+tag+'\n\n';end=start+text.count('\n');obs.append(dict(id=a,test=kind,item=d,start=start,end=end,tag=tag));start=end;seed+=text
  return seed
 src=one(G[k],gen)
 print(k,len(obs),collections.Counter(x['test']for x in obs),flush=True)
 if check or not obs:return
 w,rc,log,t=compile38(src,'Strike'+k,282);errors={int(a):b for a,b in re.findall(r'^.*?\.lean:(\d+):\d+: error(?:\([^)]*\))?: (.*)',log,re.M)};assert errors or rc==0,(rc,log[-300:]);F=collections.Counter()
 for a in obs:
  es=[errors.pop(i) for i in list(errors) if a['start']<=i<a['end']];matches=[l for l in log.splitlines() if a['tag']+"'"in l and 'axiom'in l]
  result='held'if not es and len(matches)==1 and 'sorry'not in matches[0]else 'open'if not es or re.search('timeout|heartbeat|unknown constant|ambiguous|maximum recursion',' '.join(es),re.I)else'rejected'
  a.update(outcome=result,detail=(es or matches or ['no line'])[0][:160]);F[(a['test'],result)]+=1
 print('ran',k,rc,len(errors),list(errors.items())[:2],F,t,flush=True)
 (R/('strike'+k+'.json')).write_text(json.dumps(dict(obs=obs,file=str(w),hash=h(w),outside=errors,time=t),ensure_ascii=False))
if __name__=='__main__':
 print(len(S),len(entries),len(dup),len(defs),collections.Counter(b for a,q in S.items() for _,b in q['premises'] if a in entries))
 for k in (sys.argv[2:]or G):run(k,sys.argv[1]=='preview')
