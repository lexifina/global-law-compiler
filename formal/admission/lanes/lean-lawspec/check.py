from pathlib import Path as P
import collections as C, re,json,hashlib,subprocess,sys,os,tempfile,shutil
assert __debug__
e=P('evidence'); s=e/'src'; t=e/'challenges'
def lines(f):return f.read_text().splitlines()
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for d,f in [(e,'source.sha'),(s,'../extra.sha')]: subprocess.run(['sha256sum','-c','--quiet',f],cwd=d,check=True)
mods={x.stem for x in P('src').glob('*.lean')}; apps=lines(e/'modules'); names=lines(P('names'))
assert len(mods)==21 and len(apps)==12 and len(names)==100
assert set(lines(s/'kernel.log'))=={'replaying '+m for m in mods}
assert len(lines(s/'kernel.log'))==21
for m in apps+['Extra']:assert lines(s/(m+'.checked'))==['replaying '+m]
for m in ['names','cases.tsv']: assert digest(P(m))==digest(e/m)
for m in mods: assert digest(P('src',m+'.lean'))==digest(s/(m+'.lean'))
for f in s.glob('*.lean'):
    assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|extern|implemented_by|reduceBool|reduceNat)\b',f.read_text()),f
rows=[json.loads(x) for x in lines(e/'predictions.jsonl')]
assert len(rows)==548 and len({x[0] for x in rows})==548
with tempfile.TemporaryDirectory() as temp:
    d=P(temp); (d/'src').mkdir()
    for f in ('generate.py','cases.tsv','names'):shutil.copy(e/f,d/f)
    subprocess.run([sys.executable,'-B','generate.py'],cwd=d,check=True)
    for f in [*d.glob('*.in'),d/'predictions.jsonl',d/'modules',*d.glob('src/*.lean')]:assert digest(f)==digest(e/f.relative_to(d))
# Compare stored axiom reports exactly, including absence of unexpected names
for group,files,want in [ ('audit',['Audit'],names+['Facts.sent','Facts.allSent','Delivery.exactReply']),('held',apps,['Uses.'+k for k,m,qs,tag,b in rows if tag=='held']),('extra',['Extra'],['Juris.mut_replay_spec']+['Checks.'+n for n in 'keepState keepTrace empty order failed shape'.split()]) ]:
    raw=''.join((s/(m+'.ax')).read_text() for m in files)
    entries=re.findall(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",raw)
    assert [k for k,a in entries]==want,(len(entries),entries[:1])
    a=C.Counter(x.strip() for k,ax in entries for x in ax.split(',') if x)
    assert not set(a)-{'propext','Quot.sound','Classical.choice'}
    print(group,len(entries),dict(a))
arc=lines(P('archive.bits'));held=[r for r in rows if r[3]=='held']
assert arc==[k+'\t'+b for k,m,qs,tag,b in held]
assert lines(P('cases.tsv'))==['\t'.join([k,m,*qs]) for k,m,qs,tag,b in held]
print('predicted',dict(C.Counter(r[3] for r in rows)),dict(C.Counter(r[4] for r in rows)))
print('held',dict(C.Counter((m,b) for k,m,qs,tag,b in held)))
for lab in 'clean polarity prefix empty reverse keep'.split():
    changes=C.Counter(); n=0
    for m in ['week','cal','band','seq']:
        f=s/(m+'.out') if lab=='clean' else t/(lab+'.'+m)
        out=lines(f);sub=[r for r in rows if r[1]==m]
        assert out.pop()==f'end {m} {len(sub)}' and len(sub)==len(out)
        assert lines(e/(m+'.in'))==['@ numeric-projection']+[' '.join([k,*qs]) for k,_,qs,_,_ in sub]
        for (k,_,qs,tag,b),l in zip(sub,out):
            pred=b
            if lab=='polarity' and b.isdigit():pred=b.translate(str.maketrans('01','10'))
            if lab=='reverse' and b.isdigit():pred=b[::-1]
            if lab=='empty' and not qs:pred=''
            if lab=='prefix' and b=='!packet':
                pred={'batch4':'0','batch6':'1'}.get(k.split('_')[-1],'')
            assert l==f'{k} {pred} {m} edition=formal-bulk-v2/snapshot/numeric-projection day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked',(k,pred,l)
            if b!=pred:changes[tag]+=1
            n+=1
    print(lab,n,sum(changes.values()),dict(changes))
u='?unbound print order or edition';v='?separate reading required'
assert json.loads((t/'page.log').read_text())==['8',u,u,v,'6','10',v,'5','8',u,u,u,'?x','!y']
assert lines(t/'rewrite/result')==[m+' 0' for m in 'Main DispatchTheorems Facts FactsTheorems Reply Delivery'.split()]
hits={}
for f in t.glob('*.json'):
    for k,errs in json.loads(f.read_text()).items():
        [name]=[x for x in names if x==k or x.split('.')[-1]==k]
        assert name not in hits
        hits[name]=errs
assert set(hits)==set(names) and [k for k in hits if not hits[k]]==['Juris.replay_spec']
print('page 14, rewrite 6, diagnostic 99, no diagnostic 1 (Juris.replay_spec)')
