from lists import *
def select(rows):
 s=collections.Counter();out=[];seen=set()
 for c,p,q,n,z in lists(rows,s):
  i,w=z[0];a=i.split('#')[0]
  if p!=c or q!=c or a in seen or not a.startswith('acts/'):continue
  if re.search(r'journalism|polytechnic|teacher|technical-vocational|ghana-investment-promotion|commission-small-arms|trust-fund|sports|university-cape-coast|health-professions|minerals-income|real-estate|survey#|trespass|investment|lands-commission|miscellaneous|public-conveyancing|loans|petroleum|national-identification|public-private|information-technology|wages|railways|local-governance|land-consolidation',i):continue
  if c=='gh' and n=='State Lands Act':
   if 'State Lands Act, 1962 (Act 125)' not in w or not re.search(r'(?i)\b(?:under|or) the State Lands Act',w):continue
  elif c=='gh' and n=='Anti-Money Laundering Act' and 'section 30 of the Anti-Money Laundering Act, 2008 (Act 749)' in w:pass
  elif c=='ke' and 'of the '+n+' (' in w and len(z)==3:pass
  else:continue
  seen.add(a);out.append([c,'list',z]);s[c,'screened']+=1
 print(s);return out
if __name__=='__main__':
 rows=list(map(json.loads,gzip.open('pool.gz')));json.dump(select(rows),open('listframe.json','w'))
