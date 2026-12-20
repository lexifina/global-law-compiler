"""Frozen held-text challenge: ten original whole acts and ten one-edit twins.
Labels in here were coded manually, NOT read out of the solver traces.
"""
from gather import held
import copy,random,json,hashlib,re,sys
from pathlib import Path
# Seat interval (one seat per lettered office incl IE 9(f)), ordinary quorum floor;
# full appointments, no substitutions, one vote each, relevant chairs available.
entries={
 46:(7,7,5,'Five members of the Commission constitute','Eight members of the Commission constitute',8),
 67:(5,5,3,'Three members of the Board shall form','Five members of the Board shall form',5),
 15:(9,9,4,'shall consist of four members','shall consist of nine members',9),
 63:(8,8,5,'Five members shall form a quorum','Eight members shall form a quorum',8),
 22:(10,10,6,'meeting of the Council shall be 6','meeting of the Council shall be 10',10),
 61:(12,18,6,'meeting of the Council is 6 members','meeting of the Council is 19 members',19),
 4:(12,12,6,'Six members of the Committee shall form','Thirteen members of the Committee shall form',13),
 17:(9,9,5,'the Commission shall be five members which','the Commission shall be ten members which',10),
 6:(7,7,4,'shall be one half of the members','shall be seven members',7),
 20:(5,5,3,'meeting of the Board shall be three','meeting of the Board shall be five',5)}

def cases():
 rnd=random.Random(1719);tags=list(entries);rnd.shuffle(tags);flip=[1,1,1,1,1,0,0,0,0,0];rnd.shuffle(flip)
 acts={i:a for i,a,d in held() if i in entries}
 for reader in 'XY':
  for j,i in enumerate(tags):
   key=reader+str(j+1).zfill(2);a=copy.deepcopy(acts[i]);low,high,q,find,repl,new=entries[i]
   changed=(reader=='X')==flip[j]; assert sum(p['text'].count(find)for p in a['pp'])==1
   if changed:
    for p in a['pp']:p['text']=p['text'].replace(find,repl)
    q=new
   yield key,i,changed,a,(low,high,q)

def enum(l,h,q):
 # All ordinary members may vote, no proxies; no abstentions on the tie test.
 for n in range(l,h+1):
  for present in range(n+1):
   if present<q:continue
   for yes in range(1,present):
    if present-yes==yes:return 'BOTH'
 return 'MEET' if q<=h else 'NONE'

def script(t):
 # Independent English shortcut, not the same reader with the theorem prover replaced.
 words='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
 def read(k):return int(k) if k.isnumeric() else words.index(k) if k in words else 0
 def one(pat):
  vals={read(n) for n in re.findall(pat,t)}-{0};return vals.pop() if len(vals)==1 else 0
 h=one(r'(?:consist[s]?|composed) of (\w+) members')
 if not h:
  n=one('chairperson and (\\w+) other members');h=n+1 if n else 0
 q=one(r'quorum (?:[^.;]{0,65} )?(?:be|is|of) (\w+)\b') or one(r'(\w+) members[^.;]{0,32}? (?:form|constitute) a quorum')
 if not q and 'one half of the members' in t:q=(h+1)//2
 if not q or not h or 'casting vote' not in t:return '?'
 return 'NONE' if q>h else 'MEET' if q==h and h%2 else 'BOTH'

def challenge(kind):
 from run import solve
 for key,i,changed,a,par in cases():
  t=a['title']+'\n'+'\n\n'.join(p['prov_id'].split('#')[-1]+' '+p['text'] for p in a['pp'])
  if kind=='deck':
   dest=Path('review3');dest.mkdir(exist_ok=True);(dest/(key+'.txt')).write_text('[TEST COPY — MAY BE ALTERED — NOT LAW]\n'+t+'\n');continue
  p,rs,b,c=solve(a);flags={r['question'].kind:r['positive']['result'] for r in rs}
  res='NONE' if flags.get('cross')=='unsat' else {'sat':'BOTH','unsat':'MEET'}.get(flags.get('turnout'),'?') if flags.get('cross')=='sat' else '?'
  print(key,i,int(changed),enum(*par),script(t.lower()),res,hashlib.sha256(t.encode()).hexdigest())
if __name__=='__main__':challenge(sys.argv[-1])
