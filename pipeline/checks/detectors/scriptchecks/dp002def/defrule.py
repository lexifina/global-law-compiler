from defblock import *
ordinals='first second third fourth fifth sixth seventh eighth ninth tenth'.split()
def detect(t):
 if not t.startswith('In this Order:') or re.search('(?i)in relation to|except where|substitute\b|in this (?:part|paragraph)|for the purposes of',t):return
 for x,y in adjacent(t):
  k=x[1].split(' ',2)
  if len(k)!=3 or k[0]!='the' or k[1] not in ordinals[:-2]:continue
  r=ordinals.index(k[1]);terms=[z[1] for z in pat.finditer(t)]
  labels=['the '+o+' '+k[2] for o in ordinals]
  actual=[v for v in terms if v in labels]
  if len(actual)<r+3 or actual!=labels[:r+1]+labels[r:r+1]+labels[r+2:len(actual)]:continue
  if not re.fullmatch('(?:the )?(?:entry slip road|(?:north|south|east|west)bound carriageway).*',x[2]):continue
  j=[re.search(r'Junction (\d+)$',z[2]) for z in (x,y)]
  if not ((all(j) and j[0][1]!=j[1][1]) or any(x[2].startswith('the '+a+'bound carriageway') and y[2].startswith('the '+b+'bound carriageway') for a,b in [('north','south'),('south','north'),('east','west'),('west','east')])):continue
  yield t[x.start():y.end()]
if __name__=='__main__':
 hits=[]
 for u in ['gb-uksi','gb-lex-uksi']:
  for l in gzip.open('defproj-'+u+'.gz'):
   a,title,url,file,i,t=json.loads(l)
   for w in detect(t):hits.append([u,i,w])
 print(json.dumps(sorted(hits)))
