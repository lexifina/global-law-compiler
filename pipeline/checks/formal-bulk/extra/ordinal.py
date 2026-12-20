import json,sys,re
d=json.load(open("qa/ordinal.json"));rows=d["rows"]
def show(i,s):
 row=rows[i]
 if not row:return "?"
 l,tags,j,ns,x,size,*_=row
 if s:return "".join(tags[j-1:j+1])+("!"+"".join(x) if x else "")
 return l+":"+"".join(tags[max(j-4,0):j-1])+"["+"".join(tags[j-1:j+1])+"]"+"".join(tags[j+1:j+4])+("!"+"".join(x) if x else "")
for k in sys.argv[1:]:
 if k=="top":print(" ".join(str(n)+show(i,False) for n,i in enumerate(d[k],1)))
 else:
  ids=d["samples"][k];print(k,len(ids)," ".join(show(i,True) for i in ids))
