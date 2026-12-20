from select16 import *
def expand(n='16'):
 valid={r['keys'][0]for r in map(json.loads,gzip.open('map'+n+'.gz')) if 'keys'in r and r['channel']=='w03'}
 rows={x['key']:x for x in map(json.loads,gzip.open('input'+n+'.gz'))};c=collections.Counter()
 if valid:
  p=Path('../../waves/w03/ranks.gz');need(H(p.read_bytes())=='1ec0ce6a7311cc7e8b4ac8d460c17843e808e1445d09ebe085380c2c6e171b0e','pin')
  keys={(r['file'],r['sha'],r['start'],r['end'])for k in valid for r in [rows[k]['ref']]}
  for item in map(json.loads,gzip.open(p)):
   r=item['doc'];
   if (r['file'],r['sha'],r['start'],r['end'])not in keys:continue
   for d in item['other'].values():
    if not isinstance(d,dict):continue
    try:k,x=get(d);rows[k]=x
    except (Reject,UnicodeError) as e:c[str(e)]+=1
 wh={};out=[]
 for k,x in sorted(rows.items()):
  a=x['ref'];b=held(a['file']);need(H(b)==a['sha'] and H(b[a['start']:a['end']])==a['span'],'drift')
  wh[a['sha']]=dict(key=a['sha'],text=b.decode());out.append(dict(key=k,ref=a))
 print(len(rows),len(wh),sum(len(x['text'])for x in wh.values()),c)
 write('whole'+n+'.gz',[wh[k]for k in sorted(wh)]);write('refs'+n+'.gz',out)
if __name__=='__main__':expand(*sys.argv[1:])
