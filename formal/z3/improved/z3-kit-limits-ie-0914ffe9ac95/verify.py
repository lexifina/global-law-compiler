"""Verify the IE test record without importing its producer."""
import re,gzip,json,sys,collections,hashlib
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
H=lambda x:hashlib.sha256(x).hexdigest()
# Structural projection by text rewriting instead of a permutation of run offsets.
def project(text):
 text=re.sub(r'paragraphs (\d+) and (\d+) of Article (\d+)',r'Article \3(\1) and (\2)',text)
 text=re.sub(r'paragraph (\d+) of Article (\d+)',r'Article \2(\1)',text)
 for word,phrase in [('cúig lá dhéag','15 days'),('ocht mí dhéag','18 months'),('deich mbliana','10 years')]:
  text=text.replace(word,phrase)
 return [[int(d),u or 'digit'] for d,u in re.findall(r'([0-9]+)(?: (days|months|years)\b)?',text)]
rows=json.load(gzip.open('sources.json.gz'))['rows'];flows=json.load(gzip.open('flow.json.gz'));counts=collections.Counter()
lines=['id\tcc\tsecond_cc\tact\tsecond_act\tprovision\tsecond_provision\tunit\ta\tb\tflow\tdisposition']
for s,r,p in zip(rows,flows,map(json.loads,open('plain.jsonl')),strict=True):
 assert s['id']==r['id']==p['id'];values=p['args'][2::2]
 lines.append('\t'.join(map(str,[s['id'],s['cc'],s['second_cc'],*[s[k][f] for f in ['act_id','prov_id'] for k in ['doc','second']],s['unit'],*values,r['status'],'retired'])))
 if r['status']=='no locator':assert s['doc']['part']=='packet';continue
 pair=[]
 for side,doc,v in zip(('english','irish'),('doc','second'),values):
  a=r[side];d=s[doc];raw=P('/data/lint',d['file']).read_bytes();assert H(raw)==d['sha']
  z=project(raw.decode());pair.append(z);assert z[a['selected']][0]==v
  for j,(t,(idx,h,new,hidden)) in enumerate(zip(a['stream'],a['mutants'],strict=True)):
   assert j==idx and [t['value'],t['unit']]==z[j]!=new
   i,k=t['start'],t['end'];piece=raw[i:k];assert H(piece)==t['sha']
   if piece.isdigit():
    assert new[0]%10==(int(piece)+1)%10 and new[0]//10==int(piece)//10
    repl=str(new[0]).zfill(len(piece)).encode()
   else:repl={10:'deich mbliana',15:'cúig lá dhéag',18:'ocht mí dhéag'}[new[0]].encode()
   b=raw[:i]+repl+raw[k:];assert H(b)==h
   altered=project(b.decode());assert len(altered)==len(z) and altered[idx]==new
   assert [m for m in range(len(z)) if altered[m]!=z[m]]==[idx]
   sel=a['stream'][a['selected']];pos=len(raw[:sel['start']].decode())
   digit=re.match('[0-9]+',b.decode()[pos:]);assert digit and (int(digit[0])==v)==hidden
   assert hidden==(j!=a['selected']);counts['hidden']+=hidden;counts['all']+=1
 assert pair[0]==pair[1];counts['pairs']+=1
assert counts==dict(hidden=1718,all=2198,pairs=240);print('Reconstructed',dict(counts))
b=('\n'.join(lines)+'\n').encode()
if sys.argv[1]=='stage':
 with open('items.tsv','xb') as f:f.write(b)
else:assert P('items.tsv').read_bytes()==b
