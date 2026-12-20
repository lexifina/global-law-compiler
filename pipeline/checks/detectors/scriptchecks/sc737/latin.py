import re,gzip,hashlib,json,collections,sys
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
letters='a-záéíóúüñ'
phrase=re.compile(r'(?<=['+letters+r'] )(['+letters+r']{1,24}(?: ['+letters+r']{1,24}){0,6})( {1,2})\1(?= ['+letters+r'])')
func={'es':set('y o de del a al por para con en la el las los que un una se su sus sin será serán como podrá no es este esta estos estas sobre'.split()),'en':set('a the an and or of for to by in at on it no as this that under shall be is are with any its may not from such all'.split())}
base=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
def matches(t,l):
 if l not in func or base.search(t):return
 for m in phrase.finditer(t):
  a,b=m.span();w=m[1].split();n=len(w)
  if n!=len(set(w)) or t.count(m[0])!=1 or not set(w)&func[l]:continue
  if min(a,len(t)-b)<6 or re.search(r'[|\t\f│¦‖#]|\S {3,}\S',t[max(0,a-80):b+80]):continue
  if n==1:
   if len(m[2])==1 and w[0] not in (['y','o'] if l=='es' else ['a']):continue
   if w[0] in ('that','as','como') or (w[0]=='a' and l=='es'):continue
   if re.search(r'(?i)\b(?:[b-z]|letras?|incisos?|apartados?|letters?|literal|numeral|clase|class|tipo|grade|category)\b.{0,48}$',t[max(0,a-60):a]) or re.match(r' [a-z]\b',t[b:]):continue
  elif w[0] not in func[l]:continue
  elif w[0] in ('and','or','y','o'):continue
  elif w[-1] in ('and','or','y','o') or w[0] in ('and','or','y','o') and n>2:continue
  yield a,b,n
if __name__=='__main__':
 hits=[];counts=collections.Counter()
 for line in gzip.open(sys.argv[1]):
  u,h,act,i,t=json.loads(line);l='en' if u=='ph' else 'es';counts[u]+=1
  for a,b,n in matches(t,l):hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(counts,len(hits),collections.Counter((x[0],x[-2]) for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(30));json.dump(hits,open('hits.json','w'))
