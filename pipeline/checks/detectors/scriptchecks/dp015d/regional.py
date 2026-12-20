from refine import *
def norm(s):return s.lower().replace('illes balears','islas baleares').split('.')[0].split(' y cuantas disposiciones')[0].split(', así como las disposiciones')[0].split(', y las normas')[0].strip(' ,')
def qualify(rr,j,k):
 if re.search(r'\b(?:salvo|excepto|únicamente|parcialmente|sin perjuicio|a excepción|en cuanto|en lo que)\b',rr,re.I):return
 for key,r in more(rr,True):
  if k!=key or not r.lower().startswith(('se deroga ','queda derogada ','queda derogado ')):continue
  rest=rr.split(r,1)[1].split('.')[0];title=norm(rest)
  if len(title)<12:continue
  for b,w in more(j,False):
   if b!=k:continue
   z=norm(j.split(w,1)[1]);
   if not (z==title or z.startswith(title+',') or z.startswith(title+' ')):continue
   if j.count(w)==rr.count(r)==1:return w,r
