from join24 import *
from copy import deepcopy
from read16 import read
def fails(f):
 try:f()
 except Reject:return
 raise AssertionError('accepted')
lines=Path('batch24.log').read_text().splitlines()
for j in range(2,len(lines)):
 row=lines[j];v=row.rsplit(' ',1)[1];lines[j]=row.rsplit(' ',1)[0]+(' true'if v=='false'else' false');fails(lambda:parsed('\n'.join(lines)));lines[j]=row
for text in ('\n'.join(lines[:-1]),'\n'.join(lines+lines[-1:])):fails(lambda:parsed(text))
def scan(t):
 z=parse(read(dict(text=t,key=H(t.encode()))));return z['tree'],z['targets']
x='ä\n(1) Section\n(a) Additional.\n(2) Another.\n(b) See subsection (1)(a).';baseline=scan(x)
assert baseline==([[[33,True]],[[66,True]]],[33]) and scan('ä\n'+x)==baseline
for a,b in [('(1)(a)','(1)(b)'),('(a) Additional','(c) Additional'),('(2)','(3)')]:assert scan(x.replace(a,b))!=baseline
print('1 clean 1 stable 3 changed; 224 polarity 1 omission 1 duplicate rejected')
