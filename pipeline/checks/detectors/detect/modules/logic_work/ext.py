from pathlib import Path
import sys,json,hashlib,collections
sys.path.insert(0,'..');from joint_guard import reject
from policy import allow,linked
from idex import tag
load=lambda n:json.load(open(n));xs=load('dispatch.json')+load('late.json');ids={**load('selected.ids'),**load('post.ids')};quotes={d['tag']:d for d in load('selected.quotes')+load('post.quotes')};page={d['tag']:d for d in map(json.loads,open('compared.jsonl')) if d['found']}
names={'nd-01':'Amendment direction in a short title','nd-02':'Calendar unit in a counting phrase','nd-03':'Clock marker in a night period','gaps':'Unallocated boundary between bands','impossible':'Empty range of seniority','na-03':'All or any in parallel languages'}
results=[];hash256=lambda t:hashlib.sha256(t.encode()).hexdigest()
for i,d in enumerate(xs):
 t=d['tag'];k=d['k'];w=d['words'];key=ids.get(t);h=quotes.get(t,{});web=page.get(t,{});exact=h.get('mode')=='exact';f=d['source']=='factresults.json';pair=d['part']=='pairs';g='broad' in d['source'];p=d['position'];
 assert tag(d)==t and allow(d) and linked(d) and not reject(d) and not d.get('hold')
 assert d['b']-d['a']==len(w) and d['evidence'][p:p+len(w)]==w
 assert pair or key and w in key['snippet']
 # A verified retained copy is stricter than validating merely an indexed provision.
 ver=bool(not pair and key and exact)
 r={a:d[a] for a in 'cc level lang act prov words url why tag group k unit part a b sha'.split()};r.update(key=t,src=t,status_before='flag',family='Logic',kind=names[k],method=['comparison'] if pair else ['script'],detector='logic.'+('fact_band' if f else 'aligned' if pair else k),version='2' if f else '1.0' if pair or d['source']=='pilot.nd-03' else '1.1',evidence=hash256(w),verified=ver,conflict=False,limited=True,cliphash=hash256(d['clip']),questionhash=hash256(d['why']),holdReason='Pending human review of alternative interpretations, exceptions and layout; wording on retained copy only',verification={'index':bool(key),'held':h.get('mode'),'source_hash':h.get('source_hash'),'page':web.get('sha256')})
 r.update(detail=names[k],family='Implementation' if pair else 'Logic',kind='Language differences' if pair else 'Gaps and overlaps in ranges' if k=='gaps' else 'Contradictions',trace='modules/logic_work/'+('dispatch' if i<58 else 'late')+'.json#'+t,verified=bool(key),limited=bool(not ver),holdReason='' if ver else 'Indexed wording only or translation, not matched in retained source context')
 if t=='logic-89b709df5b12ca016773':
  r.update(limited=True,conflict=True,holdReason='Section 5.12(A) provides a qualifying residential-use path and section 5.12(B) residual review; table alone incomplete')
 import scopes;scopes.check(i,r)
 results.append(r)
assert len(set(d['tag'] for d in results))==len(results)
Path('ext.new').write_text(json.dumps(results,ensure_ascii=False));Path('ext.new').replace('ext.json');print(len(results),collections.Counter((r['k'],r['verified']) for r in results))
