"""Frozen controls from the register projection; no law."""
from pathlib import Path as P
import gzip,json,hashlib,collections
H=lambda b:hashlib.sha256(b).hexdigest()
loads=lambda name:[json.loads(x) for x in P('../'+name).read_bytes().splitlines()]
def emit(name,b):
 if P(name).exists():assert P(name).read_bytes()==b
 else:
  with open(name,'xb') as f:f.write(b)
def dump(name,data):emit(name,b''.join((json.dumps(r,separators=(',',':'))+'\n').encode() for r in data))
assert __debug__
assert H(P('../manifest.jsonl').read_bytes())=='6cb9f88239c22c6593ebbd5c81fe750c092b2893a42f80c4423a3d8419190a6c'
assert H(P('../SHA256SUMS').read_bytes())=='6919835c29890d7e5a4c2ac99bfb9efe1eb12a6fb1c5dcd0405eb58a4acfadb5'
ids=P('../ids').read_text().splitlines();assert len(ids)==len(set(ids))==391
rows=json.load(gzip.open('../sources.json.gz'))['rows'];cards={};count=collections.Counter();groups={}
scope=['original_id\tcc\tfamily\tunit\tregister_codes\tcurrent_codes\tangle_review\tplanted\tmask_checks\tstatus\tdisposition\tplain_key']
for i,r,m,p,v,q in zip(ids,rows,loads('manifest.jsonl'),loads('plain.jsonl'),loads('reviews.jsonl'),loads('official.jsonl'),strict=True):
 assert i==r['id']==m['original_id']==p['id']==v['id']==q['id']
 assert m['cc']==r['cc']=='za' and q['family']=='kit:limits' and r['quality']==q
 assert q['remaining']==['L014','L017'] and q['version']=='v3' and q['q']==0 and m['status']=='retired'
 assert all(x in (0,None) for x in q['points'].values()) and m['points']==q['points']
 assert set(v['defects'])=={f'L{j:03d}' for j in range(1,20)} and len(v['angles'])==5
 assert m['plain_key']==p['key']==v['evidence'] and p['twin_flip'] and r['unit']==m['unit']
 scope.append('\t'.join([i,r['cc'],q['family'],r['unit'],'+'.join(q['original']),'+'.join(q['remaining']),'5/5','detected','16/16','complete','retired:plain',p['key']]))
 count[(' '.join(q['original']),r['unit'])]+=1
 l,h=r['domain'];a=r['rules']['a'][0][0]; b=r['rules']['b'][0][0]; assert l<a<h and l<b<h
 # Split by distinct numeric keys, not ID, so repeats cannot cross folds.
 fold='validation' if int(p['key'][:8],16)%3 else 'holdout'
 groups[p['key']]=fold
 def add(tag,A,B,X,Y,errors):
  token=H(('za-v1:'+i+':'+tag).encode())[:24];assert token not in cards
  cards[token]=([token,[l,h],A,B,X,Y],[token,i,fold,tag,errors])
 # Freeze mathematical controls separately from both reviewers. A,B are closed intervals.
 aa=[a,a]; bb=[b,b]; ll=[l,l]; hh=[h,h]
 add('original',aa,bb,[aa] if a!=b else [],[bb] if a!=b else [],[])
 add('clean-edge',aa,ll,[aa],[ll],[])
 add('clean-overlap',[l,a],[a,h],[[l,a-1]],[[a+1,h]],[])
 add('false-hit',aa,aa,[aa],[],['A'])
 add('lost-B',aa,ll,[aa],[],['B'])
 add('reverse',aa,ll,[ll],[aa],['A','B'])
 add('move-B',aa,ll,[aa],[hh],['B'])
 add('include-tie',[l,a],[a,h],[[l,a]],[[a+1,h]],['A'])
 add('false-negative',aa,ll,[],[],['A','B'])
emit('scope.tsv',('\n'.join(scope)+'\n').encode());dump('cards.jsonl',[cards[key][0] for key in sorted(cards)]);dump('key.jsonl',[cards[key][1] for key in sorted(cards)])
print('scope',len(ids),dict(count),'unique keys per fold',dict(collections.Counter(groups.values())),'cards',len(cards))
