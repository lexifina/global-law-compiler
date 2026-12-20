from span16 import *
from groups16 import check,groups
s=check('held27.locks');g=groups()
ids={x['id'] for x in load('match25.gz') if x.get("reason")}
need(len(ids)==115 and all(g[i]in s for i in ids),'set')
keys={x['question']['doc']['sha']for x in load('records17.gz')if receipt(x)in ids}
files=[d for d in load('src17.gz')if d['key']in keys];need(len(files)==len(keys),'key')
write('src27.gz',files);print(len(files))
