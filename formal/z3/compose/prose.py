"""Lexical projections, not silent closed readings. Text offsets are character offsets
only inside this module; Program.span emits UTF-8 byte slices of the original leaf.
"""
from ir import *
import scope
def rx(s):return re.compile(s,re.I)
nums={w:n for n,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
nums.update({'twenty-one':21,'twenty-five':25,'thirty':30,'forty':40,'fifty':50,'sixty':60,'sixty-five':65,'seventy':70,'eighty':80})
N=r'(?:\d{1,3}|'+'|'.join(sorted(nums,key=len,reverse=True))+r')\b'
def num(x):return int(x) if x.isdecimal() else nums[x.lower()]
# Real bodies only. No linking "the Committee" to "the Board" by proximity.
B=r'(?:assembly|commission|authority|agency|corporation|tribunal|council|committee|board|panel|senate|court)'
S=r'(?:not (?:less|fewer) than (?P<low>'+N+r') (?:and |but )?)?(?P<comp>not more than |at most |at least |(?:no|not) (?:less|fewer) than )?(?P<count>'+N+r') (?:other )?(?:members|persons)\b'
size=rx(r'\bthe (?P<who>'+B+r') (?:is to |shall |must |will |is )?(?:consists? of|be composed of|be constituted (?:by|of)|comprises?|have|composed of) '+S)
def bodies(x):
 if not re.search(B,x.t,re.I):return
 import meeting,bounds
 for m in size.finditer(x.t):
  if not meeting.head(x.t,m.start()):continue
  if 'other' in m[0].lower():continue
  sub=norm(m['who']);v=Var(sub,'sitting members','people',frame='meeting');ops=[]
  op='=' if not m['comp'] else '<=' if 'more' in m['comp'].lower() or 'most' in m['comp'].lower() else '>='
  hi=bounds.repeated.match(x.t,m.end())
  if hi and op!='>=' or m['low'] and op!='<=':continue
  if bounds.overshoot(x.t[hi.end() if hi else m.end():]):continue
  if op=='=' and re.match(' (of|from|and) (?:the |an? |[0-9])',x.t[m.end():],re.I):continue
  if m['low']:ops.append(x.atom(m,'number',v,'>=',num(m['low'])))
  ops.append(x.atom(m,'number',v,op,num(m['count'])))
  if hi:
   ops.append(x.atom(hi,'number',v,'<=',num(hi[1])))
   x.add(m.start(),hi.end(),sub,'hold quorate meeting','must',True,effect=AND(*ops),frame='meeting')
  else:x.rule(m,sub,'hold quorate meeting','must',True,effect=AND(*ops),frame='meeting')
 for m in meeting.introduce.finditer(x.t):meeting.roster(x,m)
 if 'quorum' in x.t.lower():meeting.attendance(x)
# Retain boundaries, not a guessed close of time. Use boundary indices for joined age tests; keep lexical singles as raw numbers.
age={
'en':(r'(?:under|below|(?:has |have )?not (?:attained|reached|yet attained)|less than)(?: the)?(?: age of)? |(?:has |have )?(?:attained|reached)(?: the)?(?: age of)? |not (?:less than|under) |at least |over (?:the age of )?|above (?:the age of )?',N,r'(?: years?(?: of age| old)?)?',r'under|below|not (?:attained|reached|yet)|^less'),
'es':(r'menor(?:es)? de |mayor(?:es)? de |no haya cumplido (?:los )?|haya cumplido (?:los )?',r'\d{1,3}',r' años',r'menor|no haya'),
'pt':(r'menor(?:es)? de |maior(?:es)? de |idade (?:inferior|superior) a ',r'\d{1,3}',r'(?: \(\w+\))? anos',r'menor|inferior'),
'fr':(r'(?:âgé(?:e)?s? de )?(?:moins|plus) de |n’ayant pas atteint l’âge de |ayant atteint l’âge de ',r'\d{1,3}',r' ans',r'moins|pas atteint'),
'pl':(r'(?:nie )?ukończy[łl]\w{0,3} |(?:poniżej|powyżej) (?:wieku )?',r'\d{1,3}',r' (?:lat|roku życia)',r'^nie |poniżej'),
'ru':(r'(?:в )?возрасте (?:до|от|старше|моложе) |(?:не )?достиг\w{0,4} возраста ',r'\d{1,3}',r'(?: лет| года?)?',r' до |моложе|^не '),
'ar':(r'(?:لم يبلغ|بلغ|دون|أتم|لم يتم) (?:سن )?',r'\d{1,3}',r' (?:عاما|سنة|سنوات)',r'لم|دون')}
agepat={l:rx(r'\b('+a+r')('+n+r')('+b+r')\b') for l,(a,n,b,_) in age.items()}
agepat['de']=rx(r'\b((?:nicht )?das |(?:vor|nach) (?:dem )?vollendete[mn] )(\d{1,3})(\. Lebensjahr(?: (?:noch )?(?:nicht )?vollendet)?)\b')
# A qualified term: A means [a] B who is C; later an A who is not C.
# Keep the unknown remainder explicit; do not close a genus as a biconditional.
words3=r"[\w-]+(?: [\w-]+){0,2}"
start=r'(?:["“‘\']|\*\*|(?<!\w)- )'
end=r'(?:["”’\']|\*\*)?'
dfn=rx(start+r'(?P<term>'+words3+r')'+end+r'\s+(?P<is>means|has the same meaning as) (?:an? |the |any )?(?:["“‘]|\*\*)?(?P<rhs>[\w-]+(?: [\w-]+){0,12})')
rel=rx(r'(?:who|which|that) (?:is|are|has been|have been) ')
stop={'in','under','by','with','on','as','mentioned','within','any','this','such','for','and','or','to','of','including','at','but','from','a','an','the','not','all','means','if'}
def predicate(t):
 m=rel.match(t);n=m.end() if m else 0;t=t[n:];neg=t.startswith('not ');n+=4 if neg else 0
 h=re.match('(?:a |an |the )?',t[4 if neg else 0:])[0];n+=len(h)
 out=[]
 for w in t[(4 if neg else 0)+len(h):].split()[:3]:
  if w in stop or w in ('who','which','that','appointed','required','referred','intended','designated','prescribed','specified','other','every','deemed','was','be','only','is','has'):break
  out.append(w)
 if not out:return None
 return n,' '.join(out),neg

def defs(x):
 for m in dfn.finditer(x.t):
  sub=norm(m['term']);rhs=norm(m['rhs']);s=m.start('rhs');head=x.p.span(x.c,*m.span('term'))
  if set(sub.split())&stop or sub[0].isdigit() or not any(c.isalpha() for c in sub):continue
  if re.search(r'\b(?:or|but|rather than|except|excludes?|including|excluding|does not)\b',x.t[s:re.search(r'[;.]|$', x.t[s:s+300]).start()+s],re.I):continue
  if x.t[s:m.end()].lower()!=rhs:continue
  v=Var(sub,'is '+sub,frame='lexicon');parts=[];a=x.p.atom(head,'term',v);q=predicate(rhs)
  if q and q[1]!=sub and not q[-1]:
   z=x.p.span(x.c,s+q[0],s+q[0]+len(q[1]));parts.append((q[1],False,z))
  f=re.search(r'\b(?:who|which|that) (?:is|are|has been|have been) ',rhs)
  if f:
   q=predicate(rhs[f.start():]);i=s+f.start()
   if q and q[1]!=sub and not scope.qual.match(x.t,i+q[0]+len(q[1])):parts.append((q[1],q[-1],x.p.span(x.c,i,i+q[0]+len(q[1]))))
  vals=[];alias=m['is'].lower()!='means' and len(parts)==1
  for pred,negative,src in parts:
   b=x.p.atom(src,'term' if alias else 'category',Var(sub,'is '+pred,frame='lexicon'));vals.append(NOT(b) if negative else b)
  for i,j,op,n in x.ages:
   if s<=i<s+70 and j<=m.end() and not re.search('[;,.]',x.t[s:i]):
    vals.append(x.p.atom(x.p.span(x.c,i,j),'number',Var(sub,'age boundary index','2n exact; 2n+1 interior',frame='lexicon'),op,2*n))
  if not vals:continue
  # The residual is a fresh parameter of this reading, never a conclusion.
  rem=x.atom(m,'residual',Var(sub,'other defining conditions '+str(len(x.p.rules)),frame='lexicon'))
  role='alias' if alias else 'definition'
  x.rule(m,sub,'definition',role,AND(*vals,rem) if not alias else AND(*vals),a,frame='lexicon');x.gloss[sub]=1

def qualify(x,terms):
 for m in terms.finditer(x.t):
  sub=norm(m[1]);h=m.end(1);tail=norm(x.t[h:h+80]);ff=h+1;vs=[];j=h
  relend=rel.match(tail);z=predicate(tail) if relend else None
  if z and z[1]!=sub and re.fullmatch(words3,z[1]) and not re.search(r'\b(?:about|thereby|being|hereby|made|only|also|than|then|thus|either|because|further|already|given|purposes|duly|part|required|responsible|likely|lawfully|immediately|used|been|previously|carried|carrying|received|done|carried|found|authorised|issued|prescribed|entitled|concerned|necessary|allowed|charged|taken|set|composed|expected|liable|issued|eligible|taken|capable|liable|provided|necessary|held|open|proposed|intended|seeking|admitted|payable|alleged|due|repealed|valid|obliged|then|subject|relevant|otherwise|delivered|established|reasonably|granted|permitted|engaged|notified|contained|considered|executed)\b',z[1]):
   j=ff+z[0]+len(z[1]);a=x.p.atom(x.p.span(x.c,ff,j),'category',Var(sub,'is '+z[1],frame='lexicon'));vs.append(NOT(a) if z[-1] else a)
  for i,k,op,n in x.ages:
   if h<i<=h+18 and (i==ff or x.t[h:i].strip().lower() in ('who','who is','who has','aged','of','who is aged')):
    vs.append(x.p.atom(x.p.span(x.c,i,k),'number',Var(sub,'age boundary index','2n exact; 2n+1 interior',frame='lexicon'),op,2*n));j=max(j,k)
  if vs and scope.admissible(x,m,j) and x.t[ff:j].lower()==tail[:j-ff]:
   a=x.p.atom(x.p.span(x.c,*m.span(1)),'term',Var(sub,'is '+sub,frame='lexicon'))
   x.add(m.start(),j,sub,'qualified instance','application',AND(a,*vs),frame='lexicon')

def ages(x):
 l=x.lang
 for m in agepat[l].finditer(x.t):
  if l=='en' and not m[3] and 'age of' not in m[1].lower():continue
  if l=='en' and not 'age' in m[0].lower() and 'old' not in m[0].lower() and not re.search(r'\b(?:child|person|aged|minor|adult|man|woman|age|boy|girl|he|she)\b',x.t[max(0,m.start()-36):m.start()],re.I):continue
  if l=='de' and 'vollendet' not in m[0].lower():continue
  under=re.search('nicht|vor' if l=='de' else age[l][3],m[0] if l=='de' else m[1],re.I)
  op='<' if under else '>' if re.search(r'\bover|above|mayor|maior|superior|plus|powyżej|старше',m[1],re.I) else '>='
  n=num(m[2]);x.ages.append((*m.span(),op,n));sub='unresolved bearer '+x.c+':'+str(m.start());a=x.atom(m,'number',Var(sub,'age','years'),op,n)
  x.rule(m,sub,'age qualification','condition',a)
# Modal phrase and guard lexicons. Unknown subjects do not form keys.
lex={
'en':('shall not|must not|may not|cannot|shall in no case|is not to','shall|must|is required to|is to','may|is entitled to|is permitted to','if|where|when|provided that','unless|except where|except if|except|other than'),
'es':('no podrá|no podrán|no deberá|no debe','debe|deberá|deberán|tendrá que','puede|pueden|podrá|podrán','si|cuando|siempre que','salvo que|salvo|a menos que|excepto'),
'pt':('não pode|não poderá|não deve|é vedado','deve|deverá|deverão|fica obrigado a','pode|poderá|poderão','se|quando|desde que','salvo se|salvo|exceto'),
'fr':('ne doit pas|ne peut pas|ne peut|ne doivent pas','doit|doivent|est tenu de','peut|peuvent','si|lorsque|quand','sauf si|sauf|à moins que'),
'de':('darf nicht|dürfen nicht','muss|muß|müssen|hat zu|ist verpflichtet','kann|können|darf|dürfen','wenn|falls|sofern','es sei denn|außer wenn'),
'pl':('nie może|nie mogą','musi|jest obowiązany|ma obowiązek','może|mogą|ma prawo','jeżeli|gdy|jeśli','chyba że|z wyjątkiem'),
'ru':('не может|не вправе|не должен','должен|должна|обязан|обязана','может|вправе','если|при условии','за исключением|если только не'),
'ar':('لا يجوز|لا يمكن|يجب ألا','يجب|يلتزم|يتعين','يجوز|يحق|يمكن','إذا|عندما','إلا إذا|باستثناء|ما لم')}
modal={};split={}
for l,(a,b,c,d,e) in lex.items():
 modal[l]=rx(r'\b(?:('+a+')|('+b+')|('+c+r'))\s+')
 split[l]=rx(r'\b(?:('+e+')|('+d+r'))\b')
article=rx(r'^(?:a|each|no|an|the|any|every|all|el|la|le|les|un|une|los|las|o|os|as|um|uma|der|die|das|ein|eine) ')
actor=rx(r'(?:^|\b)((?:(?:a|an|the|no|every|any|each|all) )?(?:[\w\-’]+ ){0,3}[\w\-’]+)$')
label=rx(r'(subject to|notwithstanding|except as provided (?:for )?in) (?:the provisions of )?section (\d+[a-z]?)(?: of this act| above| below)?\s*,')
simple=rx(r'\b(?:a|an|the|no|each|every|all|any) ((?:[\w\-’]+ ){0,3}[\w\-’]+)$')
cut=rx(r'[,.;:\n،؛—]| - |\s*\([a-z0-9]{1,2}\)|\s+(?:but|provided that|subject to|notwithstanding|and (?:shall|may|must))\b')
badactor=rx(r'\b(?:for|in|at|of|as|to|on|and|its|by|under|or|that|if|this|he|she|it|they|which|who|such|there|be)\b')
badact=rx(r'^(?:be|have|make|give|do|not|at|also|either|only|in|by|on|then|so)$|\b(?:such|so|it|this|them|its|same|him|her|referred|their|he|or|and|any other|said|under|specified)\b')
class Prose:
 def __init__(self,p,c,gloss):
  self.p=p;self.lang=p.meta['lang'];self.c=c;self.gloss=gloss;self.t=re.sub(r'\s',' ',p.text[c]);self.u=None;self.ages=[];self.refs=[]
 def span(self,m):return self.p.span(self.c,*m.span())
 def unknown(self):
  if not self.u:self.u=self.p.unknown(self.p.span(self.c),'open remainder: bearer/action identity, scope, time, other conditions, exceptions and priority not certified')
  return self.u
 def atom(self,m,k,v,op='=',val=True):return self.p.atom(self.span(m),k,v,op,val)
 def add(self,i,j,*args,**kw):return self.p.add(Rule('L'+str(len(self.p.rules)),self.p.span(self.c,i,j),*args,**kw,open=[self.unknown()]))
 def rule(self,m,*args,**kw):return self.add(*m.span(),*args,**kw)

def modals(x):
 l=x.lang;t=x.t
 for m in modal[l].finditer(t):
  m0=m.start();h=m.end();head=t[max(0,m0-90):m0].rstrip();tail=t[h:h+210];pre=re.split(r'[).,;:(،؛—]| - ',head)[-1].strip()
  a=(simple if l=='en' else actor).search(pre)
  if not a or len(head)==90 and a.start()==0 or not a[1] or len(a[1])<2:continue
  if l=='en' and head[:head.rfind(a[0])].strip() and re.search(r'\b(?:neither|nor|that|into which|to which|which|as if)\b',pre[:pre.rfind(a[0])],re.I):continue
  sub=norm(a[1]);neg=False
  if l=='en':
   if badactor.search(sub):continue
   neg=norm(a[0]).startswith('no ')
  else:sub=article.sub('',sub)
  if not sub:continue
  if l=='en' and re.search(r'\b(?:neither|nor|any|that|into which|to which|which|as if)\s+(?:the |a )?$',head[:head.rfind(a[0])],re.I):continue
  first=cut.search(tail);length=first.start() if first else len(tail);d=split[l].search(tail)
  if d and d.start()<length+3:length=min(length,d.start())
  if length>104 or length<3:continue
  act=norm(tail[:length]);i=max(0,m0-90)+head.rfind(a[0]);j=h+length
  if l=='en' and badact.search(act):continue
  mode='must-not' if m[1] or neg else 'must' if m[2] else 'may'
  if mode=='must-not' and neg and m[1]:continue
  # An opaque antecedent is an uninterpreted fact, not a claim it is satisfiable in law.
  guards=[];exceptions=[]
  for z in split[l].finditer(tail,max(0,length-1)):
   if z.start()>length+3 and not (guards and z[1]):break
   w=z.end();u=cut.search(tail,w);v=u.start() if u else len(tail);nextcond=split[l].search(tail,w)
   if nextcond:v=min(v,nextcond.start())
   cond=norm(tail[w:v]);j=h+v
   if len(cond)<3:break
   extra=x.p.atom(x.p.span(x.c,h+z.start(),j),'status',Var(sub,'premise: '+cond,frame='modal:'+act))
   into=exceptions if z[1] else guards;into.append(extra)
   for lo,hi,op,n in x.ages:
    if h+w<=lo<h+v and re.fullmatch(r'(?:(?:(?:he|she|the '+re.escape(sub)+r'|that person|the person) (?:is )?)?)',norm(t[h+w:lo])+' '):
     into.append(x.p.atom(x.p.span(x.c,lo,hi),'number',Var(sub,'age boundary index','2n exact; 2n+1 interior',frame='modal:'+act),op,2*n))
   if z[1]:break

  if not act or act in {'be taken','be deemed','be treated','apply','be made','be taken to','come into force'}:continue
  r=x.add(i,j,sub,act,mode,AND(*guards),unless=AND(*exceptions) if exceptions else False,frame='modal')
  near=t[max(0,i-100):i];ref=list(label.finditer(near))
  if x.lang=='en' and ref and not near[ref[-1].end():].strip():
   z=ref[-1];k=norm(z[1]);src=x.p.span(x.c,max(0,i-100)+z.start(),i)
   x.refs.append((r,z[2].lower(),('except' if k.startswith('except') else 'notwithstanding' if k=='notwithstanding' else 'subject-to'),src))

def ordinary(p,ps):
 gloss={};bylabel=defaultdict(list);parts=[]
 for v in ps:
  c=v['prov_id'];x=Prose(p,c,gloss);parts.append(x);x.unknown()
  if x.lang not in lex:continue
  for k in (v.get('path') or [])[-1:]:
   if re.fullmatch(r'(?:sec|art):\d+[a-z]?',k,re.I):bylabel[k.split(':')[1].lower()].append(c)
  ages(x)
  if x.lang=='en':bodies(x);defs(x)
  modals(x)
 if gloss:
  pat=rx(r'\b('+'|'.join(map(re.escape,sorted(gloss,key=len,reverse=True)))+r') (?=(?:who|that|which|under|above|over|below|aged|not|having|has|at least|less than)\b)')
  for x in parts:qualify(x,pat)
 lookup=defaultdict(list)
 for r in p.rules.values():lookup[r.source.clause,r.group()].append(r)
 for x in parts:
  for r,target,kind,src in x.refs:
   ids=[s for c in bylabel[target] for s in lookup[c,r.group()] if s!=r]
   if len(ids)!=1:r.open.append(p.unknown(src,'unresolved target §'+target));continue
   s=ids[0]
   if kind=='notwithstanding':s.links.append(('subject-to',r.id,src))
   else:r.links.append((kind,s.id,src))

 import classes
 classes.collect(p,parts)
 import council
 council.collect(p,parts)
 scope.screen(p,ps)
 import ballot
 ballot.collect(p,parts)
 import seats
 seats.collect(p,ps,parts)
 import agecase
 agecase.collect(p,parts)
 import voyage
 voyage.collect(p,parts,ps)
 import dates
 dates.collect(p,parts,ps)
 import medium
 medium.collect(p,parts,ps)
 import service
 service.collect(p,parts,ps)
