import sys,json,pathlib
sys.path.insert(0,'../tools')
from byte_panel1 import panel
import pyarrow.parquet as pq
ids=json.load(open('ids.json'))
rows=pq.read_table('../../../register/audit.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist()
def record(x):return x['typ'],x['rows'][0][0],x['rows'][1][0]
d,c=panel({r['id']:record(json.loads(r['evidence'])) for r in rows})
sys.stdout.write(c.data)
