import re,hashlib,gzip,json,collections as C
patterns={
'es':(r'(?:queda derogada la|se deroga la|queda derogado el|se deroga el)',r'artículo [0-9]+(?:\.\d+)* de (?:la|el)|artículo [0-9]+(?:\.\d+)* del',r'(?:Ley(?: Orgánica)?|Real Decreto(?: Legislativo|-ley)?) \d+/\d{4}, de \d{1,2} de [a-záéíóú]+'),
'pt':(r'(?:é revogad[ao] [ao]|fica revogad[ao] [ao]|revoga-se [ao])',r'artigo \d+\.º d[ao]',r'(?:Lei|Decreto-Lei|Portaria) n\.?º \d+/\d{2}(?:\d{2})?, de \d{1,2} de \w+'),
'it':(r"(?:(?:è|e') abrogat[oa] (?:la|il)|(?:la|il))",r'articolo \d+(?:, comma \d+,)? del(?:la)?',r'(?:legge|decreto legislativo|decreto del Presidente della Repubblica) \d{1,2} \w+ \d{4}, n\. \d+')}
bad=r'sin perjuicio de lo anteriormente|vigencia|vigente|refundid|añade|siguiente redacción|Queda|texto anterior|salvo|excepto|exceto|modific|introduc|sostitu|sustitu|altera|transit|anterior|vigente a|entrada en vigor|entrata in vigore|entrada em vigor|redacci|redaç|revo[gc]|deroga|abroga|históri|previgent|precedent|restano|continua|mantém|«|»|“|”|\"|\(\(|\)\)'
def detect(c,t,p):
 r,h,n=patterns[c]
 if c=='es':h+=r'|(?:en|por|de|según|con|a) la|(?:en|por|según|con) el|del|al'
 for m in re.finditer(r'(?<!\w)(?P<mode>'+r+'|'+h+r') (?P<target>'+n+r')(?![\w/-])',t,re.I):
  name=m['target'].lower();y=int(re.search(r'\b\d{4}\b' if c=='it' else r'/(\d+)',name)[0].strip('/'));y+=1900 if y<100 else 0
  if re.fullmatch(h,m['mode'],re.I):
   left=t[:m.start()];right=t[m.end():]
   ctx=re.split(r'\.\s+(?=[A-ZÁÉ])|\n',left)[-1]+re.split(r'\.\s+(?=[A-ZÁÉ])|\n',right)[0]
   if re.search(bad,ctx,re.I) or re.search(r'«|»|\(\(|\)\)|Ref\. BOE',t[:m.start()][-120:],re.I):continue
   if not re.search(r'previst|dispost|dispuest|effetti|efeitos|efectos|termini|términos|termos|conforme|establecid|indicad|indicati|riferimento|nos casos|refere|regulad|sensi|requisit|aplica|acuerdo|procedimiento|dispone|establece|regula|sujeta|normas|régimen|disposiciones|obligaciones|cumplimiento|definid|exigid|criterios|condiciones|señalad|contenido|recogid|determinad|con arreglo|amparo|conformidad|disposi[ct]|remite|refiere|referid|sancion|virtud|se regir|regirá|rigen|exige|contempla|contemplad',re.split(r"\.\s+(?=[A-ZÁÉ])|\n",left)[-1][-110:],re.I):continue
   role='host';end=m.end()
  else:
   if not re.search(r'(?:^|[.:;\n])\s*(?:\d+[.)]?(?: [-—])?\s*)?$',t[:m.start()]):continue
   tail=t[m.end():]
   if c=='es':
    if '#disp-derogatoria' not in p:continue
    if re.search(r'except|salvo|parcial|mantiene|subsist|vigencia|en cuanto|sin perjuicio|no obstante|seguirá|hasta |únicamente|apartado|artículo|Ref\. BOE',t,re.I):continue
    follow=re.match(r'(?:, [^.;\n]{5,500})?\.(?=\s|$)',tail,re.I)
   else:follow=re.match(r"(?:,? (?:è|e') abrogat[ao])?\.(?=\s|$)",tail,re.I)
   if not follow or (m['mode'].lower() in ('il','la'))!=('abrogat' in follow[0].lower()):continue
   role='end';end=m.end()+len(follow[0])
  yield role,name,y,t[m.start():end]
def sha(b):return hashlib.sha256(b).hexdigest()
if __name__=='__main__':
 D=C.defaultdict(list);s=C.Counter();hits={};complete=False
 for line in gzip.open('frame.gz'):
  row=json.loads(line)
  if not row:complete=True;break
  c,a,p,file,y,u,commit,t=row;s[c]+=1
  for role,name,year,w in detect(c,t,p):
   if year>=y or year<1900 or t.count(w)!=1 or (role=='host' and '#art:' not in p):continue
   s[c,role]+=1;D[c,name,year,role].append(dict(cc=c,act=a,prov=p,file=file,y=y,url=u,commit=commit,ph=sha(t.encode()),w=w))
 assert complete
 for (c,n,y,r),hosts in sorted(D.items()):
  if r!='host':continue
  ends=D.get((c,n,y,'end'),[])
  if len(ends)!=1:continue
  e=ends[0]
  for h in hosts:
   if h['act']==e['act'] or h['y']==e['y']:continue
   key='domref:'+sha('|'.join([c,h['act'],h['prov'],n]).encode())[:32]
   hits[key]=dict(key=key,host=h,end=e,target=n)
 print(s,C.Counter((x['host']['cc'],x['host']['y']>x['end']['y']) for x in hits.values()))
 with open('hits','w') as f:
  for k in sorted(hits):print(json.dumps(hits[k]),file=f)
