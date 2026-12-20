"""Direct kernel tests on preselected shapes: all four questions; one inner round.
Write Lean obligations, indexed by schedule and packet hash. No solver proofs trusted.
"""
import os,sys,time,subprocess,hashlib,re,resource,tempfile
from source import ROOT,sha,json
from eval import verify
D=ROOT

def show(r):
    return '⟨'+str(r[0])+',['+','.join('⟨'+','.join(map(str,z))+'⟩' for z in r[1])+']⟩'
def table(q):
    return list(map(show,zip(q['starts'],q['chain'])))

def build(t,k,data,verdict,broken=False):
    assert k==sha(data) and verify(data,verdict['answer'],verdict['packet'])
    rows=table(data);row=rows[0];rs='['+','.join(rows[1:])+']'
    s=data['starts'];m=data['classes'];n=s[-1]
    packet=verdict['packet'];intro=f'namespace R{t}\n'
    if 't' not in data:
        intro+=f'def first : Row := {row}\ndef tail : List Row := {rs}\n'
        # For the negative test, claim instead no drop in presence of a witness or vice versa.
        if not verdict['answer'] or broken:
            bit='false' if broken and not verdict['answer'] else 'true'
            prop=f'checkBox first tail {n} {m} = {bit}'
        else:
            x,y=packet
            prop=f'({x}+1 < {n}) ∧ ({y} ≤ {m}) ∧ fee (select first tail) ({x}+1) {y} < fee (select first tail) {x} {y}'
    else:
        i=data['block'];lo=s[i];hi=s[i+1]-1;target=data['t']
        intro+=f'def selected : Row := {rows[i]}\n'
        if not verdict['answer']:
            cuts=packet if not broken else [hi+2]+packet[1:]
            intro+=f'def packet : List Nat := {cuts}\n'
            prop=f'({lo} ≤ {hi}) ∧ packet.length = {m+1} ∧ validCuts selected {hi} {target} packet 0 = true'
        else:
            x,y=packet
            prop=f'({x} ≥ {lo}) ∧ ({x} ≤ {hi}) ∧ ({y} ≤ {m}) ∧ within selected {y} {x} = {target+int(broken)}'
    return intro+f'theorem checked : {prop} := by decide +kernel\n#print axioms checked\nend R{t}\n'

def compile_panel(panel,kind,shape,items):
    wrong=kind=='bad'
    seen=set();index=[];text='import ladder.Check\nopen Schedule\nset_option maxRecDepth 30000\n'
    for t,(r,d) in enumerate(items):
        q=r['q'];key=(q['objective'],d['answer']);assert key not in seen;seen.add(key)
        index.append(dict(ns=f'R{t}',line=text.count('\n')+1,id=r['id'],packet=sha([d['answer'],d['packet']])))
        text+=build(t,r['id'],q,d,wrong)
    assert len(seen)==4
    file=panel+'-'+kind+'-'+'-'.join(map(str,shape))
    with tempfile.TemporaryDirectory(dir=D) as td:
        p=ROOT.parent;src=td+'/Tests.lean';open(src,'w').write(text)
        before=resource.getrusage(-1)
        proc=subprocess.run([os.environ.get('LEAN',str(__import__('pathlib').Path.home()/'.elan/bin/lean')),'-j1','-DwarningAsError=true',src],env=dict(os.environ,LEAN_PATH='.'),text=True,capture_output=True,timeout=160)
        after=resource.getrusage(-1);cpu=after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime
        stdout=proc.stdout
        if wrong:
            lines=[int(k) for k in re.findall(r'Tests.lean:(\d+):\d+: error[^:]*: ',stdout)]
            assert proc.returncode==1 and len(lines)==4 and all(i['line']<=z<i['line']+5 for z,i in zip(lines,index)),(lines,stdout[:450])
            assert not re.search('unexpected|unknown|heartbeats|invalid |failed to synthesize|already been|ambiguous|expected token|recursion depth',stdout,re.I),stdout[:300]
        else:
            assert proc.returncode==0 and stdout.count('does not depend on any axioms')==4,(proc.returncode,stdout[:500],proc.stderr[:120])
        print(panel,file,cpu,after.ru_maxrss)
        with (D/(file+'.json')).open('x') as f:json.dump(dict(source=sha(text),index=index,stdout=stdout,cpu=cpu,rss=after.ru_maxrss),f)

if __name__=='__main__':
    panel,mode=sys.argv[1:]
    raw=json.loads((D/(panel+'.questions')).read_text())
    checks={v['id']:v for v in map(json.loads,(D/(panel+'-cut.jsonl')).read_text().splitlines())}
    selected={'train':[[2,1,20,1,2],[5,4,1800,5,2],[9,9,1800,5,2]],
              'test':[[3,2,35,2,2],[6,5,2500,9,2],[13,11,2500,9,2]]}
    assert mode in ('bad','0','1','2')
    shape=selected[panel][0 if mode=='bad' else int(mode)]
    compile_panel(panel,mode,shape,[(r,checks[r['id']]) for r in raw if r['shape']==shape])
