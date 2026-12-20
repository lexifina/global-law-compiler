"""Two automated checks on shuffled input, no answer label shared.
From version directory with python3 -B validate.py. Writes to stdout only.
"""
import hashlib,json,re,sys,collections,itertools,random
from pathlib import Path as P
assert __debug__
def read(path):return P(path).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(o):return json.dumps(o,sort_keys=True,separators=(',',':')).encode()
def pin(f,h):
    raw=read(f);assert sha(raw)==h,f;return raw
smt=pin('induction.smt2','14901d74035379a240e5dbe57fd598bfc16fa358f67864eb14647a23aafb679d')
assert re.findall(rb'^; (.+)',smt,re.M)==[b'background',b'program',b'twin',b'no_first',b'ignore_flip']
result=pin('induction.out','20dac4800106f0bea2b48c21773308ad38bf2c8a4e1dfa5e31015fc5aedbfc20').decode()
assert re.findall('^(?:un)?sat$',result,re.M)==['sat','unsat','unsat','sat','sat']
plain=pin('../../tools/plain_circle_a1.py','62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6')
program={'__name__':'plain_module'};exec(compile(plain,'plain_circle_a1.py','exec'),program)

def replay():
    witnesses=[]
    models=re.findall(r'\(\(D #b(\d\d)\)\s+\(O #b(\d\d)\)\s+\(Y #b(\d\d)\)\s+\(N #b(\d\d)\)\s+\(invert (true|false)\)\)',result)
    for label,model in zip(['no_first','ignore_flip'],models,strict=True):
        d,o,y,n=[int(a,2) for a in model[:4]];f=model[4]=='true'
        diffs=[]
        for x,b in itertools.product([0,1],repeat=2):
            take=lambda mask:bool(mask&(1<<x))
            incoming=(b and take(d))^take(o)
            ref=1 if take(y) else 0 if take(n) else incoming^f
            alt=(0 if take(n) else ref) if label=='no_first' else (ref if take(y) or take(n) else incoming)
            if ref!=alt:diffs.append(dict(scenario=x,start=b,incoming=int(incoming),expected=int(ref),fault=int(alt)))
        assert diffs;witnesses.append([label,diffs])
    return witnesses

# Reviewer A: restricted forward bit-map program. Reviewer B: backward
# membership in the preimage of a proposed final value, no program import.
def forward(steps):
    ops=tuple(program['compile_step'](s) for s in steps)
    return program['compute'](ops)

def backward(steps):
    def returns(x,b):
        pre={b}
        for s in reversed(steps):
            if any(a<=x<=z for a,z in s['yes']):return 1 in pre
            if any(a<=x<=z for a,z in s['no']):return 0 in pre
            if s['otherwise']=='invert':pre={0,1}-pre
        return b in pre
    return tuple(tuple(b for b in [0,1] if returns(x,b)) for x in (0,1))

def control_bit(fs):return any(len(f)!=1 for f in fs)

def judge(func,batch,bit_only=False):
    out=[]
    for steps,claim,bit in batch:
        got=func(steps)
        out.append(control_bit(got)!=bit or (not bit_only and claim!=got))
    return out

def deck(rows,checks):
    records=[]
    for r,c in zip(rows,checks,strict=True):
        assert c['original_id']==r['id'] and c['country']==r['cc']
        st=r['statement'][1]['steps'];fs=tuple(map(tuple,c['fixed_points']));h=control_bit(fs)
        assert all(list(v)==c[k] for k,v in [('multiple',[i for i,f in enumerate(fs) if len(f)==2]),('missing',[i for i,f in enumerate(fs) if not f])])
        assert h==(r['old_lift']['fixed']=='sat') and all([i,len(fs[i])!=1] in r['worked'] for i in (0,1))
        # Freeze labels separately. Insertion of an unguarded copy is neutral.
        ident={'yes':[],'no':[],'otherwise':'copy'}
        records.extend([('ok',False,(st,fs,h)),('identity',False,([ident]+st,fs,h)),('bit',True,(st,fs,not h))])
        for i in [0,1]:
            altered=list(fs);altered[i]=tuple(b for b in (0,1) if b not in fs[i]);assert control_bit(altered)==h
            records.append(('complement'+str(i),True,(st,tuple(altered),h)))
    random.Random(0x620aacac9972).shuffle(records)
    return tuple(zip(*records))

rows=json.loads(pin('../sources.json','938d74cdc88eda41e4915cb1ed79c175622aa6b1948864d1802310ec2d1cc50b'))['rows']
checks=list(map(json.loads,pin('../plain-v1/rows.jsonl','f961d4201878bf66ed5ab9c95e8fe89fd4ca994e453565a62babeb70a9b20aa7').splitlines()))
labels,truth,batch=deck(rows,checks)
# Both classifications are complete before unmasking. No access to the other verdict.
answers={'forward':judge(forward,batch),'preimage':judge(backward,batch),'global_only_baseline':judge(backward,batch,True)}
reports={}
for name,verdict in answers.items():
    counts=collections.Counter(('T' if a==t else 'F')+('P' if a else 'N') for a,t in zip(verdict,truth,strict=True))
    reports[name]={k:counts[k] for k in ['TP','TN','FP','FN']}
    assert counts['FP']==0 and counts['TN']==798
    assert counts['FN']==(798 if name=='global_only_baseline' else 0)
    assert counts['TP']==(399 if name=='global_only_baseline' else 1197)
# Compact evidence by signature, with a reference for each form.
keys=collections.Counter(c['check_id'] for c in checks)
assert len(keys)==6 and len(set(c['original_id'] for c in checks))==len(checks)==399
usage=[dict(key=k,count=v,sample=next(c['original_id'] for c in checks if c['check_id']==k)) for k,v in sorted(keys.items())]
print(json.dumps(dict(challenges=len(batch),batch_sha=sha(blob(batch)),label_sha=sha(blob([labels,truth])),reviewers=reports,
                      witnesses=replay(),forms=usage),indent=2))
