"""Private attachment: frozen review, no file content except screened date operands."""
from pathlib import Path
import json,hashlib
from collections import Counter
root=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256((root/p).read_bytes()).hexdigest()
D=lambda p:json.loads((root/p).read_bytes())
def additional(c):
 p='review/additional.json';f=D(p)
 assert H(p)=='cb3fe679809a28f9dc4702db55ab17d6ddefabfbd106ebae80b27204ddfe47c2'
 assert H('review/samples.json')==f['deck'] and H('qa/selection.json')==f['order']
 s=D('review/samples.json');sel=D('qa/selection.json');g=D('qa/languages.json')
 rf=c['reader_facts'];ok=rf['n60_pass'];rf['basis']+=' ES/NL: '+f['basis'];rf['extra_receipt']=H(p)
 for k,ix in f['reject'].items():
  l=k.split('|')[1];z={a[0] for a in s[k]};a=sel[k]
  assert k not in rf['groups'] and k=='fbcal|'+l and len(a)==len(set(a))==60
  assert g[k]['machine_gate']=='machine' and [j for j,i in enumerate(a,1) if i not in z]==ix and z<=set(a)
  n=len(a)-len(ix);rf['groups'][k]=[n,60];rf['accuracy'][0]+=n;rf['accuracy'][1]+=60
  if n>=57:ok.append(l)
 read=D('qa/read.json');eligible=[r[0] for r in D('review/fbcal.json') if r[1] in ok]
 c.update(reader_gated_hits=len(eligible),reader_gated_read=sum(i in read for i in eligible),reader_gated_real=sum(read.get(i,{}).get('decision')=='real' for i in eligible))

def named(core):
 t=core['types'][0];assert t['type']=='fbcal';c=t['named_subdomain'];g=t['lang_filter'];r=set(g['reader_and_machine_pass']);m=r|set(g['machine_only_pass']);a=c['languages']
 assert sum(a.values())==c['counts']['instances']==c['counts']['joined']
 c['after_type_language_gate']={tag:dict(languages=sorted(gate&set(a)),instances=sum(v for k,v in a.items() if k in gate),of=sum(a.values())) for tag,gate in [('machine',m),('reader_and_machine',r)]}
 c['after_type_language_gate']['basis']='Matched syntax instances, not provisions. Type samples, not subgroup samples. Individual hits still require source and operand checks.'
 p='review/named-join.json';q='review/named-read.json'
 if not (root/q).exists():return core
 j=D(p);b=D(q);v=j['verified'];top=j['rank'][:100];s=D('review/final.json')['fbcal'];rows={x[0]:x for x in D('review/fbcal.json')}
 assert j['frame']==H('review/fbcal.json')==s['frame_sha256'] and j['code']==H('caljoin.py') and j['qa']==D('qa/current.json')['sha256'] and j['source']==H('named.py')==c['version']
 assert b['join']==H(p) and list(b['votes'])==top and j['totals']['exact_named']==len(v)<=c['flags_expected']
 assert all(v[i][-1] and v[i][0] in m for i in j['rank']) and len(set(top))==100
 votes=b['votes'];old=s['decisions'];assert all(old[i]==votes[i] for i in top if i in old)
 sample=[]
 for i in b['examples']:
  l,fp,sha,coord,method,score,_=v[i];assert l in r and votes[i]=='real'
  sample.append(dict(lang=l,date=rows[i][2],proof_of_match=method,held_file_sha256=sha,fp=fp,span=coord[:2],id=i))
 def count(ids):return [sum(votes[i]=='real' for i in ids),len(ids)]
 eligible=[i for i in top if v[i][0] in r]
 c['ranked_review']=dict(of=c['flags_expected'],matched=len(v),source_checks=dict(Counter(x[4] for x in v.values())),frame=len(j['rank']),read=len(top),real=count(top)[0],reader_gate_frame=sum(v[i][0] in r for i in j['rank']),reader_gate_supported_read=count(eligible),by_language={l:count([i for i in top if v[i][0]==l]) for l in sorted({v[i][0] for i in top})},already_in_broader_top100=sum(i in old for i in top),basis=b['basis'],examples=sample,receipt=H(q),join=H(p),join_cpu_seconds=j['cpu'])
 t['named_ranked_supported_read']=count(top);t['named_ranked_reader_gate_supported_read']=count(eligible)
 c['ranked_review']['distinct_printed_strings']=len({rows[i][2] for i in top})
 c['ranked_review']['join_totals']=j['totals']
 headline=dict(type=t['type'],named_dates=dict(provision_recall=c['provision_recall'],instance_recall=c['recall'],flags=c['flags_expected'],source_matched=len(v),ranked_frame=len(j['rank']),supported_read=count(top),reader_gate_supported_read=count(eligible),examples_as_printed=[x['date'] for x in sample],basis='Full recall before gates for named_subdomain grammar only. Single-reader rank on matched eligible operands; not law errors. Other type totals are broader.'))
 core['types'][0]={**headline,**t}
 return core
