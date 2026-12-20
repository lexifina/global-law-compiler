"""Private read-only v3.0 snapshot replay. Not a gate and not an updater."""
from pathlib import Path
import hashlib, json, os, sys, tempfile, subprocess

S=Path(__file__).resolve().parent
Q='d21212ec8bc7ba5b617684a1b6e8804f7d7f741eed56f3b71610094b9d1df3e2'
NOTE='b40521f94c97d2d0244a8b4d2246c052274e7803bcf4c243cc8985295738a500'
FILES={
'score.py':'b68b04a600a04ff3b7294a5b5f6819f01fb9b7f87fc107b73e9de75aa41188d8',
'q.py':'269f2835f67b8c3e16dd03dcd2ada5ed3cbae15bb4309ee08c053d548848f608',
'q2.py':'d02c4cc66b77069fe38bf409fdb780a566231cba2c4d0b33109acf9706177738',
'q3.py':'f2027651c111d838eaff6415f98d117ec5e90a115d76603e7a829e3bdefd0ca9',
'review.py':'af86a489b6c991326a0cae4de04bc5eb97ce00abe19fd7b38d4113b10f930d78',
'before-v3.parquet':'7de777d031aea40dda5e7cd38afd9e26a2f14f3a7acbe13739315b1725c8da92',
'STANDARD.v2.md':'596de8905d8508441448c5f1878486cd6c20dd24e8e0c6cf7aad410fd0d37129',
'STANDARD.v3.md':'75cd1de243ccb3bb9439af2eaafa3312646145934a3fe3cbfcc299a9b3394110'}

def check(x,msg):
    if not x:raise RuntimeError(msg)

def digest(b):return hashlib.sha256(b).hexdigest()

def summary(note):
    x=json.loads(note.read_bytes());del x['t']
    check(x.pop('refresh',None) in (None,'Byte-identical v3 dependencies checked; reuse last full reduction (not a new audit).'),'refresh')
    check(digest(json.dumps(x,sort_keys=True,separators=(',',':')).encode())==NOTE,'summary')
    return x

def verify(src,work,root):
    j=summary(src);check(digest((work/'quality.parquet').read_bytes())==Q,'prior')
    reg=root/'register';check({p.stem for p in reg.glob('admissions*.sha')}=={'admissions'+x for x in '8FSV'},'channels')
    check(digest((reg/'admissions8.sha').read_bytes())=='2877b59dce80ffaa25ae270b9a52cc03123f81aa481b604bc650f6bec26d9748','8')
    pins=j['inventory'].copy()
    for c in 'FSV':
        data=(reg/f'admissions{c}.sha').read_bytes()
        check(digest(data)==pins[f'admissions{c}.sha'],c)
        idx={k:h for h,k in [r.split() for r in data.decode().splitlines()]}
        for i in range(1,11):
            path=f'results{c}/{i:02d}.log';pins[path]=idx['proofs/register/'+path]
    for k,h in pins.items():check(digest((reg/k).read_bytes())==h,k)
    for k,h in FILES.items():check(digest((S/k).read_bytes())==h,k)
    print('input pins',len(pins),'+ admissions8 +',len(FILES),'program/spec/base; matched frozen outputs',flush=True)
    return j

def main():
    check(sys.argv[1:] in ([],['--pins']),'no arguments or --pins')
    check(sys.flags.isolated and sys.dont_write_bytecode,'use -I -B')
    root=S.parent;src=S/'snapshot.json'
    check(digest((root/'STANDARD.md').read_bytes())==FILES['STANDARD.v3.md'],'live version')
    check(digest((root/'gate/trusted.sha').read_bytes())=='21665c0fa751d1da1d776eedfe715b7bd97ca1b75dd336768ff598b80bea1eeb','gate version')
    orig=verify(src,root,root)
    if len(sys.argv)==2:return
    with tempfile.TemporaryDirectory(prefix='.replay.',dir=S) as tmp:
        base=Path(tmp);job=base/'dry';job.mkdir()
        for d in ['register','repair']:(base/d).symlink_to(root/d,target_is_directory=True)
        for f,h in FILES.items():
            b=(S/f).read_bytes();check(digest(b)==h,f);(job/f).write_bytes(b)
        env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
        cmd='import sys,os;sys.path.insert(0,os.getcwd()); import score;score.publish()'
        subprocess.run([sys.executable,'-I','-B','-c',cmd],cwd=job,check=True,env=env,timeout=70)
        check(digest((job/'quality.parquet').read_bytes())==Q,'replay')
        check(summary(job/'quality.json')==orig,'replay summary')
    check(verify(src,root,root)==orig,'changed inputs')
    print('matched v3 parquet bytes and normalized summary, temporary outputs removed')

if __name__=='__main__':main()
