"""Import the released candidate screens. Preserve case links and phrase review distinction."""
from common import *
from credit import supplement
import gzip

def j(n):return json.load(open(W/'w13'/(n+'.json')))
def rows13():
 scores={**j('signals'),**j('model-signals'),**j('extra-signals')}
 trial=j('trial');extra=j('extra');items=list(lines(W/'w13/core.jsonl'))+list(lines(W/'w13/model.jsonl'))+extra[:23]
 index={x['id']:x for x in items};assert len(items)==len(index)==5694
 checked={x['id'].removeprefix('transfer:'):x for x in j('res')[84:]+j('delta')['detail'][:25]}
 assert len(checked)==225 and set(checked)<=index.keys()
 # Original serial positions from the published example builder, plus the Irish transposition.
 evidence={x['id']:e for x,e in zip([trial[n-1] for n in [129,159,136,111]]+[index['374:3']],supplement(),strict=True)}
 assert len(evidence)==5
 n=C.Counter()
 for ident,r in index.items():
  b,a=r['b'],r['a'];cc=r['cc'];f=scores[ident];read=checked.get(ident);e=evidence.get(ident)
  if e:assert e['cc'].casefold()==cc and read and read['script'] and read['form'] and f['flag']
  n['flag']+=f['flag'];n['read']+=read!=None;n['form']+=int(bool(read and read['form']));n['both']+=int(bool(read and read['form'] and f['flag']))
  # Positive reading of a difference is not a decision on legal effect. Blind forms are checks.
  if not f['flag'] and not (read and read['form']):continue
  for z in (a,b):assert hashlib.sha256(z['text'].encode()).hexdigest()==z['hash']
  # compare.evaluate computes the form alarm, not the form readers.
  found=['script']
  if f['flag'] and f['odd'] and f['base']<4:found+=['comparison']
  checks=['independent forms: '+str(bool(read['form']))] if read else []
  if not f['flag']:checks+=['source: automatic comparison of blind forms']
  source='w13:'+ident;place=['translation',cc,b['act'],b['hash'],a['hash'],str(b['n'])]
  x=dict(src=source,part='research',unit=b['repo'],cc=cc,act=b['act'],prov=str(b['label']),words=b['text'],lang=b['lang'],url=b.get('url'),level=b['level'],why='Source and rendering differ on a screened feature',title=(b.get('title') or ''),target=a['act'],file=b['file'],detector='paired comparison',version='13',asof=None,commit=None,kind='Differences in implementation',status='lead' if e else 'once' if read else 'flag',first=found[0] if len(found)==1 else None,found=found,checked=checks,tax=bool(tax.search(' '.join([b['act'],(b.get('title') or ''),a['act'],(a.get('title') or '')]))),wave=13,origin=ident,rawtype=r['key'],verification='forms' if read else 'candidate',place=place)
  if e:yield dict(e,place=place,cc=cc,level=b['level'])
  yield x
 put('ledger/study13.json',dict(n,all=len(items)))

def rows14():
 base=W/'w14';readings={x['id']:x for x in lines(base/'readings.jsonl')};seen=set();used=set();n=C.Counter();slots=set()
 sums={f:h for h,f in (l.strip().split() for l in open(base/'SHA256SUMS') if l.strip())}
 evidence={x['id'][3:]:x for x in lines('inputs/w14.jsonl')};assert len(evidence)==7
 for code,file,kind in [('A','made_under','Changed power'),('B','uses','Changed public body')]:
  name=file+'.jsonl.gz'
  with open(base/name,'rb') as ff:assert hashlib.file_digest(ff,'sha256').hexdigest()==sums[name]
  with gzip.open(base/name,'rb') as ff:
   for l in ff:
    r=json.loads(l);ident=r['id'];read=readings.get(ident);flag=r['screen']=='review'
    if not (flag or read):continue
    assert ident not in slots;slots.add(ident)
    ref=read['reading'] if read else None
    e=evidence.get(ref)
    if read:
     assert read['screen']==r['screen'] and ref[0]==code and read['prov_id']==r['prov_id'];seen.add(ident)
    if e:used.add(ref);assert e['country']==r['cc'] and e['result']!='error'
    n[code+' flags']+=flag;n[code+' read']+=int(bool(read));n[code+' both']+=int(bool(read and flag))
    if not (flag or e):continue
    a=r['law'];t=(r.get('target') or {}).get('act_id') if code=='A' else r['entity'];anchor=r.get('quote') or r.get('name') or r.get('trigger');quote=read['quote'] if read else anchor
    status=('lead' if e['result']=='lead' else 'rejected') if e else 'once' if read else 'flag'
    checks=['phrase check: '+ref+' '+read['label']] if read else [];found=['script'] if flag else []
    x=dict(src='w14:'+file+':'+ident,part='research',unit=r['unit'],cc=r['cc'],act=a['act_id'],prov=r['prov_id'],words=quote,lang=r.get('lang') or a.get('language'),url=a.get('official_url'),level=a['level'],why=r['screen'],title=None,target=t,file=r['file'],detector=kind,version='14',asof=None,commit=None,kind=kind,status=status,first='script' if flag else None,found=found,checked=checks,tax=bool(tax.search(' '.join([a['act_id'],r['file'],t or '']))),wave=14,origin=ident,rawtype=code,verification=read['label'] if read else 'candidate',place=['change',kind,r['cc'],a['act_id'],r['prov_id'],t,r['pos'],r['text_sha256']])
    yield dict(x)
    if e:yield dict(x,src='inputs/w14.jsonl:'+e['id'],origin=e['id'],checked=checks+[e['checked']],verification=e['result'],why=e['why'],url=e['url'],title=e['title'],words=e['quote'])
 assert len(seen)==len(readings)==200 and used==evidence.keys();assert n['A flags']+n['B flags']==6317
 put('ledger/study14.json',n)

if __name__=='__main__':
 from build import group
 for func in (rows13,rows14):
  rows=list(func());print(len(rows),len(set(str(x['place']) for x in rows)),C.Counter((x['kind'],x['status']) for x in rows),sum(x['tax'] for x in rows))

def add(s):
 q=json.load(open('ledger/study14.json'));v=json.load(open('inputs/w14-result.json'));assert v['wave']==14 and not any(x['real_new'] for x in v['scoreboard'])
 s['later_studies']=dict(translation=json.load(open('ledger/study13.json')),references=q,note='A translation pair can reach review from the screen or from an automatic comparison of independently filled forms. This is not direct reader discovery. The two link studies count automatic review flags separately from readings. Readings outside the screen are not new flags. Read once here can mean a phrase check only, not a decision about legal effect. These studies are outside the whole-corpus pass.')
 for k,name,one,two,works,fails in [('A','Changed power','Locate the original grant','Read changes and savings','Express grants with dated, linked provisions.','A power can continue under another rule.'),('B','Changed public body','Match the named body','Check transfer and substitution orders','Named duties, mostly in English.','A similar name need not denote the same office.')]:
  a,=[x for x in v['scoreboard'] if x['kind'][0]==k];n=q[k+' read'];assert n==a['read'];s['mapping'].append(dict(type=name,run=[one,two,'Verify the operative law and any decision'],why='Keep as a research index. No established error.',works=works,fails=fails,hits=[0,n],basis=f"Phrase checks, not validity decisions. Only {q[k+' both']} were on the automatic list."))
