"""In-process imports of read-only word and value modules; never run their evaluations."""
from common import *
import importlib.util,sys
sys.path[0:0]=[str(R/'work/kit'),str(R/'engine'),str(R/'work/kit/formal/.deps')]
def use(tag,p):
 spec=importlib.util.spec_from_file_location(tag,p);a=importlib.util.module_from_spec(spec);sys.modules[tag]=a;spec.loader.exec_module(a);return a
os.chdir(W/'w01');lex=use('shared','shared.py');tr=use('w1t','tree/detect.py');geo=use('w1g','world/detect.py');scr=use('w1s','script/detect.py')
os.chdir(W/'w08');sem=use('shared','shared.py');branch=use('w8t','tree/check.py');near=use('w8w','world/check.py');os.chdir(R/'work/detect')
@sem.functools.lru_cache(None)
def bank():
 path=os.getcwd();os.chdir(W/'w08')
 try:return near.prepare()
 finally:os.chdir(path)
def amounts(t,l):
 vs=lex.propose(t,l);d={'lang':l}
 for k,m in [('script',scr),('tree',tr),('standards',geo)]:
  for score,v,msg in m.detect(t,d,vs):
   if v.k in ('day','week','num'):yield k,v
 for v in vs:
  if v.k in ('day','week','num'):yield 'expression',v
def words(t,l,c):
 bank();d={'lang':l,'cc':c}
 for k,m in [('tree',branch),('comparison',near)]:
  for q,(a,b),target,_,data in m.detect(d,t):
   if target=='extra':yield k,a,b,q
if __name__=='__main__':
 print([(k,v.k) for k,v in amounts('Monday 28 February 2017 and four (3) houses.','en')]);print(list(words('This is the the law of the country.','en','gb')))
