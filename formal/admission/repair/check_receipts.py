# Read-only independent-invocation replay, one public panel per process.
import receipts as r,sys,gzip,json
from itertools import zip_longest
args=sys.argv[1:];s=args==['held'];f='held.gz' if s else 'panel-'+'-'.join(args)+'.gz'
orig=map(json.loads,gzip.open(f));replay=r.stock() if s else r.packets(*args)
n=0
for a,b in zip_longest(orig,replay):
 r.need(a==b,'mismatch')
 n+=int('kind'in a)
print(f,n)
