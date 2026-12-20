from groups16 import *
def pack(f):return map(json.loads,gzip.open(f+'.gz'))
g=groups();ids={r['id']for r in pack('verify16')if r.get('reason')=='no anchored reference'};need(len(ids)==82,'set')
mine=acquire({g[i] for i in ids},'held30.locks');ids={i for i in ids if g[i] in mine};print(len(ids));
with open('ids30.json','x')as f:json.dump(sorted(ids),f)
keys={k for r in pack('map16')if r['id']in ids for k in r['keys']};sha={r['ref']['sha']for r in pack('refs16')if r['key']in keys}
rows={r['key']:r for r in pack('src16')if r['key']in sha};need(rows.keys()==sha,'coverage');print(len(rows),len(keys));write('s30.gz',[rows[k]for k in sorted(rows)])
