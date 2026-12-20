import re,json,gzip,hashlib,collections
H=lambda b:hashlib.sha256(b).hexdigest()
label=r'\b(?:art[ií]culo|art\.?|sec(?:tion)?\.?)\s*([1-9]\d{0,3})(?!\w|\s*-\s*[A-Za-z]\b)'
pat=re.compile(label+r'[º°.]?\s+(?:(?:of|de|del)\b.{0,170}?)?(?:is (?:hereby )?(?:further )?amended to read as follows|quedar[áa](?: as[ií])?|en los siguientes t[eé]rminos|con el siguiente texto|de la siguiente manera|como sigue)\s*[:.]?\s*[“"«‘\'_* ]*'+label,re.I|re.S)
def pairs(t):
 for m in pat.finditer(t):
  if re.search(r'(?i)\b(?:art[ií]culo|section|sec\.|art\.|inciso|par[aá]grafo|numeral|literal|renumber|reorganiz|redesignat)',t[m.end(1):m.start(2)].rstrip(' .\n\t').rsplit(None,1)[0]):continue
  yield m[1],m[2],m[0]
def signals(t):
 for a,b,w in pairs(t):
  if a==b or not re.search(r'(?i)\b(?:ley|republic act|executive order|presidential decree)\b',w):continue
  pre=t[:t.index(w)].strip()
  if not re.fullmatch(r'(?is)(?:sec(?:tion)?\.?\s*\d+\s*\.)?\s*(?:modif[ií](?:case|quese)\s+)?(?:el\s*)?',pre):continue
  if re.search(r'(?i)%|\bx x x\b|\b(?:por el|modificad|amending|artículos|sections|supreme|amended by)',t[:len(pre)+len(w)+14]):continue
  if a.startswith(b) and len(a)>len(b):continue
  yield a+'>'+b,w
def scan():
 stats=collections.Counter();out=[];multi=collections.Counter()
 for line in gzip.open('pool.gz'):
  c,a,i,b,y,u,k,title,commit,_,t=json.loads(line);stats[c]+=1
  for old,new,w in pairs(t):
   stats[c,old==new]+=1
   if old!=new:multi[c,a]+=1
  for target,w in signals(t):out.append(dict(host=dict(cc=c,act=a,prov=i,file=b,url=u,level=k,commit=commit,ph=H(t.encode()),w=w),target=target))
 out=[x for x in out if multi[x['host']['cc'],x['host']['act']]==1];print(stats);print([(x['host']['prov'],x['target']) for x in out]);return out
if __name__=='__main__':json.dump(scan(),open('cand.json','w'))
