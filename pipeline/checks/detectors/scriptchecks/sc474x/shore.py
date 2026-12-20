import re,json,gzip,sys,hashlib,collections
sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
lang=dict(nl='nl',dk='da',se='sv')
lex={'nl':'de het artikel een wordt moet kan dient worden is en of met als tweede binnen van','sv':'på inom enligt inte gäller har ger mellan särskilt markerad sidan punkt östra och ska får eller till','da':'og eller skal kan ikke må til efter med efter som der for ved om er stk at være har af den det i henhold inden'}
pat=re.compile(r'(?<!\w)('+'|'.join(sorted({s for v in lex.values() for s in v.split() if len(s)>1}))+r')[ \t\u00a0]{1,3}\1(?![\w-])',re.I)
def matches(t,l):
 for m in pat.finditer(t):
  a,b=m.span();w=m[1].lower();h=t[max(0,a-48):a];r=t[b:b+48]
  if w not in lex[l].split() or t.count(m[0])!=1 or m[0].split()[1]!=w:continue
  if re.search(r'[|\t#¦]| {3}|\b(?:litra|klasse|bilag|del|grupp|bokstav|kategori|afsnit|onderdeel|groep)\b',t[max(0,a-28):b+24],re.I):continue
  if not re.match(' [a-zåäöæø]{2}',r) or (h and not re.search('[a-zåäöæø§,.] $',h)):continue
  if not h and not m[1].istitle():continue
  if l=='nl':
   if w in ('het','de','een'):
    if not re.search(r'\b(?:bij|van|tot|aan|via|overeenkomstig|op|in|met|door|voor|uit|naar) $',h):continue
   elif w=='van':
    if not re.match(' (het|de|een) ',r):continue
   elif w=='als' and not r.startswith(' volgt'):continue
  if l=='da' and w not in 'og eller skal kan ikke må er være har inden'.split():continue
  if l=='sv' and w=='till':continue
  yield a,b,100 if w in 'skal og eller och en de het wordt artikel gäller ska'.split() else 90
if __name__=='__main__':
 hits=[];freq=collections.Counter();tot=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,r,i,t=json.loads(line);l=lang[u[:2]];tot[l]+=1
  for m in pat.finditer(t):freq[l,m[1].lower()]+=1
  for a,b,n in matches(t,l):hits.append([u,h,r,i,sha(t),a,b,n,t[a:b]])
 print(tot,freq,collections.Counter(x[0][:2] for x in hits));json.dump(hits,open('hits.json','w'))
