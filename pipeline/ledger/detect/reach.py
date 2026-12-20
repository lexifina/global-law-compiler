"""Public waterfall, and separate internal per-territory checklist. Receipt data only."""
from common import *
from receive import plain,reg,label

def evidence(s):
 a=s['rollout'];assert not a['unprocessed'] and not a['missing_units'] and not a['discrepancies']
 iso={x['alpha_2'].lower():x.get('common_name',x['name']) for x in json.load(open('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1']}
 iso.update(intl='International',eu='European Union',xk='Kosovo',ea='Eurasian Economic Union')
 blocks=C.defaultdict(C.Counter);seen=set();caps={k:set(v['langs']) for k,v in reg.items() if v['langs']!='*'}
 for f in sorted(Path('roll').glob('b*.json')):
  for r in json.load(open(f))['rows']:
   id=(r['part'],r['unit']);assert id not in seen;seen.add(id)
   ct=blocks['country',r['cc']];ct['units']+=1;ct['flags']+=sum(r['hits'].values());ct['held']+=r['n']
   for l,g,b,n in r['counts']:
    for row in [ct,blocks['level',plain[l]],blocks['region',r['region']]]:
     row[b]+=n
     if b=='scanned':
      for k in reg:
       if k not in caps or g in caps[k]:row[k]+=n
     elif b=='windowed':row['par']-=n
 assert len(seen)==a['planned'];cols=['scanned','tax','personal','empty','long'];allrows=C.Counter()
 def breakdown(x):
  held=sum(x[k] for k in cols);return dict(held=held,provisions=x['scanned'],tax=x['tax'],personal=x['personal'],empty=x['empty'],too_long=x['long'],partial_text=x['windowed'])
 for where in ['level','region','country']:
  total=C.Counter();details={}
  for (w,z),x in sorted(blocks.items()):
   if w!=where:continue
   total.update(x);m=details[z]=breakdown(x)
   assert min(x.values())>=0 and max(x[k] for k in reg)<=m['provisions']
   if where=='country':assert [x['scanned'],x['held']]==a['by_country'][z] and x['held']==m['held']
   elif m['held']:
    assert m['provisions']/m['held']==a['by_'+where][z]
    for k in reg:assert x[k]/m['held']==s['scan'][label[k]]['by_'+where][z]
  if where!='country':a['counts_by_'+where]=details
  else:allrows=total
  assert sum(m['held'] for m in details.values())==a['held'] and all(total[k]==v for k,v in a['excluded'].items())
  assert all(total[k]==s['scan'][label[k]]['provisions'] for k in reg)
 assert allrows['flags']==a['flags']
 head=['territory','key','unit pass','units','raw flags','held','scanned','tax','personal','empty','long','windowed',*reg]
 rows=['\t'.join([*head[:-len(reg)],*label.values()])]
 for c in a['by_country']:
  x=blocks['country',c];rows.append('\t'.join(map(str,[iso[c],c,'complete',*(x['flags' if k=='raw flags' else k] for k in head[3:])])))  # DET2 18 Dec: the counter key is 'flags' (covgap-1218)
 put('roll/countries.tsv','\n'.join(rows)+'\n')
 for k in reg:
  v=s['scan'][label[k]];skip={b:allrows[b] for b in ('tax','personal','empty','long')}
  skip.update(language=v['unsupported'],needs_full_text=allrows['windowed'] if k=='par' else 0)
  assert v['provisions']+sum(skip.values())==a['held'] and min(skip.values())>=0
  v['not_scanned']=skip
  v['next_step']=('Validate more languages before widening the check.' if skip['language'] else 'Restore complete texts before checking bracket balance.' if k=='par' else 'Verify the most promising matches in context.')
 a['counts_note']='Each check plus its exclusions covers the inventory exactly. The language limit applies after removing withheld or unusable texts. Only the bracket check also requires the whole provision. Partial texts count within provisions reached, never as extra provisions.'
 if __name__=='__main__':print(len(rows)-1,len(seen),breakdown(allrows),len(head),len(rows[1].split('\t')))
if __name__=='__main__':evidence(json.load(open('page/stats.json')))
