"""One-based exclusions; only masked readings on frozen top and sample ids. Single reader."""
import gzip,hashlib,json,sys
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def path(k):
 folder={'fbalias':'extra',**dict.fromkeys(('fbref','fbband','fbsum','fbbr','fbseq','fbfig'),'.'),**dict.fromkeys(('fbpin','fbyear','fbhead','fbchange','fbwritten','fbexpiry','fbcorridor','fbsteps'),'transit'),**dict.fromkeys(('fblocus','fblexicon','fbtick','fbscalar','fbrepeat'),'locus'),'fbchain':'broad','fbsuffix':'extra','fbwalk':'broad','fblink':'broad','fbgrid':'broad','fborder':'broad','fbspan':'literal','fbceil':'literal','fbusage':'literal'}[k]
 return root/folder/'qa'/('ordinal.json' if k in ('fbchain','fbsuffix') else k+'-deck.json')
def pretty(k,v,full):
 if not v:return '?'
 if k in ('fbalias','fbref','fbband','fbsum','fbbr','fbseq','fbfig'):return v
 if k=='fbrepeat':return ('=' if v[1]==v[3] else '!')+v[1]+'_'+v[3]+('' if v[2] else 'NOTWS')
 if k in ('fbpin','fbyear','fbhead','fbchange','fbwritten','fbexpiry','fbcorridor','fbsteps','fblocus','fblexicon','fbtick','fbscalar'):return ':'.join(str(i) for i in v)
 if k in ('fbchain','fbsuffix'):
  lang,tags,j,ns,x,size,*_=v
  text=''.join(tags[j-1:j+1])+('!' + ''.join(x) if x else '')
  if not full:return text
  return lang+':'+''.join(tags[max(j-3,0):j-1])+'['+text+']'+''.join(tags[j+1:j+3])
 if k=='fbwalk':
  ls,n,t=v; return '>'.join(a+':'+b+'['+c+']'+d for a,b,c,d in ls)+'>'+n+t
 if k=='fblink':return v[0]+'>'+v[1]+('' if v[2] else '*')+('!' if v[3] else '')
 if k=='fbusage':return v[0]+'%d/%d:%d/%d'%tuple(v[1:])
 if k=='fborder':
  a,b,c,u,z=v;return a+'['+b+']'+c+'_'+str(u or '')
 if k=='fbgrid':
  a,b,c,d,u,z=v;return a+'['+b+']'+c[:18]+'['+d+']_'+str(u or '')
 if k in ('fbspan','fbceil'):
  b,u,q,n,a,c=v;return a+'['+b+']'+c+'_'+q+u
 raise AssertionError(k)
def view(k,keys):
 d=read(path(k))
 if not keys:print(k,d['queue_size'],list(d['samples']));return
 for key in keys:
  top=key=='top';items=d['top'] if top else d['samples'][k+'|'+key]
  print(k,key,len(items));z=[]
  for n,i in enumerate(items,1):
   prefix=d.get('meta',{}).get(i,['|'])[0].split('|')[1] if top else ''
   z.append(str(n)+prefix+':'+pretty(k,d['rows'][i],top))
  print(' '.join(z))
def encode(k,basis,reject):
 p=path(k);q=p.parent;d=read(p);assert d['receipt']==read(q/'current.json')['sha256']
 select=read(q/'selection.json');gate=read(q/'languages.json');groups={};votes={};rs={};meta=d.get('meta')
 if meta is None:
  meta={};rates=Counter();over=read(q/'overlay.json')['extra'];hits=[]
  for line in gzip.open(q/'current.gz'):
   if k.encode() not in line:continue
   h=json.loads(line);g=h['g'];i=h['id']
   if not g.startswith(k+'|') or gate[g]['machine_gate']!='machine':continue
   if h['hit'] and h['lean_ok'] and not h['err'] and (h['file_ok'] or i in over) and h['cross']!='conflict':
    rates[g]+=1;hits.append((-h['score'],i))
   if i in d['rows']:meta[i]=[g,h['act_hash']]
  assert [x[1] for x in sorted(hits)[:100]]==d['top'] and sum(rates.values())==d['queue_size']
 else:rates=d['by_group']
 for code,bad in reject.items():
  g=k+'|'+code;top=code=='top';ids=d['top'] if top else d['samples'][g]
  if not top:
   assert ids==select[g] and len(ids)==60 and gate[g]['machine_gate']=='machine'
  err=set(bad);assert all(1<=n<=len(ids) for n in err) and len(err)==len(bad)
  for n,i in enumerate(ids,1):
   if d['rows'][i] is None:assert n in err,(code,n)
   if not top:assert meta[i][0]==g
  if top:votes={i:('hold' if n in err else 'supported') for n,i in enumerate(ids,1)}
  else:groups[g]=[len(ids)-len(err),len(ids)];rs[g]=[ids[n-1] for n in sorted(err)]
 ok=[g for g,(x,n) in groups.items() if x>=57];assert 'top' in reject or not d['top']
 elig=[i for i in votes if meta[i][0] in ok];r=sum(x=='supported' for x in votes.values())
 stats=dict(top100=dict(read=len(votes),real=r,eligible='source-matched, replay-matched, machine n60; graph and inventory also matched separate index checks. Score desc then ID. All if fewer than 100.',frame=d['queue_size'],frame_sha256=sha(p)),reader_facts=dict(basis=basis,accuracy=[sum(a for a,b in groups.values()),sum(b for a,b in groups.values())],groups=groups,n60_pass=[g.split('|')[1] for g in ok],no_other_language_credited=True),reader_gated_hits=sum(rates.get(g,0) for g in ok),reader_gated_read=len(elig),reader_gated_real=sum(votes[i]=='supported' for i in elig),read=len(votes),real=r,read_basis=basis+' Masked single reader. Literal test only; not confirmation of an error in the law.')
 out=dict(stats=stats,receipt=d['receipt'],version=d['version'],top=votes,hold=rs)
 target=root/'review'/(k+'.receipt');temp=target.with_suffix('.tmp');temp.write_text(json.dumps(out));temp.replace(target);print(k,r,len(votes),stats['reader_facts']['accuracy'],ok,len(elig),stats['reader_gated_real'])
def apply(core):
 for t in core['types']:
  k=t['type'];target=root/'review'/(k+'.receipt')
  if not target.is_file():continue
  res=read(target);p=path(k);stats=res['stats']
  assert sha(p)==stats['top100']['frame_sha256'] and res['receipt']==read(p.parent/'current.json')['sha256']
  assert stats['top100']['frame']<=t['machine_n60_hits']
  t.update(stats)
 return core
if __name__=='__main__':view(sys.argv[1],sys.argv[2:])
