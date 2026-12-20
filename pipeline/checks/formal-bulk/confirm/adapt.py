"""Frozen existing receipt decoders on new, non-overwriting namespace."""
from pathlib import Path
root=Path(__file__).resolve().parent
for name in ('broad','extra','literal','locus','transit'):
 inp=root.parent/name/('joins.py' if name=='broad' else 'post.py');src=inp.read_text()
 if name=='broad':src=src.replace("blind=root/'blind'","blind=root.parent/'confirm'")
 elif name in ('extra','literal'):
  src=src.replace('base=Path.cwd();','rate.root=Path("../confirm").resolve();base=Path.cwd();').replace('qa/post-',f'../confirm/{name}-')
  src=src[:src.index('res=dict(status=s')] + f'''assert len(ids)==len(question)
r={{'question':{{i:sorted(z) for i,z in question.items()}},'feature':{{i:sorted(z) for i,z in obs.items()}},'version':version,'joined':len(question)}}
store(Path('../confirm/{name}.json'),r);print(s,time.process_time())
'''
 else:
  src=src.replace("rate.root=Path('../broad/blind')","rate.root=Path('../confirm')").replace('qa/post-cache',f'../confirm/{name}-cache')
  src=src[:src.index('result={k:rate.conf')] + f'''save(Path('../confirm/{name}.json'),dict(question=Q,joined=len(Q),version=ver,classes=family));print(calls,len(Q),time.process_time())
'''
 path=root/(name+'.py');compile(src,str(path),'exec');path.write_text(src)
