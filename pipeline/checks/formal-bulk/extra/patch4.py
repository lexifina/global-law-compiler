from pathlib import Path as P
p=P('extra.py');s=p.read_text();s=s[:s.index('def scan(')]
s+=r"""
import ctypes as ct
pre=ct.CDLL(str(__import__('pathlib').Path(__file__).with_name('pre.so').resolve()))
pre.fast.argtypes=pre.seed.argtypes=(ct.c_char_p,ct.c_int)
pre.seed.restype=None
seeds=set()
for expr in (lo,hi,intro.pattern.split('(?:',1)[1].split(')',1)[0]):
 for w in expr.removeprefix('(?:').removesuffix(')').split('|'):
  assert w.islower(),w
  seeds.add(w.encode()[-2:])
raw=b''.join(sorted(seeds));pre.seed(raw,len(raw))
def scan(s,c,t,F):
 if len(t)>60000:s.skip['long']+=1;return
 x=t.encode();mask=pre.fast(x,len(x))
 if mask&1 and ('\n' in t or ';' in t or '；' in t or '。' in t or '①' in t or '❶' in t or ':' in t or '：' in t):
  s.gates['fbsuffix']+=1;labels(s,c,t,F)
 if mask&2 and quick.search(t):s.gates['fbalias']+=1;aliases(s,c,t,F)
 if mask&4:s.gates['fbbound']+=1;s.gates['fbwindow']+=1;bounds(s,c,t,F)
"""
s=s.replace('(?:^|(?<=[;:。；：]))', '(?:^|(?<=[;:。；：])|(?=[①-⑳❶-❿]))')
s=s.replace("if not br and end==')' and not (a>0 and ';' in t[max(0,a-6):a]):continue","if not br and end==')' and ';' not in t:continue")
s=s.replace('if min(b-a for a,b in zip(aa,aa[1:]))<4:continue',"if min(b-a for a,b in zip(aa,aa[1:]))<(2 if fam in ('circle','dark') else 4):continue")
s=s.replace('units[m[4].lower()] if m[4] else None', 'units.get(m[4].lower()) if m[4] else None').replace('if units[m[2].lower()] in DUR:','if units.get(m[2].lower()) in DUR:')
compile(s,'extra.py','exec');p.write_text(s)
p=P('install.py');s=p.read_text().replace("'extra.py','attach.py'", "'extra.py','pre.cpp','pre.so','attach.py'");p.write_text(s)
