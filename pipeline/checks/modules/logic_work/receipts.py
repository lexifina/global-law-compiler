import json,sys
from pathlib import Path
w=Path(__file__).parent
for f in sys.argv[1:]:
 s=json.load(open(f));rows={k:{i:v for i,v in d.items() if i!='cc'} for k,d in s['checks'].items() if d['family']=='logic'}
 p=Path(f).name; print(p,s['total'],s['reasons']); (w/(p+'.receipt')).write_text(json.dumps(dict(total=s['total'],reasons=s['reasons'],checks=rows)))
 for k,d in sorted(rows.items()):print(k,d['scanned'],d['eligible'],len(d['languages']),d['flags'],d['errors'])
