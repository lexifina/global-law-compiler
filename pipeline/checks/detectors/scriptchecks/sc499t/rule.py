import re,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
lead=re.compile(r'^SEC\. (\d+)\. (Section (\d+) of Republic Act No\. (\d+) is (?:hereby )?amended to read as follows:\s*"SEC\. (\d+)\. ([A-Za-z ]+)\.)')
base=re.compile(r'^(SEC\. (\d+)\. ([A-Za-z ]+)\.)')
def signal(left,right,orig,nextorig,number):
 a,b=map(lead.match,[left,right]);c,d=map(base.match,[orig,nextorig])
 if not all([a,b,c,d]):return
 if int(b[1])!=int(a[1])+1 or a[4]!=b[4] or number!=a[4]:return
 if not a[3]==b[3]==a[5]==c[2] or not b[5]==d[2] or int(b[5])!=int(a[5])+1:return
 if a[6]!=c[3] or b[6]!=d[3] or a[6]==b[6]:return
 if re.search('renumber|insert|redesignat|repeal',left+right,re.I):return
 return a[2],b[2],c[1],d[1]
