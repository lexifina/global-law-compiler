"""Adapters for read records from studies; a verdict and a short-list score are different facts."""
from common import *
from urllib.parse import unquote
# The list scanner is a Python specialization, not a Lean invocation on these rows.
def alias(m,w,p=()):
 if w==8 and m=='parallel':return 'tree'
 if m in ('dup','dup-scripts','dup-before-ref'):return 'script'
 if m=='formal':return 'script' if w==7 else 'Lean' if 'Lean' in p else 'Z3'
 return {'world comparison':'comparison','ast':'tree','z3':'Z3','global':'comparison','world':'comparison','lean':'Lean'}.get(m,m)
def script8():
 idx={}
 for f in sorted((W/'w08/bulk/b').glob('R*.jsonl')):
  for r in lines(f):
   if 'id' in r:idx['s8b-'+r['id']]=r
 return idx

def reviewed(w,x,index):
 s=x['verdict'];ver=x.get('checked','');p=x['provision'];a=x.get('act_id') or p.split('#')[0];c=x['cc'];u=x.get('unit',c);t=x['act'];q=x.get('quote');i=x['id'];v=x['method'].split('+');ms=list(dict.fromkeys(alias(m,w) for m in v));assert set(ms)<=set(methods),ms
 typ=wave[w]
 if w==8:
  r=index.get(i)
  if (i.startswith(('s8b-r','s8b-m')) and x['method']=='world' and x.get('class')=='A') or x['method'].startswith('dup') or i in ('s8a-030','s8a-034'):typ='Repeated word'
  if r and r['prov']==p and r['cc']==c:
   # The review sheet calls the entire second shortlist 'dup-scripts'. Restore the generating method.
   a=r['act'];ms=[alias(r['method'],8)]
  elif i=='s8a-030':a=index['s8b-b307']['act']
 if w==8 and i=='s8a-030':u=c
 if w==8 and (not '#' in p or p.startswith('Art ')) and not a.startswith('acts/'):a=t
 st='official' if s=='error' and ver=='official page, same text' else 'once' if s=='error' else 'lead' if s=='lead' else 'rejected' if s in ('intended','our mistake','consistent') else 'unsettled'
 return dict(src=f'bulk{w:02}:'+str(i),part='bulk',unit=u,cc=c,act=a,prov=p,words=q,lang=x.get('lang'),url=x.get('url'),level=x.get('level'),why=x.get('why'),title=t,target=None,file=None,detector=x['method'],version=None,asof=None,commit=None,kind=typ,status=st,first=ms[0],found=ms,checked=[ver],tax=bool(tax.search(a+' '+t)),wave=w,origin=str(i),rawtype=x.get('class'),verification=s)
def bulk():
 idx=script8()
 for w in [7,8]:
  f=W/f'w{w:02}/bulk/findings.jsonl'
  if f.exists():
   from links8 import coord
   revs={x['id']:x for x in lines(f)}
   loc=coord(revs) if w==8 else {}
   for i,x in revs.items():
    y=reviewed(w,x,idx)
    if i in loc:
     (u,part,a,p,mark),ms=loc[i];assert (y['kind']=='Wording')==mark.startswith('w:')
     y['found']=ms;y['first']=ms[0] if len(ms)==1 else None
     y['tax'] |= bool(tax.search(a)); y['place']=[part,u,a,p,mark]
    yield y

def extra():
 # Include the review even if there is no illustrated example. Use the richer discovery coordinates in both.
 ids={x['id'] for x in lines('inputs/examples') if x['wave']==7}
 for r in lines(W/'w07/readings.jsonl'):
  i='07-'+str(r['id']);d=r['doc'];s=r['category'];ms=list(dict.fromkeys(alias(m,7) for m in r['read_by']));a=d['act_id'];c=d['cc']
  if i in ids or ms==['none']:continue
  yield dict(src='reads07:'+i,part='research',unit=d['unit'],cc=c,act=a,prov=d['prov_id'],words=r['label'],lang=d.get('lang'),url=None,level=None,why=r['why'],title=None,target=None,file=d['file'],detector='+'.join(r['read_by']),version=None,asof=None,commit=None,kind=wave[7],status='once' if s=='error' else 'lead' if s=='lead' else 'rejected',first=ms[0],found=ms,checked=['review: '+s],tax=bool(tax.search(a+' '+d['file'])),wave=7,origin=i,rawtype='list',verification=s)
