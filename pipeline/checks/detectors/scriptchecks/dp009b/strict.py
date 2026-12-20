import families as F
import re
def detect(i,t,a,b,title,v,w):
 if not re.fullmatch(r'.+#art:\d+',i) or t.count(w)!=1 or a==b:return
 if 'entry into force of '+w not in t:return
 z=F.title(title);m=F.name.fullmatch(w)
 if not z or not m or not m[1].startswith('Decision of the EEA Joint Committee No '):return
 if ('date',w,b) not in F.compare(t,a,None,{z[0]:{b:z[1]}},{}):return
 header=F.name.match(F.clean(title))[0]
 hits=list(re.finditer(r'\s+'.join(map(re.escape,header.split()))+r'\b',v,re.I))
 if F.clean(v).casefold().count(header.casefold())!=1 or len(hits)!=1 or hits[0].start()>180:return
 prefix=v[:hits[0].start()];oj=re.findall(r'\b\d{1,2}\.\d{1,2}\.\d{4}\b',prefix)
 if len(oj)!=1 or 'Official Journal' not in prefix:return
 try:d=F.dt.datetime.strptime(oj[0],'%d.%m.%Y').date()
 except ValueError:return
 if d==F.date(m[2]):return
 return hits[0][0]
