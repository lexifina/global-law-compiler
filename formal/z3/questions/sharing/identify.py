"""Small conservative transducer. No metadata (except jurisdiction), outcomes or second text used."""
import re,sys,json,hashlib,pathlib,time
S=pathlib.Path('sharing'); P=re.compile
NUM='sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty'.split()
W=dict(zip(NUM,[16,17,18,19,*range(20,90,10)]));U='zero one two three four five six seven eight nine'.split()
def number(s):
 if re.fullmatch('[0-9]{2}',s):return int(s)
 a,*rest=re.split('[- ]',s);n=W[a]
 if rest:
  if n%10 or len(rest)!=1:raise ValueError()
  n+=U.index(rest[0])
 return n
OFF=[('reps','house of representatives'),('senate',r'senate|senator'),('state','house of assembly'),('national','national assembly'),('parliament','parliament'),('governor','governor'),('president','president'),('provincial',r'provincial (?:assembly|legislature)'),('council',r'councillor'),('legislature',r'legislative house')]
GEN=r'(?:election (?:as|of|to)|(?:member|seat|elected) (?:as |of |in |to ))'
ACTIONS=r'\b(?:qualified|eligible) (?:to (?:be elected|stand|contest)|for election)|\belected as (?:a )?member.*?unless|\bqualifications? for (?:election|membership)'
REG=r'\b(?:registered (?:as a[n]? (?:voter|elector)|in (?:the |a )?(?:electoral roll|register of (?:voters|electors)))|registration as a[n]? (?:voter|elector)|entitled to [^.;]{1,40} (?:enter|insert)ed[^.;]{0,45} (?:register|roll))\b'
VOTE=r'\b(?:minimum voting age|entitled to vote|qualified to vote|right to vote)\b'
CLOCK=[('nomination',r'(?:on|at|by)(?: the)? (?:day|time|date) of (?:his |the )?nomination'),('fixed',r'on (?:the|a) (?:prescribed|qualifying|specified|appointed) date'),('poll',r'(?:on|at|by) (?:the )?(?:day|date|time) of (?:an |the )?(?:poll|election)\b')]
R=re.search

def identify(d):
 t=d['text'];i,j=d['focus'];a=t[i:j];assert a==d['age']
 try:n=number(a.lower())
 except (ValueError,KeyError):return [],'age words'
 # trim to local provision paragraph or sentence; cut off later paragraphs
 p=lambda x:' '.join(x.lower().split())
 before=re.split(r'(?:^|\n)\s*\(\d+[A-Z]?\)\s+',t[:i])[-1]
 left=p(re.split(r'\.\s+(?=[A-Z(])',before)[-1]);right=p(re.split(r'\.\s+|\n\s*\(\d+',t[j:])[0]);s=left+' __ '+right
 if R(r'\b(?:declar\w*|appear\w*|presumed|omission|ordinary reside|offence|not yet|not attained|until|has not|shall not be entitled|may not|under the age|guilty|below|believe|ceases?|older than|not more than|over the age|before attaining|not eligible|disqualified)\b',s):return [],'direction or evidence'
 if not (R(r'\b(?:attained|attains|attain)(?: the)?(?: minimum)? age of$',left) or R(r'\bminimum voting age of$',left) or R(r'\b(?:not less than|at least)$',left) and R(r'^years? of age',right) or R(r'\bage of$',left) and R(r'^years (?:or above|or (?:over|more))',right)):return [],'not simple inclusion'
 if R(r'\b(?:unless|provided that|except|but if)\b',right) or R(r'\b(?:age of|years of age)\b',right[22:]) or R(r'\d\d years? (?:for|of age)',right):return [],'alternative'
 # choose the provision's head rather than ancillary voter conditions on a candidate
 if R(ACTIONS,left):action='C'
 elif R(REG,s):action='R'
 elif R(VOTE,s):action='V'
 else:return [],'act missing'
 context=left if action=='C' else s
 roles=[k for k,b in OFF if R(r'\b(?:'+b+r')\b',context)]
 if len(roles)>1 or (not roles and (action=='C' or R(GEN,context))):return [],'office missing or ambiguous'
 if R(r'\b(?:deputy|vice[- ]?|assistant|acting|speaker|mayor|leader|local government|chair|minister|commission|secretary)\w*\b',context if action=='C' else left):return [],'office modifier'
 # clock specifically about age, not residence or action date
 clocks=[k for k,x in CLOCK if R(r'^((?:years?)?( of age)?( or (?:above|over))? ?)?'+x,right)]
 if not clocks and any(R(x,s) for _,x in CLOCK):return [],'check date attachment'
 return [action,roles[0] if roles else 'unspecified',clocks[0] if clocks else 'unspecified',n],''

def project(ds):
 out={}
 for d in ds:
  a,why=identify(d)
  out[d['id']]=[a,why]
 return out
if __name__=='__main__':
 t=time.process_time();mode=sys.argv[1];ds=json.loads((S/(mode+'.json')).read_text());ans=project(ds);s=json.dumps(ans)
 with open(S/(mode+'.a'),'x') as f:f.write(s)
 print(len(ans),sum(bool(a) for a,r in ans.values()),hashlib.sha256(s.encode()).hexdigest(),round(time.process_time()-t,6))
