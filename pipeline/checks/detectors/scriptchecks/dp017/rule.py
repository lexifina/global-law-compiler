import re
rx=re.compile(r'\bArticle (\d{1,3})(?:\s?\((\d{1,2})\))?(?:\([a-z]\))? of (?:the )?(?:Council |Commission (?:Implementing |Delegated )?)?(Regulation|Directive) (?:\((?:EEC|EC|EU)\) )?(No )?(\d{1,4})/(\d{1,4})(?:/(?:EC|EEC|EU))?\b(?!/|\s*of the Treaty)')
def refs(t):
 for m in rx.finditer(t):
  a,p,k,no,x,y=m.groups()
  if no:x,y=y,x
  if len(x)!=4:continue
  yield m.group(),f'3{x}{k[0] if k[0]=="R" else "L"}{int(y):04d}',int(a),int(p or 0)
def beyond(a,p,nums,t):
 if not nums or min(nums)!=1 or len(nums)!=max(nums):return
 if a>max(nums):return 'article',max(nums)
 if not t or p<2:return
 labels=[int(x) for x in re.findall(r'(?m)^\s*(\d{1,2})\.\s+',t)]
 if len(labels)>=2 and labels==list(range(1,len(labels)+1)) and p>len(labels):return 'paragraph',len(labels)
def precise(age,k,p,t):
 return (k=='paragraph' and 0<=age<=1 and not re.search(fr'\({p}\)|\b{p}\.\s|amendment|deleted|replaced',t,re.I))
