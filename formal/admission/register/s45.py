'''Independent audit of exact RuleSpan applications; frozen vocabulary (no general lexical or legal claim).'''
from pathlib import Path as P
import json,gzip,hashlib,itertools,collections,re
from fractions import Fraction
R=P('proofs/register');g=R/'rs';s=R.parent/'standard';H=lambda b:hashlib.sha256(b).hexdigest();j=lambda x:json.dumps(x,ensure_ascii=False)
def find(t,cc):
 # deliberate closed lexicon rather than replaying regex: split into word spans for Europe.
 ans=[]
 if cc=='jp':
  for i in range(len(t)):
   for word in ('過半数','三分の二以上'):
    if t.startswith(word,i):ans.append((i,i+len(word)))
 else:
  words=[]
  for alnum,grp in itertools.groupby(range(len(t)),key=lambda i:t[i].isalnum()or t[i]=='_'):
   p=list(grp)
   if alnum:words.append((p[0],p[-1]+1))
  for i,(a,b)in enumerate(words):
   for _,e in words[i+1:i+4]:
    w=t[a:e].casefold()
    if cc=='nl' and w in ('meer dan de helft','volstrekte meerderheid') or cc=='pl' and w in ('bezwzględną większością','bezwzględną większość','bezwzględnej większości','bezwzględna większość'):ans.append((a,e))
 return ans

def calculate(t,cc):
 found=find(t,cc);xs=[];hits=[];pos=0
 for a,b in found:
  assert a>=pos
  if a>pos:xs.append([t[pos:a],None])
  w=t[a:b];u=len(t[:a].encode());v=len(t[:b].encode());assert t.encode()[u:v]==w.encode()
  n,d,m=(2,3,'inclusive')if w=='三分の二以上' else(1,2,'strict');xs.append([w,[n,d,m]])
  rec=','.join(map(str,[a,u,b,v,n,d,str(n==1).lower()]))
  hits.append((rec,w,u,v,Fraction(n,d)));pos=b
 if pos<len(t):xs.append([t[pos:],None])
 output=[('H',rec,w)for rec,w,*_ in hits];active=''
 for i in range(len(t.encode())+1):
  h=[r for r,_,u,v,_ in hits if u<=i<v];assert len(h)<=1;look=h[0] if h else '-'
  if look!=active:active=look;output.append(('B',i,look))
 for den in range(1,9):
  for num in range(den+1):
   q=Fraction(num,den);z='-'
   for r,_,u,v,f in hits:
    if q<f or q==f==Fraction(1,2):z=r;break
   output.append(('R',f'{num},{den}',z))
 return xs,output

def check():
 raw=json.loads((R/'rawS.json').read_text());db=list(map(json.loads,gzip.open(s/'inputs.gz')));assert len(raw)==len(db)==105
 expected=[];seen=set();decls=[];neg=[];calls=[];used=[];apps=[];w={};cov=collections.Counter();cases={}
 for idx,d in enumerate(db):
  m=d['source'];cc=m['cc'];src=raw[cc+'/'+str(d['ordinal'])];t=src['text'];key=H(t.encode());co=(cc,m['provision']);assert co not in seen and key==m['sha256'] and m['provision']==src['prov_id'] and t==d['text'] and m['act']==src['act_id'];seen.add(co);cov[cc]+=1
  a,b=find(t,cc)[0];n=len(calls);tests={'':t}
  if idx<25:tests.update({'!':t[:a]+'_'*(b-a)+t[b:],'+':t+'\n'})
  for k,t1 in tests.items():
   xs,out=calculate(t1,cc);name='s'+str(len(calls));tag=key+k
   if not k:
    assert xs==d['pieces'];old=out;cases[name]=(t,key,xs,out);used.append(key)
    for i in range(1,11):apps.append('theorem t%d_%02d : S%02d %s := span%02d %s'%(n,i,i,name,i,name))
   else:
    for col in 'HBR':
     vals=lambda z:[row for row in z if row[0]==col]
     assert (vals(out)==vals(old))==(k=='+');cov[k+col]+=1
   def piece(pair):
    text,v=pair;body='some ⟨%d,%d,.%s⟩'%tuple(v) if v else 'none'
    return '⟨'+j(text)+', '+body+'⟩'
   line='def '+name+' : List Piece := ['+', '.join(map(piece,xs))+']'
   (neg if k else decls).append(line);calls.append('  diagnostic '+j(tag)+' '+name)
   for letter,x,y in out:expected.append(f'{letter}\t{tag}\t{x}\t{y}')
 def same(module,lines):assert(g/(module+'.lean')).read_text().splitlines()==lines,module
 same('Streams',['import RuleSpan','namespace Streams','open RuleSpan',*decls,'end Streams']);same('RunS',['import Consumer','import Streams','open RuleSpan Streams',*neg,'def main : IO Unit := do',*calls]);same('AppsS',['import SpanProof','import Streams','namespace AppsS','open RuleSpan Streams',*apps,'end AppsS'])
 payload=('\n'.join(expected)+'\n').encode();assert gzip.open(g/'got.gz').read()==payload and len(expected)==7494 and len(set(used))==105 and len(calls)==155 and len(set(apps))==1050
 return cov,cases,payload
if __name__=='__main__':
 cov,cases,p=check();print(cov,H(p))
 for n in ['s0','s18','s92']:
  t,key,xs,out=cases[n];print(n,[x for x in out if x[0]=='H'])
