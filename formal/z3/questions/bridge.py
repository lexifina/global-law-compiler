"""Curated fact mode for trees, links, records or human tags. No guessing a missing tag.
A: source-oriented ordered spans, Unicode code points. B: independent rows of values and UTF8 byte slots.
"""
from route import T,text,identity,digest,canonical,joined,external
from logic import require,typecheck
from roles import cast,L,value
from words import plain
from witness import evidence,inspect,replay,full,day
import re,unicodedata as u,datetime as dt,hashlib

def sha(t):return hashlib.sha256(t.encode()).hexdigest()
def checkdoc(p):
 require(all(text(p[k]) for k in ('ref','lang','text')) and p['sha']==sha(p['text']),'unverified fragment')
 require(len(p['text'])<100000 and len(p['ref'])<=500 and len(p['lang'])<20)

def convert(h,t):
 raw=h['quote'];how=h['read']
 if how=='as-is':return raw
 if how=='number':
  require(t in ['int','nat','day','literal','index','sign','bit','id','rhs','key'] and re.fullmatch('[-−]?\\d+',raw))
  return str(int(raw.replace('−','-')))
 if how in ('after','before'):
  require(t=='int' and raw.isdecimal());return str(int(raw)+(1 if how=='after' else -1))
 if how in ('ordinal','following'):
  require(t=='day');return str(day(raw)+int(how=='following'))
 if how=='nonblank':return str(sum(1 for x in raw if not x.isspace()))
 if how=='marks':return ''.join(x for x in raw if x in '()')
 if how=='interpret':
  full(h['reason']);return h['as']
 raise ValueError('unsupported conversion')

def readback(k,rows,tagged,notes,world,narrow=False):
 head='Do eligibility classes differ in either direction' if k=='eligibility' else T[k]['question']
 if narrow:head='Do these extracts show the stated symptom under the assumptions below'
 return '\n'.join([head+'? Test the following narrower point only.',*tagged,plain(k,rows),
 'This needs: '+T[k]['requires']+'.',*notes,world,'No verdict outside this reading, case or evidence.'])

def tabs(k,docs,a,b):
 shape=cast(k,[[cell[1] for cell in row] for row in b['grid']]);out=[];refs=[];tagged=[]
 # Flatten first witness by roles, not by dict iteration or by width guessed from the second.
 require(len(a['groups'])==len(shape),'group count mismatch')
 for g,types,row in zip(a['groups'],shape,b['grid'],strict=True):
  vals=[];anchors=[];phrases=[]
  for h,(r,t),cell in zip(g,types,row,strict=True):
   role,v,j,x,y=cell;i,start,end=h['at'];q=h['quote']
   require(role==h['role']==r and type(j)==type(i)==int and 0<=i==j<len(docs),'role or source mismatch')
   s=docs[i]['text'];z=s.encode();require(all(type(o)==int for o in (start,end,x,y)))
   require(0<=start<end<=len(s) and text(q) and q==s[start:end] and len(q)<=1000,'quote mismatch')
   require(0<=x<y<=len(z) and z[x:y].decode()==q and x==len(s[:start].encode()),'different anchors')
   if h['read']=='nonblank':require(k=='body' and q==s)
   if h['read']=='marks':require(k=='brackets' and q==s)
   if h['read'] in ('after','before'):require((h['read'],r) in [('after','lower'),('before','upper')])
   if h['read']=='following':require(r=='nextday')
   w=value(t,convert(h,t));require(w==v,'translation differs at '+r)
   anchors.append(i);vals.append(w);msg='extract '+str(i+1)+' «'+q+'» gives '+r+' '+w
   if h['read']=='interpret':msg+=' because '+h['reason']
   elif h['read']!='as-is':msg+=' ('+h['read']+')'
   phrases.append(msg)
  tagged.append('; '.join(phrases)+'.');out.append(vals);refs.append(anchors)
 cast(k,out);return out,refs,tagged

def controls(k):
 from fast import solve,replay as other
 from test_rules import fixture
 fixes={('ended',False):[['10'],['5','20']],('extension',False):[['7'],['7']],('sunset',False):[['7'],['7']],('totals',False):[['100'],['60','40']]}
 out=[];op=T[k]['op']
 for signal in (False,True):
  rows=fixes.get((k,signal),fixture(k,signal)['rows'])
  if k in ('eu_date','treaty_date','record_date') and not signal:rows=[['2000-01-01']]*2
  if k=='figures' and not signal:rows=[['10']]*2
  if k=='omission' and not signal:rows=[['may','not'],['may','not']]
  if k=='precedence' and not signal:rows=[['1','1','2','-1']]
  cast(k,rows);a=typecheck(op,rows);require(solve(op,a)==other(op,a,sum(map(len,rows)))==signal,'canary failed')
  out.append(rows)
 require(out[0]!=out[1]);return out

def grounded(d):
 require(len(canonical(d))<900000,'too large');k=d['type'];r=T[k];require(r['op'] not in external and k in L)
 require(text(d['source']) and text(d['id']));docs=d['docs'];n=len(docs);require(type(docs)==list and 1<=n<=500)
 for p in docs:checkdoc(p)
 a,b=d['annotation'],d['transcript']
 require(identity(a['by'])!=identity(b['by']),'independent transcription needed')
 require(a['open']==b['open']==[],'interpretation not ready')
 require(a['record']==b['record']==digest(docs) and a['task']==b['task']==k,'evidence/task mismatch')
 require(a['scope']==b['scope']==r['requires'],'confirm exact assumptions')
 require(a['units']==b['units'] and text(a['units']),'units differ')
 notes=['Measure: '+a['units']+'.']
 for name,binder in [('First',a),('Second',b)]:
  notes.append(name+' grounds: '+evidence(binder['basis'],n))
 rows,refs,phrases=tabs(k,docs,a,b)
 distinct={'dup','skip','repeat','omit','absent','sets','subset','ne','clash','gt','sum','limit','floor','capacity','neither','both','weekday','overlap','empty'}
 if r['op'] in distinct:
  markers=[tuple(item['at']) for g in a['groups'] for item in g]
  if r['op'] in ('overlap','empty'):
   markers=list(zip(markers[::2],markers[1::2]))
  require(len(set(markers))==len(markers),'circular comparison at the very same words')
 for binder in (a,b):require(set(x for anchor in refs for x in anchor)<=set(binder['basis']['refs']),'grounds do not cover both sides')
 if k in joined:
  if k=='precedence':refs=[refs[0][i:i+2] for i in range(0,len(refs[0]),2)]
  story=inspect(k,a['world'],n,refs);replay(a['world'],b['trace'],n)
 else:
  require('world' not in a and 'trace' not in b);story=''
 card=dict(sources=[p['ref']+' ('+p['lang']+')' for p in docs],texts=[p['text'] for p in docs],readback=readback(k,rows,phrases,notes,story,d.get('title')=='narrow'))
 return dict(type=k,id=d['id'],source=d['source'],purpose='reading',profile='grounded',extractor=a['by'],second_by=b['by'],rows=rows,
   second=[[c[1] for c in cells] for cells in b['grid']],quotes=card['texts'],evidence=d,reader_card=card,receipt=digest(card),scope=r['requires'],controls=controls(k))
