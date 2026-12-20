import gzip,logic,json,sys
by={}
for row in gzip.open('../types-cross/panel.jsonl.gz'):
 d=json.loads(row);by[d['part'],d['act'],d['prov']]=d['text']
for k in logic.P:
 for i,d in enumerate(map(json.loads,gzip.open('panel.'+k+'.gz'))):
  t=by[d['part'],d['act'],d['prov']][d['a']:d['b']];u=logic.opening.search(t);v=logic.change.search(t)
  if u and v:
   x,y=[logic.word.findall(q.lower()) for q in [t[u.end():v.start()],t[v.end():]]];a=b=0
   while a<min(len(x),len(y)) and x[a]==y[a]:a+=1
   while b<min(len(x),len(y))-a and x[-1-b]==y[-1-b]:b+=1
   x=x[a:len(x)-b];y=y[a:len(y)-b];assert logic.diff([*('the',),*x],['the',*y])==k
   print(k,i,' '.join(x[:2]+x[-1:]),'->',' '.join(y[:2]+y[-1:]),d['title'][:59]) if k=='na-10' or len(t)>550 else None
  if k=='na-02' and i==2:print(t[-155:])
