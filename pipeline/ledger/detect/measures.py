"""Metrics for current and prospective releases; no estimates from unrelated material."""
from common import *
from receive import label

def add(s,metrics):
 a=s['rollout'];early=s['ranked']
 # Strip pagination from the address, preserving all original source pointers.
 for row in s['mapping']:
  if x:=row.get('example'):
   links=re.findall(r'https://[^\s;]+',x['url']);assert links
   if x['url']!=links[0]:x.update(source=x['url'],url=links[0],also=links[1:])
 s['top_100']={k:dict(hits=[v['top']['copy'],v['top']['sample']],rate=v['top']['rate'],interval=v['top']['interval'],distinct=v['top']['distinct'],read=v['top']['read'],leads=v['top']['lead'],**({'random_hits':[v['random']['copy'],v['random']['sample']]} if 'random' in v else {})) for k,v in early.items()}
 for k,v in early.items():
  p=v['top'];assert 0<=p['distinct']<=p['copy']<=p['read']<=p['sample']<=100
  if p['copy']:
   metrics['Confirmed on our copy among first choices: '+k]=('%','up',round(100*p['copy']/p['sample'],2),None,'Ranked sample. All slots count, including unmatched texts. Related flags can repeat.')
 s['top_100_note']=s['rank_note']+' The sample is frozen as of '+s['rank_date']+'. A zero for a check needing more context is not a finding that all flags were wrong.'
 times=list(map(datetime.fromisoformat,a['times']));a['hours_to_date']=round((max(times)-min(times)).total_seconds()/3600,4);a['processor_hours']=round(a['cpu_seconds']/3600,4)
 a['time_note']='Time between first and last checked units, including waits. Processor hours count successful scans only, not transfers or reviews.'
 if a['planned']==a['units']+a['missing_units']:
  a['first_pass_hours']=a['hours_to_date'];metrics['Time between first and last results of the first pass']=('hours','down',a['first_pass_hours'],None,a['time_note'])
 if Path('bench/preselector.json').is_file():
  r=json.load(open('bench/preselector.json'));b=r['before'];d=r['after'];n=b['pairs']['pairs'];assert n==d['pairs']['pairs']
  def public(t):return dict(planted=t['pairs']['caught'],clean_flags=t['pairs']['clean'],by_check={label[k]:v for k,v in t['pairs']['targets'].items()},confirmed=t['aligned']['copy'],rejected=t['aligned']['rejected'],recent_flags=t['fresh']['stats']['alarms'],recent_passages_flagged=t['fresh']['stats']['any'],cpu_seconds=round(sum(t[k]['stats']['cpu'] for k in ['pairs','fresh','known']),5))
  s['trial']=dict(at=r['at'],kept=r['kept'],pairs=n,confirmed=b['aligned']['copy_n'],rejected=b['aligned']['rejected_n'],recent=b['fresh']['stats']['passages'],languages=b['pairs']['languages'],before=public(b),after=public(d),lost=r['passages_losing_alarms_or_bits'],note='Wider first screen, next pass only. Counts by check are planted faults caught, clean twins flagged, pairs tried. Known and rejected cases use matching spans. Recent law has no verdicts. Warm processor times.')
  for u in (b,d):assert sum(i for i,j,k in u['pairs']['targets'].values())==u['pairs']['caught'] and sum(j for i,j,k in u['pairs']['targets'].values())==u['pairs']['clean']
  v=s['trial'];s['gains'].append(dict(what='Recognise more list layouts, range marks, total labels and verbs in the first screen',unit='planted faults caught',before=v['before']['planted'],after=v['after']['planted'],lost=f"{v['lost']} passages lost alarms. Known errors caught: {v['before']['confirmed']} to {v['after']['confirmed']}. Clean twins flagged: {v['before']['clean_flags']} to {v['after']['clean_flags']}. For the next pass.",kept=v['kept']))
 # Rates among *decisions*, not unread or unsettled flags. Keep confirmations separate and include tiny cells, with counts.
 import duckdb
 con=duckdb.connect(config={'threads':1,'memory_limit':'800MB','temp_directory':'ledger/spill'})
 by=con.execute("""select kind,coalesce(nullif(lang,''),'und'),countif(status='copy'),countif(status='official'),countif(status='rejected'),countif(status='flag') from 'ledger/all.parquet' where scope='law' and status!='withdrawn' group by 1,2 order by 1,2""").fetchall();con.close()
 for i,k in enumerate(['Confirmed on our copy','Confirmed on the official page','Rejected','Awaiting a first read'],2):assert sum(v[i] for v in by)==s['head'][k]
 s['decisions']=[dict(type=k,language=l,copy=c,official=o,rejected=r,waiting=f,decided=c+o+r,copy_share=round(c/(c+o+r),6) if c+o+r else None,official_share=round(o/(c+o+r),6) if c+o+r else None) for k,l,c,o,r,f in by if c+o+r]
 s['decisions_note']='Rows with a decision. Denominator is copy confirmations, official confirmations and rejections, counted once. Excludes other verdicts. Selected for reading, not representative. Blank languages or unknown languages are not guessed.'
