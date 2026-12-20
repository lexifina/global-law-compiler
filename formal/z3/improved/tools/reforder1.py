"""Mechanical bilingual citation diagnostics.
No legal inference. No input labels. Capture groups specify named role, NOT value.
"""
import re,hashlib
H=lambda x:hashlib.sha256(x).hexdigest()
patterns={
 'en':rb'(?<![a-zA-Z])paragraphs (?P<first>[0-9]+) and (?P<second>[0-9]+) of Article (?P<article>[0-9]+)(?![0-9a-zA-Z])',
 'ga':rb'(?<![a-zA-Z])Airteagal (?P<article>[0-9]+)\((?P<first>[0-9]+)\) agus \((?P<second>[0-9]+)\)'}
roles=('article','first','second')
def scan(raw,lang):
 def span(m,key=0):
  a,b=m.span(key);return dict(start=a,end=b,sha=H(raw[a:b]))
 nums=[dict(**span(m),char=len(raw[:m.start()].decode()),value=int(m[0])) for m in re.finditer(rb'[0-9]+',raw)]
 index={n['start']:i for i,n in enumerate(nums)}
 groups=[]
 for m in re.finditer(patterns[lang],raw):
  group={k:index[m.start(k)] for k in roles}
  assert all(nums[group[k]]['end']==m.end(k) for k in roles)
  groups.append(dict(**span(m),positions=group))
 return dict(sha=H(raw),nums=nums,groups=groups)

def pair(a,b):
 # Only pair a unique match on each side. Keep ranks as a baseline, never fallback to equality.
 if not len(a['groups'])==len(b['groups'])==1:return None
 def cell(doc,k):
  i=doc['groups'][0]['positions'][k];return [i,doc['nums'][i]['value']]
 return {k:[cell(a,k),cell(b,k)] for k in roles}

def diff(p):
 if p is None:return None
 return [k for k,(a,b) in p.items() if a[1]!=b[1]]

def evidence(x,y,i,j):
 # Longest common subsequence using exact digits. Is the selected edge necessary,
 # optional or impossible at the optimum? Also try withholding BOTH selected values,
 # treating them as a single novel symbol: never imply a match from repeated digits.
 def dp(a,b):
  t=[[0]*(len(b)+1) for _ in range(len(a)+1)]
  for h,v in enumerate(a):
   for k,w in enumerate(b):t[h+1][k+1]=max(t[h+1][k],t[h][k+1],t[h][k]+(v==w))
  return t
 t=dp(x,y);r=dp(x[::-1],y[::-1]);n,m=len(x),len(y)
 # Split the chain either before/after the excluded row or at a replacement edge in row i.
 best=max(t[i][k]+r[n-i-1][m-k] for k in range(m+1))
 def via(k):return t[i][k]+1+r[n-i-1][m-k-1]
 others={k:via(k) for k in range(m) if x[i]==y[k] and k!=j}
 without=max([best]+list(others.values()));opt=t[n][m]
 assert opt==max(without,via(j) if x[i]==y[j] else -1)
 return dict(opt=opt,without=without,via=via(j) if x[i]==y[j] else None,masked_via=via(j),
  alternatives=[k for k,w in others.items() if w==opt],skip=best==opt)
