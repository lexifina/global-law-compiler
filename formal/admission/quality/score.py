"""Frozen proof-audit inventory; quality v3, no inference of admission. Recheck immutable receipt links."""
import collections,datetime as dt,hashlib,json,os,sys
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
from q import assess
from q3 import assess3,sealed3,POINTS,VERSION
pa.set_cpu_count(1);pa.set_io_thread_count(1)
R=Path('register') if Path('register').exists() else Path('../register')
PIN={'digitspointer.json':'797202c4be705607833b6d760f84485dabbf687878f73bd2cf54452d33a7c912','../repair/overlay2.json':'598a8192109140a3593deb1bdb3810e9893b5760074e32da93b13b94e5afc1ff','audit.parquet':'366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541',
 'tiers.parquet':'ad8b25eca577ded4fb9c8ac7725ffaf000070996fd3ff389a52cbbd261de4614',
 'r37.json':'0184d7b90da58c1b9ad65446e42b1ebaabfa89353d52a4cfc0688b14fcf40af4'}
H=lambda x:hashlib.sha256(x).hexdigest()
def load(f):
    d=(R/f).read_bytes()
    if H(d)!=PIN[f]:raise RuntimeError(f+' changed; review before using')
    return json.loads(d) if f.endswith('.json') else pq.read_table(pa.BufferReader(d),use_threads=False).to_pylist()

PIN.update({'results8/lists.log': 'cd16a83941d8afe2c5aa36527d00a3cb5a4382f99b8a5a3f023656cd22dbf705', 'results8/omission.log': '7428d5c8ef96692749145ab65683567a0713a5686b89b6d62933a04cc895d6b5', 'results8/duplicate.log': 'cc484b6eedf269d646b912f6889b7a7d0c73f8fda5dfb66a21f08a7578799c00', 'results8/jump.log': '648282f69e632cabd3a56d51f4b4c59014c335cb5888f179bf45bb1176bb226f', 'results8/adjacent.log': 'ea7b31a285114f1f491d6d7bfcf9cd6806b8b14ad15ff80eeef42c168c09edf5', 'results8/absent.log': '312ac7f80ba0968eaead33c76058fe2afce353154f88f059e20460687b1e1f8d', 'results8/doubled.log': 'cab2bfd8a2d97bd13f8c0871a263ce3ae9a6ab7108ec49194ac00b603c59a9c8', 'results8/omitted.log': '635a5048ba7dec3cbf225cca076ee525ceb5be320cd2fc6fa34fcb1218eacc36'})

def record(x):
    return H(json.dumps(x,sort_keys=True,separators=(',',':')).encode())

def row(i,k,f,codes,original,route,checks,source,evidence):
    r=assess3(k,checks,codes)
    if r!=sealed3(k,assess(k,checks,codes)):raise RuntimeError('reducer disagreement')
    points=r.pop('points')
    return dict(id=i,kind=k,family=f,strength=route,**r,points={n:points.get(n) for n in PARTS},
                original=sorted(original),remaining=sorted(codes),verified=sorted(j for j,v in checks.items()if v is True),
                inventory=source,evidence=evidence)
PARTS=sorted(set().union(*[set(v) for v in POINTS.values()]))

def legacy():
    raw=load('audit.parquet');ledger=load('tiers.parquet');index={x['id']:x for x in ledger}
    if len(index)!=len(ledger) or len(ledger)!=10467:raise ValueError('bad partition')
    ds=load('digitspointer.json');tokens={u['id']:u for u in load('../repair/overlay2.json')}
    if len(tokens)!=ds['counts']['cases'] or ds['files']['proofs/repair/overlay2.json']!=PIN['../repair/overlay2.json']:raise ValueError('overlay')
    for v in raw:
        if v['kind']=='family':continue
        k=v['kind'].lower();i=v['id'];t=index.pop(i);c=t['remaining'];f=v['family'];e=json.loads(v['evidence'])
        if sorted(v['codes'].split())!=t['original'] or f!=t['family']:raise ValueError(i)
        ok={'unique':t['group'] in {'solver','single_law','general'} and 'L009' not in c and v['grade']!='archive'}
        route=''
        # Do not make up positive clearances from the absence of an L-code.
        if k=='z3':
            route={'plain':'plain','timing':'timing','solver':'unverified'}[t['group']]
            if f.startswith('kit:'):
                y=e['lift'];ok['L012']=y['box']=='sat' and y['passed'] and y['ok'] and 'L012' not in c
                # SAT on query intersection implies a background witness only with replayed model.
            elif e.get('box')=='sat' and 'L012' not in c:ok['L012']=True
        elif k=='lean':
            a=e['attacks'];ok['axioms']=a['clean'] and set(a['axioms'])<={'propext','Classical.choice','Quot.sound'}
            ok['no_sorry']=ok['axioms'];ok['L012']=False
            # Ground.lean includes projections and one split application, not all joint witnesses.
            g=a.get('grounding',{});ok['witness']=g.get('kind')=='joint application on projection' and bool(g.get('start'))
        else:raise ValueError('kind')
        digit=tokens.pop(i,None)
        if digit and (k!='z3' or 'L017' not in c or route!='plain'):raise ValueError('plain transcription scope')
        # No full L014 clearance: only literal digit groups at supplied slots.
        line=row(i,k,f,c,t['original'],route,ok,'audit.parquet',record([v,t,digit,ds] if digit else [v,t]))
        line['digits_only']=bool(digit);yield line
    if tokens:raise ValueError('unmatched overlay')
    if index:raise ValueError('missing items')
    for v in load('r37.json'):
        yield dict(row(v['id'],'lean','unreviewed',[],[],'',{},'r37.json',record(v)),digits_only=False)

def summary(rows):
    out={};C=collections.Counter
    for k in ('z3','lean'):
        s=[x for x in rows if x['kind']==k];n=len(s)
        out[k]=dict(held=n,scored=n,excellent=sum(x['excellent'] for x in s),mean=round(sum(x['q'] for x in s)/n,3),
          top_defects=dict(C(a for x in s for a in x['remaining']).most_common()),
          original_defects=dict(C(a for x in s for a in x['original']).most_common()),
          gates_failed_or_unverified=dict(C(a for x in s for a in x['failed']).most_common()),
          by_inventory=dict(C(x['inventory']for x in s)),q_distribution=dict(C(str(x['q'])for x in s)))
        if k=='z3':
            out[k]['by_diagnostic']=dict(C(x['diagnostic'] for x in s))
            out[k]['by_strength']=dict(C(x['strength']for x in s))
    return out
def integrate8(d):
    # Juris.stream.v1 exact signals from proof-audit gate8.py; audit stays vetoed by open codes in q.
    for f in PIN:
        if not f.startswith('results8/'):continue
        raw=(R/f).read_bytes()
        if H(raw)!=PIN[f]:raise ValueError('receipt changed')
        z=json.loads(raw);i=z['id'];old=d[i];e=z['evidence'];ok=z['result']=='PASS'
        if old['inventory']!='audit.parquet' or old['kind']!='lean' or z['profile']!='Juris.stream.v1' or z['manifest']!='790149691f4845f6542ba3eb1b3a4c57472b94d6d6d9414cf57b28b1b1438e41':raise ValueError(f)
        if sorted(old['remaining'])!=sorted(e['historicalCodesClosed']) or z['codes']!=([] if ok else ['L002','QUALITY']):raise ValueError(i)
        checks=dict.fromkeys('L001 L002 L003 L004 L005 L006 L012 L015 L016 witness fault audit unique no_sorry axioms no_native general faithful necessary runs kernel'.split(),True)
        checks.update(L002=ok,substantive=ok);c=[] if ok else ['L002']
        if assess('lean',checks,c)!=z['quality'] or ok!=z['quality']['excellent']:raise ValueError('receipt reducer mismatch')
        d[i]=dict(row(i,'lean',old['family'],c,old['original'],'',checks,old['inventory'],record([old['evidence'],PIN[f]])),digits_only=False,receipt=f)


CHANNELS={
 'F': ('8e28d74da075df17b17cf0fdb51ca7793b34a119c0310096d824e34925ea97ae',
       '5ce9fa87233f68a277cfd6ac79a7540d00e1a04daf8dcb7da3aed433b40922bb',
       'f7ab54c4770e400dd9e5ec76163f189fd2bfe974a93e9061efbfde3ea7232491',
       'FrontProof.lean:RuleSpan.front','RuleSpan.F.v1'),
 'V': ('1e16dcc9ad92410b114af87036884b8bd0eee1c6cf30b952ec67aab301d09b08',
       '7aad65fd00f06bdcb11ae03782410d213ab500ff66418fb419177fd6d4c8074b',
       '42505bdc94d5ce1968ddac28b59feb11c2dbc507b2e78f73106a00971eda4d7c',
       'MaskProof.lean:RuleSpan.mask','RuleSpan.V.v1'),
 'S': ('316fd3fcf37c970466846b47ef4135953604e52a3ab63f5962f902b461a4e02a',
       '3ed09c654e999c0830a7a2701b784af313710361e9562cb858fe6e3148f656e6',
       '9e0a47d349241dd1ea7fda0a00662b77aeac1e70a7e5d9c2c792982dbcd9c474',
       'SpanProof.lean:RuleSpan.span','RuleSpan.S.v1'),
}

def require(cond,msg):
    if not cond:raise ValueError(msg)

def channels(d):
    for name,(h,p,m,file,profile) in CHANNELS.items():
        a='admissions'+name+'.sha';f='admissions'+name+'.parquet';PIN.update({a:h,f:p})
        seal=(R/a).read_bytes();require(H(seal)==h,a)
        pinned={path:digest for digest,path in (line.split() for line in seal.decode().splitlines())}
        require(pinned['proofs/register/'+f]==p,f);items=load(f);require(len(items)==10,f)
        for j,t in enumerate(items,1):
            i='proofs/standard/'+file+f'{j:02d}';r=f'results{name}/{j:02d}.log';tag='proofs/register/'+r
            raw=(R/r).read_bytes();z=json.loads(raw);w=z['evidence']
            require(H(raw)==pinned[tag]==t['receipt_sha'] and t['receipt']==tag and json.loads(t['evidence'])==z and
                    z['claim']==t['claim_sha']==pinned[t['claimcard']] and z['manifest']==m and z['profile']==profile,i)
            held=name=='V' and j==8
            codes=['L005'] if held else []
            require(i==t['id']==z['id'] and i not in d and t['kind']=='Lean' and (t['codes'] or '')==','.join(codes) and
                    z['codes']==(codes+['QUALITY'] if held else []) and t['applications']==w['applied']==105 and
                    z['result']==('FAIL' if held else 'PASS'),i)
            checks=dict.fromkeys('L001 L002 L003 L004 L005 L006 L012 L015 L016 witness fault audit unique no_sorry axioms no_native substantive general faithful necessary runs kernel'.split(),True)
            if held:checks.update(L005=False,witness=False,audit=False)
            require(assess('lean',checks,codes)==z['quality'] and t['q']==z['quality']['q']==(0 if held else 100),i)
            d[i]=dict(row(i,'lean',t['family'],codes,codes,'',checks,f,record([t,h,p,m])),digits_only=False,receipt=r)

PIN.update({'../repair/route4.gz':'97f41872ef7fea142049778468cec1f63f281f5d8ea1bbec9a04e3d2ab64ce57',
            '../repair/direct6.gz':'a0f60646aa0c9537de90b83966312adfb0204a7e80578b14615fdac6b3992e7e'})

def route(d):
    import gzip
    def read(name,n):
        key='../repair/'+name+'.gz';u=(R/key).read_bytes();require(H(u)==PIN[key],key)
        arr=[json.loads(line) for line in gzip.decompress(u).splitlines()];idx={v['id']:v for v in arr}
        require(n==len(arr)==len(idx),key);return idx
    a=read('route4',9239);b=read('direct6',711)
    require(len(a.keys() & b.keys())==60,'overlap')
    for x in d.values():x['diagnostic']=x['query']=None
    for v in load('audit.parquet'):
        if v['kind']!='Z3':continue
        i=v['id'];x=d[i];f=v['family'];e=json.loads(v['evidence']);u=a.pop(i,None);y=b.pop(i,None)
        if not u and not y:
            require(x['strength']=='timing',i);x['diagnostic']='timing';continue
        for t in [u,y]:
            if t:require(t['statement_sha']==H(v['statement'].encode()) and t['family']==f,i)
        if f.startswith('kit:'):
            statuses=[e['attack']['both']];require(statuses==[e['lift']['second']]==[e['lift']['fixed']],i)
            require(u['reported']==e['attack']['global_hit']==((statuses[0]=='sat')!=(f=='kit:impossible')),i)
        else:
            statuses=[s['status'] for s in e['double']];require(statuses==[s['second']for s in e['double']],i)
            if f.startswith('single:'):
                require(y['reported']==e['answer']==e['python'] and statuses==[z['status'] for z in e['attacks']],i)
            elif f.startswith('detect:'):
                require(u['reported']==e['b']==(statuses==['unsat']) and statuses==[e['answer']],i)
            else:require(statuses==[e['r']],i)
        if u:require([u['query']]==statuses and u['prior_L017']==('L017'in x['original']),i)
        if y:require(y['status']==statuses and y['codes']==v['codes'],i)
        require(all(k in ['sat','unsat'] for k in statuses) and statuses,i)
        x['diagnostic']='withheld' if f.startswith('detect:') else 'deck' if f.startswith('single:') else 'plain'
        x['query']=statuses;x['evidence']=record([x['evidence'],u,y])
    require(not a and not b,'diagnostic inputs')

BEFORE='7de777d031aea40dda5e7cd38afd9e26a2f14f3a7acbe13739315b1725c8da92'
STD3='75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110'
DELTA3='f2027651c111d838eaff6415f98d117ec5e90a115d76603e7a829e3bdefd0ca9'
REVIEW='af86a489b6c991326a0cae4de04bc5eb97ce00abe19fd7b38d4113b10f930d78'
STANDARD='596de8905d8508441448c5f1878486cd6c20dd24e8e0c6cf7aad410fd0d37129'
DELTA='d02c4cc66b77069fe38bf409fdb780a566231cba2c4d0b33109acf9706177738'
def compare(rows):
    raw=Path('before-v3.parquet').read_bytes();require(H(raw)==BEFORE,'v2 base')
    tab=pq.read_table(pa.BufferReader(raw),use_threads=False).to_pylist();idx={v['id']:v for v in tab}
    require(len(idx)==len(tab)==11180,'v2 IDs')
    for x in rows:
        i=x['id'];v=idx.pop(i,None);require(x['q']<=x['v2_q']<=x['v1_q'] and x['version']=='v3',i)
        require(x['excellent']==(x['q']>=80 and not x['failed']),i)
        if not v:continue
        require(v['version']=='v2' and v['q']==x['v2_q'],i)
        require(x['q'] in (0,85) and x['q']==max(0,v['q']-5),i)
        for k in v:
            if k not in ['q','version','points']:require(v[k]==x[k],i+' '+k)
    require(not idx,'missing v2 items')

def publish():
    require(H(Path('STANDARD.v2.md').read_bytes())==STANDARD and H(Path('q2.py').read_bytes())==DELTA,'v2')
    require(H(Path('STANDARD.v3.md').read_bytes())==STD3 and H(Path('q3.py').read_bytes())==DELTA3 and H(Path('review.py').read_bytes())==REVIEW,'v3')
    rows=list(legacy());n=len(rows)
    if len({x['id'] for x in rows})!=n or n!=11160:raise RuntimeError('inventory mismatch')
    for x in rows:
        if x['q'] or not {'audit','fault'}<=set(x['failed']):raise RuntimeError('absent hostile review')
        x['receipt']=None
    d={x['id']:x for x in rows};integrate8(d);channels(d);route(d);rows=list(d.values())
    compare(rows)
    tab=pa.Table.from_pylist(rows);tmp='quality.parquet.new';pq.write_table(tab,tmp,compression='zstd')
    check=pq.read_table(tmp,use_threads=False).to_pylist()
    if rows!=check:raise RuntimeError('readback')
    os.replace(tmp,'quality.parquet');j=summary(rows)
    examples=[dict(kind='lean',plain='On a yes/no function, a test for not having exactly one fixed point. Missing independent admission.',q=0,country=None,provision=None,id='formal-bulk/Replay.lean:nonunique_spec')]
    for v in load('audit.parquet'):
        if v['family']=='kit:limits' and v['kind']=='Z3':
            q=json.loads(v['evidence'])['record']['question'];doc=q['doc']
            if doc.get('prov_id')=='constitutie/1991#art:23' and 'Some hit: False' in v['actual']:
                examples.append(dict(kind='z3',plain='No difference on a supplied range of hours. Not a verified legal comparison.',q=0,country=doc['cc'],provision=doc['prov_id'],id=v['id']));break
    examples.insert(0,dict(kind='lean',plain='On any two integer lists, the printed-number checker detects exactly a difference of membership, ignoring order and multiplicity. Not a legal interpretation.',q=d['formal/Juris/Finite.lean:lists_spec']['q'],country=None,provision=None,id='formal/Juris/Finite.lean:lists_spec'))
    out=dict(t=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),standard=VERSION,standard_sha256=STD3,q3_sha256=DELTA3,review_sha256=REVIEW,q2_sha256=DELTA,previous_sha256=BEFORE,**j,examples=examples,
      next='Check independent readings and paired controls on real population rules before admitting solver proofs.',
      scope='v3 no independent supplements yet: reserve 10 within search/general and 5 within structure/kernel; gates unchanged. Frozen proof-audit register plus 693 newer unreviewed Lean declarations in r37. Counts include tests and timings, not aggregates. Unverified is not a named solver strength. by_strength retains historical routing, not evidence of solver value. by_diagnostic separately matches frozen direct statement evaluations from proof-repair to stored statuses; no legal validation or gate clearance. Includes eight Juris.stream.v1 receipts and sealed RuleSpan channels matched by declaration; counts are general proofs, not examples or errors.',
      reviewed_transcriptions_only=load('digitspointer.json'),inventory=PIN,quality_sha256=H(Path('quality.parquet').read_bytes()),score_sha256=H(Path(__file__).read_bytes()),q_sha256=H(Path('q.py').read_bytes()))
    Path('quality.json.new').write_text(json.dumps(out,indent=1)+'\n');os.replace('quality.json.new','quality.json')
    for k in ('z3','lean'):print(k,j[k]['held'],j[k]['excellent'],j[k]['mean'],j[k]['q_distribution'])
    print(len(rows),out['quality_sha256'],j['z3']['by_diagnostic'])
if __name__=='__main__':publish()
