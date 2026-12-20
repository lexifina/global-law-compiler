from common import *
from html import escape as e
from urllib.parse import urlsplit
import subprocess,pyarrow.parquet as pq
from math import sqrt

def coverage():
 a=json.load(open(W/'coverage/areas.json'));areas={tuple(k.split('|')):v[1] for k,v in a.items() if k.split('|')[1] in levels}
 nxt=subprocess.check_output([W/'coverage/cover.py','next','13','3000'],text=True).splitlines()[1:];regs={}
 for l in nxt:
  c,lv,_,_,r=l.split('|');regs[c]=r.split(' (')[0]
 d=C.defaultdict(C.Counter)
 for x in lines(W/'coverage/ledger.jsonl'):
  if x['stage']=='scan' and x['wave'] in range(1,len(wave)):
   d[x['wave'],x.get('method'),x.get('source')][x['cc'],x['level']]+=x['provisions']
 def count(f):
  n=C.Counter();s=C.Counter()
  for key,v in areas.items():
   c,l=key
   for z in (regs.get(c,'International'),l,'All'):
    n[z]+=v;s[z]+=min(f.get(key,0),v)
  return {k:[s[k],n[k]] for k in sorted(n)}
 return dict(held=sum(areas.values()),by={wave[w]:count(f) for (w,m,a),f in d.items() if m=='all five'},next=nxt[:8])

def matrix(rows):
 m=C.defaultdict(C.Counter); combos=C.Counter()
 for x in rows:
  r=m[x['kind']];r['total']+=1
  for a in x['found_by']:r[a]+=1
  if len(x['found_by'])>1:combos[' + '.join(x['found_by'])]+=1
 return dict(rows={k:dict(v) for k,v in sorted(m.items(),key=lambda z:-z[1]['total'])},pairs=combos.most_common(5))

def stats():
 audit=json.load(open('ledger/audit.json'));data=pq.read_table('ledger/findings.parquet',use_threads=False).to_pylist(); assert len(data)==audit['distinct']==len(set(x['key'] for x in data))
 active=[x for x in data if x['scope']=='law' and x['status']!='withdrawn'];count=C.Counter(x['status'] for x in active);copy=[x for x in active if x['status']=='copy'];official=[x for x in active if x['status']=='official'];flags=[x for x in active if x['status']!='lead'];cv=coverage()
 head={'Confirmed on our copy':len(copy),'Confirmed on the official page':len(official),'Awaiting a first read':count['flag'],'Rejected':count['rejected'],'Leads only':count['lead']}
 return dict(at=now(),audit=audit,head=head,coverage=cv,methods=methods,table={'Our copy':matrix(copy),'Official page':matrix(official),'All flags':matrix(flags)},tested=dict(C.Counter(wave[x['wave']] for x in official if x['wave'])))

def n(z):return f'{z:,}' if isinstance(z,int) else str(z)
def pct(x,y):return (f'{100*x/y:.2f}%' if x/y>=.0001 or not x else '&lt;0.01%') if y else '—'
def table(h,rows):
 return '<div class="drscroll" tabindex="0"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+n(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def tabs(t):
 return '<div class="drtabs">'+''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" onclick="this.parentElement.querySelectorAll(\'button\').forEach(b=>b.setAttribute(\'aria-pressed\',b===this));Array.from(this.parentElement.nextElementSibling.children).forEach((d,j)=>d.hidden=j!=={i})">{name}</button>' for i,name in enumerate(t))+'</div><div>'+''.join(f'<div {"hidden" if i else ""}>{v}</div>' for i,v in enumerate(t.values()))+'</div>'
def history(s):
 h=Path('page/history.jsonl');old=list(lines(h)) if h.exists() else [];now_=time.time()
 if not old or now_-old[-1]['t']>=300:
  with h.open('a') as f:print(json.dumps(dict(t=now_,at=s['at'],head=s['head'])),file=f)
 s['yesterday']=next((x['head'] for x in reversed(old) if 86400<=now_-x['t']<90000),{})

def render(s):
 h=s['head'];a=s['audit'];c=a['status'];cov=s['coverage'];o=['<div class="dr"><style>'+open('style.css').read()+'</style>'];add=o.append
 def delta(k,v):return ('{:+,} since yesterday'.format(v-s['yesterday'][k]) if k in s['yesterday'] else 'No day change yet')
 best=max(s['table']['Our copy']['rows'].items(),key=lambda a:a[1]['total'])
 add(f'''<section><small>Legislation · {s['at'][:16].replace('T',' ')} UTC</small><h2>{best[0]} account for the largest group confirmed on our copy; most flags still need a first reading.</h2><div class="drtiles">''')
 for k,v in h.items():add(f'<div><b>{n(v)}</b>{k}<small>{delta(k,v)}</small></div>')
 add(f'''</div><p>Our copy means two readers agreed and the review record accepts the finding. The official page needs a documented source check. Leads need evidence; a possible conflict with higher law needs a decision.</p><details><summary>What is left out?</summary>Kept separate: {n(a['scope']['court'])} court items, {n(a['scope']['tax'])} possible tax items, {n(c['withdrawn'])} withdrawals. No paired votes for {n(c['attested'])} older approvals. Decisions still open after two reads: {n(c['unsettled'])}. Repeated copies are grouped conservatively. The first day supplies the baseline.</details></section>''')
 add('''<section><h2>What found the errors?</h2><p>A script follows a rule. A tree shows structure. Z3 checks whether conditions fit; Lean checks a proof. Comparison looks abroad. Reading finds faults in the text. Records are decisions or gazettes.</p>''')
 t={}
 for k,m in s['table'].items():
  t[k]=table(['Type','Distinct']+[x.capitalize() if x.islower() else x for x in methods],[[e(l),v['total']]+[v.get(x,'·') for x in methods] for l,v in m['rows'].items()])
  t[k]+='<p>Found together: '+('; '.join(f'{e(pair)} ({n(v)})' for pair,v in m['pairs']) or 'no joint discoveries recorded here')+'.</p>'
 add(tabs(t));add('<small>One error can count under several methods. A dot means no recorded discovery, not a failed test. Checks after discovery do not count. All flags includes rejections, not leads or withdrawals.</small></section>')
 add('<section><h2>How far have the checks reached?</h2>')
 add(f'<p>{n(cov["held"])} provisions in the inventory, including possible tax texts. These are pilot scans, not the reach of earlier scripts. Each search tried five methods. Areas overlap; do not add rows.</p>')
 t={}
 for lab,fields in [('Overall',['All']),('By level',[k for k in levels if k!='mixed']),('By region',[z for z in next(iter(cov['by'].values())) if z not in levels+['All']])]:
  r=[]
  for k,v in sorted(cov['by'].items(),key=lambda y:-y[1]['All'][0]):
   r.append([k]+([v['All'][0],pct(*v['All']),s['tested'].get(k,0)] if lab=='Overall' else [pct(*v.get(f,(0,0))) for f in fields]))
  t[lab]=table(['Pilot']+(['Scanned','Share','Official examples'] if lab=='Overall' else [f.capitalize() if f in levels else f for f in fields]),r)
 add(tabs(t));add('<small>Approximate: reported passages capped at each area’s holdings. Courts, guidance and other documents excluded. Next: rotate between regions, starting with the largest gaps.</small></section>')
 add('''<p>See <a href="#b-ex" onclick="show('ex');return false">worked examples</a> and <a href="#b-ch" onclick="show('ch');return false">method choices</a>.</p></div>''');return ''.join(o)
if __name__=='__main__':
 s=stats();history(s);html=render(s);put('page/stats.json',s);put('page/overview.html',html);print(s['head'],len(html))
