"""Source reading receipts and bounded syntax census. No extension beyond these strings."""
from pathlib import Path
import hashlib,json
from collections import Counter
root=Path(__file__).resolve().parent
def D(p):return json.load(open(root/p))
def sha(p):return hashlib.sha256((root/p).read_bytes()).hexdigest()
def reads(t):
 k=t['type'];f=D('review/final.json')[k];g='review/'+k+'.json'
 assert sha(g)==f['frame_sha256']
 x={a[0] for a in D(g)[:100]};assert x==set(f['decisions'])
 assert sum(u=='real' for u in f['decisions'].values())==f['real']
 t['top100']={m:f[m] for m in ('real','read','frame_sha256')};t['top100'].update(frame=len(D(g)),eligible='machine n60 gate + good individual replay and source + renderable masked date tokens')
 samples=D('review/samples.json');s=D('review/semantic.json');langs=D('qa/languages.json');selection=D('qa/selection.json');tot=Counter();ok=[];rs={}
 assert sha('review/samples.json')==s['sha256']
 for name,v in s['by_group'].items():
  if name.split('|')[0]!=k:continue
  assert len(samples[name])==60 and {x[0] for x in samples[name]}==set(selection[name]);assert langs[name]['machine_gate']=='machine'
  n=60-len(v['reject']);tot['n']+=60;tot['k']+=n;rs[name]=[n,60]
  if n>=57:ok.append(name.split('|')[1])
 t['reader_facts']=dict(basis=s['basis'],accuracy=[tot['k'],tot['n']],groups=rs,n60_pass=ok,no_other_language_credited=True)
 eligible=[r for r in D(g) if r[1] in ok];read=D('qa/read.json')
 t['reader_gated_hits']=len(eligible);t['reader_gated_read']=sum(x[0] in read for x in eligible);t['reader_gated_real']=sum(read.get(x[0],{}).get('decision')=='real' for x in eligible)

def enrich(core):
 by={v['type']:v for v in core['types']}
 for k in ('fbcal','fbweek'):reads(by[k])
 c=by['fbcal'];iso=c.get('iso_subdomain',{});named=c.get('named_subdomain',{})
 from calendarrank import additional,named as addrank
 additional(c)
 rows=D('review/iso.json');good=[q for q in rows if q[3]=='machine']
 assert sha('review/iso.json')==D('review/semantic.json')['iso_sha256']
 iso.update(read=len(rows),real=len(rows),read_basis='source-matched strings only; all impossible as printed. Selected before language exclusion.',after_machine_gate=len(good),after_reader_gate=sum(q[1] in c['reader_facts']['n60_pass'] for q in good),examples=[q[2] for q in good])
 for r in [iso,named]:
  if r.get('complete'):
   assert r['counts']['screened']==c['screened'] and r['counts']['units']==core['inventory']['total_units']
   r.update(share=round(r['provision_recall'][0]/r['provision_recall'][1],9),flags_expected=r['counts']['bad'])
 if iso.get('complete'):
  pick=named if named.get('complete') else iso
  kind='named_subdomain' if pick==named else 'iso_subdomain'
  c.update(recall=pick['provision_recall'],share=pick['share'],of=pick['of'],recall_basis=kind+' before file/quality gates; every screened provision vs independent walker. All other type totals incl flags & reads cover the broader detector. Do not add subdomains (provision overlap).',applicable=pick['counts']['containing'],applicable_checked=pick['counts']['covered'])
  core['types'].remove(c);core['types'].insert(0,c)
 from judgments import apply
 from reach import update
 from program import memo
 return addrank(memo(update(apply(core))))
