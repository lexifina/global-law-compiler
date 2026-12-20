import json,hashlib,random,sys
from pathlib import Path
from collections import defaultdict

def digest(b): return hashlib.sha256(b).hexdigest()
rows=[json.loads(l) for l in open('evidence.jsonl')]
assert len(rows)==len({e['id'] for e in rows})==78
key=lambda e:tuple(sorted(e['background']))
dev={key(e) for e in rows if ':Check_dev:' in e['id']}
assert len({key(e) for e in rows})==50
seen=defaultdict(set); deck=[]
for e in rows:
    f=e['fixture']; buf=Path(f['path']).read_bytes(); seg=f['example']; i=seg['start']; j=seg['end']
    assert digest(buf)==f['sha256'] and digest(buf[i:j])==seg['sha256']
    left=buf[:i].splitlines()[-1].decode(); right=buf[i:buf.index(b'\n',j)].decode()
    a,b=e['background']; v=e['flag']; assert (a==b)==v
    part='dev' if key(e) in dev else 'held'
    def text(x,y,t):return f'example : check 1 {x} {y} = {str(t).lower()} := by decide'
    assert left==f'#eval check 1 {a} {b}' and right==text(a,b,v)
    def add(tag,reason,lines):
        seen[part].add(' '.join(lines.split()))
        deck.append((lines,[part,tag,reason,e['id']]))
    raw=left+'\n'+right
    add('untouched','-',raw);add('spacing','-',raw.replace(' ','  '))
    add('flip','S',left+'\n'+text(a,b,not v))
    for side,(x,y) in zip(('L','R'),[(b+int(v),b),(a,a+int(v))]):
        assert (x,y)!=(a,b) and (x==y)!=v
        add('operand'+side,'BS',left+'\n'+text(x,y,v))
        add('coordinated'+side,'B',left+'\n'+text(x,y,not v))
assert seen['held'] and not seen['held'] & seen['dev'] and len(deck)==546
random.Random(0x42a718).shuffle(deck)
if sys.argv[1]=='make':
    with open('review/packets','x') as p,open('review/key','x') as k:
        for i,(s,y) in enumerate(deck):
            print(json.dumps([i,s]),file=p);print(json.dumps([i,*y]),file=k)
else:
    for i,((s,y),p,k) in enumerate(zip(deck,open('review/packets'),open('review/key'),strict=True)):
        assert json.loads(p)==[i,s] and json.loads(k)==[i,*y]
