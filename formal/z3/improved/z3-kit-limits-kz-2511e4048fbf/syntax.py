"""KZ narrow graphic pattern controls. Not semantic alignment.
Pair groups by type and occurrence, never by numeral. Leave unmatched digits in place.
"""
import re,itertools as it,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
assert __debug__
# Longest productions first. Role tags local to each shape, not generic equivalences.
patterns=[
 ('day',r'@D (?P<m>июля|августа) @Y года',r'@Y жылғы @D (?P<m>шілдеден|тамыздағы)'),
 ('list2',r'подпунктах @S\) и @T\) пункта @P статьи @A',r'@A-бабы @P-тармағының @S\) және @T\) тармақшалар\w+'),
 ('list3-local',r'подпунктах @S\), @T\) и @U\) пункта @P настоящей статьи',r'@P-тармағының @S\), @T\) және @U\) тармақшалар\w+'),
 ('subpoint',r'подпункте @S\) пункта @P статьи @A',r'@A-бабы @P-тармағының @S\) тармақшас\w+'),
 ('points',r'пунктами @P и @Q статьи @A',r'@A-бабының @P және @Q-тармақтарында'),
 ('item',r'подпунктом @S\) статьи @A',r'@A-бабының @S\) тармақшас\w+'),
 ('point',r'пункт(?:а|ом) @P статьи @A',r'@A-бабы(?:ның)? @P-тармағы(?:нда|ның)')]
def rx(p):return re.compile(r'(?<!\w)'+re.sub(r'@([A-Z])',lambda m:'(?P<'+m[1]+'>[0-9]+)',p)+r'(?!\w)')
langs={'ru':[(name,rx(a)) for name,a,b in patterns],'kk':[(name,rx(b)) for name,a,b in patterns]}
def scan(raw,lang):
 s=raw.decode();index={};tokens=[];j=0;expected=[]
 for numeric,g in it.groupby(s,lambda c:'0'<=c<='9'):
  text=''.join(g);k=j+len(text)
  if numeric:expected.append((j,k))
  j=k
 def span(i,j):
  a,b=len(s[:i].encode()),len(s[:j].encode());return dict(start=a,end=b,sha=H(raw[a:b]))
 for i,j in expected:
  index[i,j]=len(tokens);tokens.append(dict(char=i,lexeme=s[i:j],**span(i,j)))
 assert [(z['start'],z['end']) for z in tokens]==[m.span() for m in re.finditer(b'[0-9]+',raw)]
 groups=[];taken=set()
 for name,reg in langs[lang]:
  for m in reg.finditer(s):
   roles={k:index[m.span(k)] for k in m.groupdict() if k!='m'}
   if taken.intersection(roles.values()):continue
   taken.update(roles.values());groups.append(dict(kind=name,roles=roles,**span(*m.span())))
 return dict(lang=lang,sha=H(raw),tokens=tokens,groups=sorted(groups,key=lambda g:g['start']))

def link(x,y):
 if len(x['tokens'])!=len(y['tokens']):return
 p=list(range(len(x['tokens'])))
 if len(x['groups'])!=len(y['groups']):return
 for u,v in zip(x['groups'],y['groups']):
  if u['kind']!=v['kind'] or u['roles'].keys()!=v['roles'].keys() or set(u['roles'].values())!=set(v['roles'].values()):return
  for role,i in u['roles'].items():p[v['roles'][role]]=i
 assert sorted(p)==list(range(len(p)));return p
