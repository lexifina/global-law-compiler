from groups16 import *
def pack(f):return map(json.loads,gzip.open(f+'.gz'))
g=groups();mine=check('held22.locks')|check('held23.locks');ids={r['id']for v in ['verify16','verify22']for r in pack(v) if r.get('reason')=='numeric equality only'};need(len(ids)==426 and all(g[i]in mine for i in ids),'set')
keys={r['keys'][0]for v in ['map16','map22']for r in pack(v)if r['id']in ids};sha={r['ref']['sha']for v in ['refs16','refs22']for r in pack(v)if r['key']in keys}
rows={r['key']:r for v in ['src16','src22']for r in pack(v)if r['key']in sha};need(rows.keys()==sha,'coverage');print(len(rows),len(keys));write('s23.gz',[rows[k]for k in sorted(rows)])
