import re,gzip,json,hashlib,collections
H=lambda b:hashlib.sha256(b).hexdigest()
# Only unconditional whole-Act repeals with a distinctive bare title or chapter.
end=re.compile(r'^(?:\(1\) )?The ((?:[A-Z][a-z]+ ){1,6}(?:\([A-Z][a-z]+ and [A-Z][a-z]+\) )?Act)( \(Cap\. \d+[A-Z]?\))? is (?:hereby )?repealed\.')
veto=re.compile(r'repeal|transition|prior to|before the commencement|formerly|amend|revoked|audit|rating|development fund|finance|accounts|historic|saving provisions|subsisting|cited as|notwithstanding',re.I)
def scan(rows):
 refs=collections.defaultdict(list);out=[]
 for c,a,i,t,_ in rows:
  if i and a.startswith('acts/') and (m:=end.match(t)) and not veto.search(a):refs[c,m[1]].append((i,m[0],m[2]))
 for c,a,i,t,_ in rows:
  if not a.startswith('acts/') or not i or veto.search(a+' '+t):continue
  for (cc,name),matches in refs.items():
   if c!=cc or len(matches)!=1 or t.count(name)!=1:continue
   j,w,ch=matches[0];m=re.search(r'\bthe '+re.escape(name)+r'( \(Cap\. \d+[A-Z]?\))(?=[.,; )]|$)',t,re.I)
   if m and (not ch or ch==m[1]) and not j.startswith(a+'#') and re.search(r'\b(shall|under|conferred|provisions|section|accordance)\b',t,re.I):out.append([c,'chapter',i,j,m[0][4:],w])
 return sorted(out),len(refs)
if __name__=='__main__':
 rows=list(map(json.loads,gzip.open('pool.gz')));hits,n=scan(rows);print(n,len(hits),[x[2] for x in hits]);b=json.dumps(hits).encode();open('hits.json','wb').write(b);print(H(b))
