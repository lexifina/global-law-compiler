"""Independent surface lexing for number ranges. No semantic unit or inclusion defaults."""
import json,re,gzip,hashlib
from strong import rule,add,validate
start=r'(?:from|between|at least|more than|exceeding|not less than|not fewer than|over|not under|minimum(?: of)?|de|desde|entre|más de|a partir de|au moins|von|ab|mindestens|fra|da|dal|от|do|od|van|từ)'
link=r'(?:to|and|through|until|up to|not more than|not exceeding|less than|not above|at most|under|maximum(?: of)?|not over|au plus|à|au|et|a|al|y|hasta|hasta el|e|ed|o|até|en|bis(?: zu)?|und|tot|до|do|~|–|—|-|至|～|及)'
quant=r'(?<![\d.,])\d+(?:[ \xa0\u202f\u2009]\d{3})*(?!\d|[,.]\d)'
digits=re.compile(quant)
left=re.compile(r'(?<!\w)'+start+r'\s*$',re.I)
# arbitrary repeated surface symbol, parenthesized wording and inflection kept
right=re.compile(r'\s*(?P<name>[%‰€£$]|[^\W\d_]+\.?|[\(（][^()\d\n（）]{1,40}[\)）])?\s*(?:,?\s*(?:(?:but|and|or|nor|e|y|ma|et|mais|und|ou)\s+)?)?'+link+r'\s*$',re.I)
word=re.compile(r'\s*([%‰€£$]|[^\W\d_]+\.?|[\(（][^()\d\n（）]{1,40}[\)）])')
def lex(d):
 assert set(d)=={'key','text'};t=d['text'];assert hashlib.sha256(t.encode()).hexdigest()==d['key']
 p=rule(t,reader='read25',scope='surface numeral pairs');offset=[0]
 for x in t:offset.append(offset[-1]+len(x.encode()))
 def mark(i,j,k,**v):add(p,k,v,i,j,start_byte=offset[i],end_byte=offset[j])
 old=None
 for y in digits.finditer(t):
  c,f=y.span();n=int(''.join(y[0].split()));mark(c,f,'number',n=n)
  x=old;old=y
  if not x:continue
  a,b=x.span();l=left.search(t[max(0,a-30):a]);s=t[b:c];m=right.fullmatch(s);u=word.match(t,f)
  if m and ('\n'not in s) and len(s)<=68:
   lo=a-len(l[0]) if l else a;hi=u.end() if u else f
   mark(lo,hi,'band',ranges=[[a,b],[c,f]],pair=[int(''.join(x[0].split())),n],l=t[lo:a],via=s,r=t[f:hi],prefix=m['name'])
 validate(p);return p
if __name__=='__main__':
 r=[lex(json.loads(z))for z in gzip.open('src25.gz')];print(len(r),sum(len(x['fields'])for x in r));raw=b''.join((json.dumps(z,sort_keys=True,ensure_ascii=False)+'\n').encode()for z in r);print(hashlib.sha256(raw).hexdigest());open('read25.gz','xb').write(gzip.compress(raw,mtime=0))
