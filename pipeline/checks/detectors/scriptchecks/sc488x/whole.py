import re,collections,json,gzip
DATE=r'\d{1,2}\.\s+[A-ZÄÖÜ][a-zäöü]+\s+\d{4}'
NAME=r'[A-ZÄÖÜ][\w-]*(?:gesetz|Gesetz|ordnung|Ordnung|beschluss|Reglement|reglement|Anordnung)(?:es|s)?'
NAME='(?:'+NAME+r'|Gesetz(?:es)?|Reglement(?:s)?|Anordnung)'
BG=r'BGBl\.\s*(?:I+\.?\s*)?Nr\.\s*\d+\s*/\s*\d{4}'
OUT=r'(?:außer|ausser) Kraft|(?:wird|werden) aufgehoben'
end=re.compile(r'(?:[Tt]rit[t]|[Tt]reten) (?:das|die|der) (?P<n>'+NAME+r')\b(?P<tail>[^§]{0,440}?) (?:außer|ausser) Kraft|(?:Das|Die|Der|das|die|der) (?P<m>'+NAME+r')\b(?P<rest>[^§]{0,420}?) (?:tritt [^§]{0,65}?(?:außer|ausser) Kraft|wird aufgehoben)')
ref=re.compile(r'(?P<name>'+NAME+r')\s+vom\s+(?P<date>'+DATE+r')|(?P<gaz>'+BG+')')
def norm(s):return ' '.join(s.split())
def ids(c,t):
 for r in ref.finditer(t):
  if r['gaz']:
   if c=='at':yield re.sub(r'[.\s]','',r[0]),r
  elif c!='at' or not re.search(BG,t[r.end():r.end()+200]):
   k=re.sub('gesetzes$|Gesetzes$',lambda m:m[0][:-2],r['name'])
   yield k.removesuffix('s')+' '+r['date'],r
def repeal(c,t):
 for m in end.finditer(t):
  s=m[0];body=m['tail'] or m['rest'] or ''
  if re.search(r'\.(?: |$)(?:\(|Das |Die |Der |Dieses )|[Vv]orschriften|\b(nicht|soweit|Absatz|Artikel|Teil)\b',body.replace('Nr. ','Nr ')):continue
  for k,r in ids(c,s):
   if r['gaz'] and re.search(r'Fassung|geändert|Novelle',s[:r.start()]):break
   if r['gaz'] or r['name']==(m['n'] or m['m']):yield k,s
   break
import hashlib
def H(b):return hashlib.sha256(b).hexdigest()
def host(c,k,s,t):
 for key,r in ids(c,t):
  if key!=k:continue
  left=t[max(0,r.start()-130):r.start()];right=t[r.end():]
  if c=='at':
   name=re.match(r'(?:[Tt]ritt das|Das) (\w+gesetz)\b',s)
   if not name:continue
   m=re.search(r'(?:nach|gemäß) § \d+[a-z]? '+name[1]+r'(?: \d{4})?, $',left)
   if m and not right.startswith((' in der Fassung',' tritt',' wird')):yield m[0]+r[0]
  else:
   if not re.search(r'(?:nach(?: dem)?|gemäss|gemäß|Ziele des|(?:Artikel|Art\.) \d+[a-z]? des) $',left):continue
   ext=''
   if r['name'] in ('Gesetz','Gesetzes','Bundesgesetz','Bundesgesetzes'):
    match=re.search(r'\d{4}( über [^§.]{8,160}) wird aufgehoben$',s)
    if not match or not right.startswith(match[1]):continue
    ext=match[1]
   if not re.match(r'(?:$|[ .,;:)])',right[len(ext):]):continue
   yield r[0]+ext

def scan():
 stat=collections.Counter();ends=collections.defaultdict(list);pairs=[]
 for i in range(2):
  for line in gzip.open('data.gz'):
   c,a,p,b,l,t,lev,u,title,m=json.loads(line);z=dict(cc=c,act=a,prov=p,file=b,level=lev,url=u,commit=m,ph=H(t.encode()))
   if not i:
    stat[c,'pool']+=1
    for k,s in repeal(c,norm(t)):
     stat[c,'end']+=1
     if s in t:ends[c,k].append(dict(z,w=s))
   else:
    for k,r in ids(c,norm(t)):
     stat[c,'cite']+=1
     for e in ends.get((c,k),[]):
      if e['act']==a:continue
      stat[c,'external']+=1
      for w in host(c,k,e['w'],t):
       if t.count(w)==1 and len(ends[c,k])==1:
        pairs.append(dict(host=dict(z,w=w),end=e,target=k));stat[c,'candidate']+=1
 print(stat);print([(x['host']['prov'],x['end']['prov'],x['host']['url'][:55]) for x in pairs]);json.dump(pairs,open('cand.json','w'))
if __name__=='__main__':scan()
