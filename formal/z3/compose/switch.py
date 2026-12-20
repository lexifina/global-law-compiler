"""Two populations with identical one- and two-dimensional counts.
Prediction before solver: absent switch feasible, switch impossible.
"""
from islands import read,PATH
from electorate import make
import json,itertools,collections

def pair(d,swap):
 rows=make(d)[:-9];a=d['names'][-1]
 r,z,x,s,n=rows[0];assert n==4
 rows[0]=(r,z,x,s,1);i=rows[1];rows[1]=(*i[:-1],i[-1]+3)
 i=rows[-2];rows[-2]=(*i[:-1],i[-1]+1)
 for j in range(3,10):rows.append((a,f'island-{j}','X','M',1+(j<=6)))
 for j in range(2):
  for k in range(2):
   rows.append((a,f'island-{1+j}','XY'[k],'FM'[j^k^swap],1))
 t=a,'island-1','Y','F',1
 if t in rows:rows[rows.index(t)]=(*t[:-1],2)
 else:rows.append(t)
 return rows

def margins(r):
 c=collections.Counter()
 for row in r:
  for i,j in itertools.combinations(range(4),2):c[i,j,row[i],row[j]]+=row[4]
 return c
if __name__=='__main__':
 d=read(json.load(open(PATH)));u,v=[pair(d,i)for i in [0,1]];assert margins(u)==margins(v)
 print(len(u),len(v),sum(x[-1]for x in u),sum(x[-1]for x in u if x[2]=='X'))
