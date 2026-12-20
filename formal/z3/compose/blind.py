from audit import *
def panels():
 s=study();ids={(a['unit'],a['act_id']):a for a in s};rows=[];seen=set()
 for x in map(json.loads,gzip.open('v1/sample.jsonl.gz')):
  for z in x['trace']:
   if z['signal'] or z['kind'] in ['cross','forbidden'] and x['cc'] in ('ie','na','zm','bz') or z['kind']=='definition' and x['cc'] in ('na','bz') and z['subject'] in ('child','inspector'):
    a=ids[x['unit'],x['act_id']];k=(a['unit'],a['act_id'])
    if k in seen:continue
    seen.add(k);pp=[v for v in a['pp'] if v['prov_id'] in z['clauses']];rows.append((a,z,pp))
 random.Random(71).shuffle(rows);out=Path('review');out.mkdir(exist_ok=True)
 for i,(a,z,ps) in enumerate(rows,1):
  title=a['cc']+' '+a['title'];lines=[title+' · excerpts, not necessarily current']
  for p in ps:lines+=['§'+str(p['label_raw'])+' '+str(p['heading'] or '')+'\n'+p['text']]
  (out/f'R{i:02}.txt').write_text('\n\n'.join(lines));print(i,title[:40],sum(map(len,lines)))
if __name__=='__main__':panels()
