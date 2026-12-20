from match import scan,ref,json,gzip,collections,re

def detect(a,rows):
 by=dict(rows);groups=collections.defaultdict(list)
 for p,w,k,desc,o,s,diff in scan(a,rows):
  if not diff or desc in s or s in desc or p.split('#')[-1] in (k,o):continue
  if not all(z[4:].isdigit() for z in [k,o]):continue
  t=by[p]
  if t.count(w)!=1 or re.search(r'(?i)\b(amend\w*|insert|omit\w*|transitional|substitut\w*|previously|earlier|former|modified|as if)\b',t):continue
  groups[p].append((t.index(w),w,k,o))
 for p,g in groups.items():
  for (i,w,k,o),(j,v,l,h) in zip(g,g[1:]):
   if k[:4]!=l[:4] or not re.fullmatch(r' (?:or|and) ',by[p][i+len(w):j]):continue
   n,m,x,y=[int(z[4:]) for z in (k,l,o,h)]
   if m==n+1 and y==x+1 and abs(n-x)==1:
    yield [p,by[p][i:j+len(v)],[a+'#'+z for z in [k,l,o,h]]]
if __name__=='__main__':
 out=[]
 for u in ['gb-uksi','gb-lex-uksi']:
  rows=collections.defaultdict(list)
  for line in gzip.open('internal-'+u+'.gz'):
   k,title,url,file,p,t=json.loads(line);rows[k].append((p,t))
  for a,b in rows.items():out.extend([u,*r] for r in detect(a,b))
 print('clusters',len(out));json.dump(out,open('clusters.json','w'))
