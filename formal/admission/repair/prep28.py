from groups16 import *
def pack(f):return map(json.loads,gzip.open(f+'.gz'))
g=groups();ids={r['id'] for r in pack('match23') if 'reason'in r};need(len(ids)==188,'set')
mine=acquire({g[i] for i in ids},'held28.locks');ids={i for i in ids if g[i] in mine};print(len(ids));Path('ids28.json').write_text(json.dumps(sorted(ids)))
keys={r['keys'][0]for v in ['map16','map22']for r in pack(v)if r['id']in ids};sha={r['ref']['sha']for v in ['refs16','refs22']for r in pack(v)if r['key']in keys}
rows={r['key']:r for r in pack('s23')if r['key']in sha};need(rows.keys()==sha,'coverage');print(len(rows),len(keys));write('s28.gz',[rows[k]for k in sorted(rows)])
