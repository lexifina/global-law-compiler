"""Independent clock screen. No decisions; temporal slots not facts about one execution."""
import re,json,itertools
NUMBERS='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
NUM=dict(zip(NUMBERS,range(21)));NUM.update(thirty=30,forty=40,fifty=50,sixty=60,seventy=70,eighty=80,ninety=90)
TAG=re.compile(r'(?i)\b(days|months|weeks)\b')
ACTORS={'pres':r'president','gov':r'governor(?:[ -]general)?','king':r'king|queen|crown','house':r'assembly|parliament|legislature|house|senate|council','speaker':r'speaker|clerk','court':r'court'}
def contains(p,x):return bool(re.search(r'\b(?:'+p+r')\b',x))
def quantity(left):
 m=re.search(r'\b(\d{1,3}|'+'|'.join(NUM)+r')\W*$',left)
 if not m or m[0][len(m[1]):].strip():return
 s=left[:m.start()];n=int(m[1]) if m[1].isdigit() else NUM[m[1]]
 # twenty-one etc
 p=re.search(r'\b([a-z]+)[- ]$',s)
 if p and p[1] in NUM:
  if n>9 or not (20<=NUM[p[1]]<=90):return
  n+=NUM[p[1]];s=s[:p.start()]
 if re.search(r'(?:\d|hundred|dozen|thousand)\W*$',s):return
 return s,n

def identify(t,m):
 # Keep inner references, trim parent paragraph numbers but not (a), (b)
 u=t[:m.start()].lower();v=t[m.end():].lower()
 sent=r'(?:[.!?](?:[”’\"]?\s+)|\n(?:\([0-9]+\)|\d+°?\s))'
 l=re.split(sent,u)[-1];r=re.split(sent,v,maxsplit=1)[0];flat=lambda s:' '.join(s.split())
 if TAG.search(l) or TAG.search(r):return
 got=quantity(l)
 if not got:return
 lead,n=got;lead=flat(lead);tail=flat(r);s=lead+' ~ '+tail
 if n<1 or len(s)>650 or contains('save|except|unless|before|prior|provisos?|instead|proposed|substitute|transitional|deleted|expiry of the term',s):return
 # Keep only the positive-period and simple deemed-inactivity families
 if not re.search(r'\b(?:within|not (?:later|more) than|within (?:a|the) period of)$',lead):return
 actors={a for a,p in ACTORS.items() if contains(p,s)}
 if not actors:return
 # A signer and certain other bodies may be named, distinguish subject from object
 mod='shall|must|may|fails?|has not|does not|has neither'
 def subject(a):
  return contains('(?:'+ACTORS[a]+r'),?\s+(?:'+mod+r')',s)
 choices=[a for a in actors if subject(a)] or list(actors&{'pres','gov','king'})
 if len(choices)!=1 or choices[0] not in ('pres','gov','king'):return
 actor=choices[0]
 # Guard against nested time conditions and passive recipient-only match
 if not subject(actor) and not contains(r'he|she|him|her|either|failure|fails?|without',s):return
 if contains('amendment of (?:the|this) constitution|financial|appropriation|governor in council|executive council|commence|published|petition|electors|dissolution',s):return
 if contains('resubmit(?:s|ted)?|re-submit(?:s|ted)?|again|second time|represented|re-presented|repassed|re-passed|reconsidered|retransmitted|after reconsideration|after (?:its|the) return',s):stage='later'
 elif contains('reconsideration|reservations|returned|refer(?:red)? back',s) and not contains('or|either|return|refer',s):return
 else:stage='initial'
 if not contains('recei(?:pt|v(?:e|ed|ing|es))|present(?:ed|ation|ing|s)?|submit(?:s|ted)?|submission|delivered|delivery|transmitted|transmission|sent',s):return
 if contains(r'passage|passing|date of (?:its|the) publication|passed by|sent (?:back|to (?:the )?(?:speaker|assembly))',s):return
 if not contains('upon|from|of|after|following|on|as (?:soon|aforesaid)',tail) and not contains('upon|from|of|after|following|when|where|if',lead):return
 start='receipt'
 # only the verb governed by the modal, not "presented for [his] assent"
 gov=re.split(r'\b(?:'+mod+r')\b',s,maxsplit=1)
 if len(gov)<2:return
 if contains('shall (?:have been|be) (?:presented|submitted|sent|delivered)',s):return
 body=re.sub(r'for (?:(?:the|his|her|its) )?(?:assent|signature)','',gov[-1]);
 if not contains(r'assent(?:s|ed|ing)?|sign(?:ed|ing)?',body):return
 decline=contains('decline|withhold|refuse|withholding|reject|declares? that he',body)
 back=contains('refer|return|send|transmit|remit|referral',body)
 if decline or back:
  if not contains('or|either|neither|nor|whether',body):return
  action='respond'
 else: action='sign'
 late=contains('fail(?:s|ure)?|does not|not (?:so )?assent|has not|neither|deemed|taken to',s)
 if late and contains('and (?:if|where)|may',s):return
 elif late:mode='late'
 elif contains('shall|must',s) and not contains('may',s):mode='due'
 elif contains('may',s) and not contains('shall|must',s):mode='may'
 else:return
 return str(n),m[0][0].lower(),stage,actor,action,start,mode

def run(t):return [identify(t,m) for m in TAG.finditer(t)]
def sources():
 rows=json.load(open('source'));index=json.load(open('index'));d={r['id']:r['text'] for r in rows}
 return {k:d[i] for k,i,_ in index}
