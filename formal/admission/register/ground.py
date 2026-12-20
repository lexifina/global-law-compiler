"""Run from work, with proofs/env. Check projected exercises, not applicability."""
import hashlib,json,gzip,re,html,time,subprocess,sys,collections
from pathlib import Path as P
b=P('proofs/register');base=P('/data/lint/corpora');sh=lambda x:hashlib.sha256(x).hexdigest()
def span(p,v):
 s=p.read_bytes();v=v.encode();i=s.index(v);assert s.count(v)==1
 return dict(path=str(p),sha=sh(s),start=i,end=i+len(v),span=sh(v))
a={str(x['id']):x for x in map(json.loads,open(b/'anchors.jsonl'))}
for k,vals in [('0',['14 جويلية 2009']),('2',['501-550','550-600']),('20',['91-135 3*','136-180 4*'])]:
 x=a[k];s=P(x['path']).read_bytes();part=s[x['start']:x['end']];assert sh(s)==x['sha'] and sh(part)==x['span'] and all(v.encode() in part for v in vals)
f=json.load(open(b/'seams.json'))['largeES']['source'];a['ES']=span(base/f['path'],'De 50.001 a 100.000 | 25');assert a['ES']['sha']==f['sha256']
a['vote']=span(base/'brazil-law/constituicao/art-047.md','maioria dos votos')
for c,cc in [('br','brazil'),('jp','japan')]:
 for sub in ['birth','rows']:
  p=P('macro')/sub/(c+'.gz');d=json.load(gzip.open(p));meta=dict(commit=d['version'].get('corpus_commit'),source=str(p),compressed=sh(p.read_bytes()))
  if sub=='birth':
   idx=165 if c=='br' else 11;_,s,_,path,*_=d['p'][idx];f=base/(cc+'-law')/path;assert f.read_text().strip()==s
   a[c]=dict(span(f,s),url=d['acts'][0][3],**meta,votes={})
   for v in ['v1','h1']:
    f=p.with_name(v);z,=[l.split()[:6] for l in f.read_text().splitlines() if l.startswith(c+' ')];assert int(z[-1])==idx and z[1:4]==(['1111','1111','0'] if c=='jp' else ['0000','0000','1']);a[c]['votes'][v]=[sh(f.read_bytes()),z]
  else:
   row={x[0]:x for x in d['p']};prefix=('constituicao' if c=='br' else 'constitution/1946')+'#art:'
   for m,n,i0,v0 in ([(142,37,1178,'art. 37, inciso XVI'),(37,142,8715,'arts. 42 e 142')] if c=='br' else [(35,33,49,'第三十三条')]):
    u,w=prefix+str(m),prefix+str(n);_,s,_,path,*_=row[u];f=base/(cc+'-law')/path;t=f.read_bytes();assert t.decode().strip()==s and t.startswith(s.encode());assert w in row
    i,j,v,=[(i,j,v) for x,y,_,_,i,j,v in d['c'] if (x,y,i)==(u,w,i0)][0];assert s[i:j]==v==v0
    a[str(m)]=dict(path=str(f),sha=sh(t),start=len(s[:i].encode()),end=len(s[:j].encode()),span=sh(v.encode()),edge=[u,w],quoted=v,**meta)
  del d
h,p=P('macro/un.sha').read_text().split();t=P(p).read_bytes();assert sh(t)==h;r=json.loads(t.splitlines()[39]);f=P(r['source']['held_snapshot']);s=f.read_bytes();assert sh(s)==r['source']['sha256']
for country,c,when in [('Brazil','BR','25 Mar 1965'),('Japan','JP','8 Jun 1964')]:
 d,=[w['fields'] for w in r['applicability'] if w.get('iso_alpha2')==c];assert d[1]['value_as_published']==when and d[1]['column_as_published'].startswith('Ratification')
 v,=[v for v in re.findall('<tr.*?</tr>',s.decode(),re.I|re.S) if ' '.join(html.unescape(re.sub('<[^>]+>',' ',v)).split())==' '.join([country,d[0]['value_as_published'],when])]
 a[c]=dict(span(f,v),source=r['source'],receipt=[p,h,40],values=d)
extra={
 'cycleCert_sound':'[(142,37),(37,142)] 142 37 [1] (by decide)',
 'endCert_sound':'[(35,33)] 35 33 [0] [35] (by decide)',
 'loop_yes':'[(142,37),(37,142)] 142 37 [1] (by decide) (by decide)',
 'chain':'(path_yes [(142,37),(37,142)] 142 37 [0] (by decide)) (path_yes [(142,37),(37,142)] 37 142 [1] (by decide))',
 'extend':'(a:=33) (b:=35) (path_yes [(35,33)] 35 33 [0] (by decide))',
 'loop_no':'[(35,33)] (fun i => -i) (by decide)',
 'path_yes':'[(35,33)] 35 33 [0] (by decide)',
 'path_no':'[(35,33)] 33 35 (fun i => decide (i = 33)) (by decide)'}
groups=[
('0','weekday_spec boundaries checked','July 14 2009 and month/year, Tuesday code 1, negative comparison sign. Month shape or consistency only; no test of the conversion from characters or of epoch.'),
('2','fit_time robust_lead finite_readings missing_fact tie_criterion','501–550 and 550–600 projected onto closed numbers; vary inclusion of 550, permit only inclusive for robust; scores = cutoff. Neither time nor voting claims.'),
('20','steady left_shift swallow_spec part_pair component_core inconsistent_subset','91–135 and 136–180 as closed integers; exclusive successors for half-open encodings. Point 134 inside; sometimes independent indices, sometimes same. No claim about units.'),
('20','rup_spec replay_spec from_trace from_state fixed_local representative least_closed','Boolean projection of first upper bound vs second lower bound: bit for ≤135, first row forces true, second false. Or seed 135 as closure. Local rules and test traces chosen, not printed.'),
('20','path_sound negative_cycle eliminate_all sum_negative time_no time_yes','Bounds graph, coordinate 1, origin 0, upper 135 and reverse bound −136: same position would conflict. Not actual dates.'),
('vote','overOthers','Art.47 strict comparison flag; 4 out of 6 votes hypothetical, attendance, bodies and exceptions outside.'),
('ES','paired rounded','25 seats at stated boundary. Hypothetical increment by one unit of the formula. Not an eligibility or rounding decision.'),
('142 37','cycleCert_sound loop_yes chain','Article-number graph of reciprocal citations ONLY; neither active dependencies nor a legal inconsistency.'),
('35','endCert_sound extend loop_no path_no path_yes','One citation only. Negative results relative to that list, not whole code. Live set [35] and added reverse edge for extension hypothetical. Art 33 EXISTS.'),
('br jp','insured','Profile zero in two supplied vote files: JP descent + BR place both yes, swapped both no. Constant response independently of the other rule assumed. Not checked law.'),
('JP BR','robust_criterion criterion_suffices survivor relay_bound exact_criterion','Two marked fields, UN III-3; restrict to these countries and chapter III only; shared predicate constant even on diagonal, zero losses. No status or effect inferred.')]
D=json.load(open(b/'strictdrop.json'));ds=json.load(open(b/'dropsummary.json'));s=(b/'StrictDrop.lean').read_bytes();assert sh(s)==ds['sha'] and ds['rc']==0;ll=s.decode().splitlines();ins={};G={};ids={}
for key,facts in D.items():
 name=key.split(':')[-1];z=next(iter(facts.values()));lo,hi=z['block'];keys,note,=[(k,n) for k,l,n in groups if name in l.split()][0];assert sh(P(key.split(':')[0]).read_bytes())==z['source']
 ids[key]=lines=[j for j in range(lo,hi+1) if (ll[j-1].startswith('example := '+name+' ') if name!='replay_spec' else ll[j-1].startswith(('example : replay ','example : known ')))]
 assert len(lines)==(2 if name in ('insured','replay_spec') else 1),(key,lo,hi,lines)
 if name in extra:ins[lines[0]]='example := '+name+' '+extra[name]
 G[key]=dict(source=[a[k] for k in keys.split()],reading=note,kind=('separately; joint impossible intentionally' if name=='replay_spec' else 'joint application on projection'),old=lines)
out=[];idx={}
for j,l in enumerate(ll,1):
 out.append(l)
 if j in ins:out.append(ins[j])
 idx[j]=len(out)
for k,g in G.items():g['lines']=[idx[j] for j in ids[k]];g['start']=[out[j-1] for j in g['lines']]
assert len(G)==59 and len(ins)==10
p=b/'Ground.lean';p.write_text('\n'.join(out)+'\n');h=sh(p.read_bytes());print(len(G),len(ins),h,flush=True)
if '--run' in sys.argv:
 t=time.monotonic();q=subprocess.run(['bash','-c','source proofs/env; lean35 proofs/register/Ground.lean'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=142);dur=time.monotonic()-t
 (b/'Ground.log.gz').write_bytes(gzip.compress(q.stdout,mtime=0));print(q.returncode,round(dur,4),[l[:180] for l in q.stdout.decode().splitlines() if 'error' in l][:6]);assert q.returncode==0 and b'sorry' not in q.stdout
 meta=dict(seconds=round(dur,4),sha=h,log=sh(q.stdout),examples=sum(len(g['lines']) for g in G.values()),projections=58,separate=1,graph=len(ins),rc=q.returncode)
 for name,obj in [('ground',G),('groundsum',meta)]:
  t=b/(name+'.json.new');t.write_text(json.dumps(obj,indent=1,ensure_ascii=False));t.replace(b/(name+'.json'))
