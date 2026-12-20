import runpy,os,sys,json,collections
from pathlib import Path
sys.path.insert(0,'.');d=runpy.run_path('detect');root=Path('../..');seen={}; n=collections.Counter();size=0
for q in sorted(Path('snapshot').glob('b???.json')):
 with open('broad/'+q.stem+'.files','w') as files:
  for x in json.load(open(q)):
   k=x['path'];p=root/k;f=p/'citations.parquet'
   if k in seen:continue
   d['safe'](p);seen[k]=[]
   if not f.exists():n['absent']+=1;continue
   if d['sig'](p)!=x['sig']:n['drift']+=1;continue
   if f.is_symlink():n['link']+=1;continue
   s=f.stat();seen[k]=[s.st_size,s.st_mtime_ns];n['cit']+=1;size+=s.st_size;print(k+'/citations.parquet',file=files)
print(n,size);Path('broad/citations.json').write_text(json.dumps(seen))
