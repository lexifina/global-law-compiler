import re
D=re.compile(r'\b(precedente|successivo)\s+art(?:icolo|\.)\s*(\d+)\b(?![.\s]*[-/\d]|\s*(?:bis|ter|quater|del(?:l[aoe’\x27]|\s)|di\s))',re.I)
M=re.compile(r'\bart(?:icolo|\.)\s*(\d+)\s+(?:della\s+presente\s+legge|del\s+presente\s+(?:decreto|regolamento))\b(?!\s*[-]|\s+legislativo)(?=$|[.,;:)\s])',re.I)
def hits(t,n,nums):
 if re.search(r'[«»“”"]|sostituit|aggiunt|inserit|seguent[ei]\s*:',t,re.I):return
 for m in D.finditer(t):
  g=int(m[2]);prev=m[1].lower()=='precedente'
  if g>0 and ((g>=n) if prev else (g<=n)):yield 'direction',m[0],g
 for m in M.finditer(t):
  g=int(m[1]);maxn=max(nums)
  if g>maxn>=2 and len(nums)==maxn and min(nums)==1:yield 'missing',m[0],g
