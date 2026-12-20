"""One p2 read and veto for six stages, sequential private dispatch."""
from batch import *

def setup58():
 front.BLOCK.add('lt')
 import extra48 as e
 e.activate()
 require(core.out==Path('run48') and gen.ask is memo.ask and core.acts is extra6.acts and core.Fault is front.Minimal,'module binding')
 def stage(n,pattern,prep):
  # These cues only use \s inside a character class; \p{Z} already present.
  require(pattern.count(r'\s')==pattern.count(r'[\s\p{Z}'),'cue format')
  pat=pattern.replace(r'[\s\p{Z}',r'[\s\p{Z}\x{B}\x{1C}-\x{1F}\x{85}')+r'|[İı]'
  require(not pc.match_substring_regex(pa.array(['']),pattern=pat)[0].as_py(),'empty mask')
  return Pass(n,Path(f'run{n}'),pat,rows5.local5,rows5.partition,prep,gen.notes.copy())
 lanes={48:stage(48,e.a.cue,core.prepare)}
 for n in [49,51,57,59]:
  m=importlib.import_module('extra'+str(n));lanes[n]=stage(n,m.a.cue,m.prep)
 import mark60 as a
 s=stage(60,a.cue,gen.prepare);s.local=lambda t:();s.partition=a.partition
 s.notes['marked-sibling']='One lead and explicit local binder with positive marked or sentence-filled slot. Require authoritative numbering, amendment range, commencement, no transfer, no savings or incorporation, final deletion and unchanged duty independently.'
 lanes[60]=s
 return lanes

def order58(x):
 return (x['path']=='index/in',sum(x['levels'].values())>250000,x['cc'] not in ('kr','jp','tw','cn','hk','za','gb','es','in','pt','br'),gen.order(x))
if __name__=='__main__':
 ready();lanes=setup58()
 for j,x in enumerate(sorted((x for x in jobs() if x['cc'] not in front.BLOCK and (len(sys.argv)==1 or x['path'] in sys.argv[1:])),key=order58)):
  process(x,lanes)
  if (j+1)%128==0:print('kernel',memo.stamp,memo.kernel.cache_info(),file=sys.stderr,flush=True)
 print('kernel',memo.stamp,memo.kernel.cache_info(),file=sys.stderr,flush=True)
