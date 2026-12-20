import json,re,gzip,sys
def detect(a,t):
 typ='subsection' if a.startswith('acts/') else 'subregulation'
 marks=list(re.finditer(r'(?m)^\((\d+)\)\s+',t)); nums=[int(m[1]) for m in marks]
 if nums!=list(range(1,len(nums)+1)) or re.search('(?i)illustration|hereby amended',t):return
 for k,m in enumerate(marks):
  s=t[m.start():marks[k+1].start() if k+1<len(nums) else None].strip()
  for r in re.finditer(r'(?i)\b'+typ.replace('sub','sub-?')+r'\s*\('+str(k+1)+r'\)',s):
   if re.match(r'(?i)\s*(?:of\b|\(|above\b|below\b)',s[r.end():]):continue
   lead=s[:r.start()];q=re.search(r'(?i)\b(report|application|registers?|notice|standard|records?|powers?) (?:submitted |maintained |issued |specified |referred to )?(?:under|in|by) $',lead)
   if re.fullmatch(r'(?i)\(\d+\)\s+(?:subject to|despite|notwithstanding) ',lead):prev=t[:m.start()]
   elif k and q:
    prev=t[marks[k-1].start():m.start()];
    if q[1].lower().rstrip('s') not in prev.lower():continue
   else:continue
   return (prev[-210:]+s[:r.end()+85]).strip() if prev else s[:r.end()+130].strip()
if __name__=='__main__':
 out=[]
 for cc,a,i,t,d in map(json.loads,gzip.open('pool.gz')):
  if not re.search(r'#sec:\d+$',i):continue
  w=detect(a,t)
  if w and t.count(w)==1:out.append([cc,'cycle',[[i,w]]])
 print(json.dumps(out))
