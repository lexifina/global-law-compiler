import json,sys,re,collections,gzip
word='[a-zäöå]{1,35}'
pat=re.compile(r'(?<![\w-])('+word+'(?: '+word+r'){1,5}) {1,2}\1(?![\w-])',re.I)
triple=re.compile(r'(?!)')
def scan(t):
 for m in pat.finditer(t):
  a,b=m.span();q=m[1].lower().split();s=set(q)
  if len(q)!=len(s) or t.count(m[0])!=1 or len(m[1])<6:continue
  if re.search(r'[|\t#¦]| {3}|\d\)|§',t[max(a-25,0):b+25]):continue
  if m[1][1:]!=m[1][1:].lower() or set('ja tai sekä että taikka kuin vai'.split())&s:continue
  if not (s&set('on ei saa tulee voidaan pitää ovat olla tulee oltava tai antaa voi saa eivät jos kun siten tämä sen tai tätä lain nojalla mukaan tarkoitettu edellä tässä siitä toimintaa jota joka jonka myös lisäksi vuoksi saa taikka säädetään koskevat jollei'.split()) or len(s)>=3):continue
  if s&set("eikä tai muuttamisesta kumoamisesta voimaantulosta annetun ja myöskään mukaan".split()):continue
  if min(a,len(t)-b)<7 or not re.match(" [a-zäöå]",t[b:]):continue
  if not (s&set("on ei saa tulee voidaan pitää ovat olla oltava antaa voi eivät jos kun siten tämä tämän tätä sen tässä tarkoitettu tarkoitetun tarkoitettua edellä myös nojalla säädetään jollei".split())):continue
  yield a,b,len(s)
if __name__=='__main__':
 hits=[];total=0
 for line in gzip.GzipFile(fileobj=sys.stdin.buffer):
  total+=1;u,h,a,i,t=json.loads(line)
  for l,r,n in scan(t):hits.append([u,h,a,i,__import__("hashlib").sha256(t.encode()).hexdigest(),l,r,n,t[l:r]])
 print(total,collections.Counter((x[0],x[-2]) for x in hits));json.dump(hits,open('hits.json','w'))
