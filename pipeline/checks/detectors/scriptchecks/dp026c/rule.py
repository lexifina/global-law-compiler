import re
ref=re.compile(r'(?i)\bart[íi]culo\s+(\d{1,3})[°º]?\s+de\s+la\s+ley\s+(?:(?:n[.º°o\s]*)?(27972|27867)\b|orgánica\s+de\s+(municipalidades|gobiernos regionales)\b)')
def tokens(s):return re.findall(r'\w+',s.casefold())
def hits(s,a,corpus):
 for m in ref.finditer(s):
  law=m[2] or ('27972' if m[3].lower()=='municipalidades' else '27867');i=int(m[1]);tail=s[m.end():m.end()+500]
  if a!=law or i not in corpus or re.search(r'(?i)\bart[íil]culo|\bley\s+(?:n|\d)|inciso\s+\d',tail):continue
  if not re.search(r'(?i)de conformidad con el\s*$',s[:m.start()]):continue
  tok=tokens(tail)[:32]
  if len(tok)<32:continue
  same=[j for j,z in corpus.items() if ' '+' '.join(tok)+' ' in ' '+' '.join(tokens(z))+' ']
  if len(same)!=1 or same[0]==i:continue
  j=same[0];lines=corpus[j].split('\n',1)
  if len(lines)!=2 or tokens(lines[1])[:32]!=tok:continue
  yield i,j,m[0]
