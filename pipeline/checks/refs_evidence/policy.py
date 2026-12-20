"""One-off editorial annotation, not an override. Check against loader62 before and after."""
import sys,os,json,hashlib,dataclasses,tempfile,stat
from pathlib import Path
sys.path.insert(0,'..')
from guards.loader62 import _parse,load_holds
p=Path('../guards/holds.json')
assert p.is_file() and not p.is_symlink()
old=p.read_bytes();orig=_parse(old);enc=json.loads(old)
[item]=[r for r in enc['holds'] if r['group']=='Dead references']
assert (item['status'],item['guard'])==('open','references') and 'note' not in item
note=('17 Dec 2026: independent evidence requirement met for reading only for a still-unread, '
      'unchanged law flag matching key and binding in /data/lint/work/detect/refs_evidence/evidence.parquet '
      'with eligible=true (status=not_in_force AND citing_context=operative, guard_result=keep:clear). '
      'Missing, stale or unresolved: no clearance. See refs_evidence/INTERFACE.md; partial coverage, '
      'confirmed recall test failed. Keep current guard, other holds and reader review of target, status, '
      'effect and specific savings. General redirect alone in the repealer does not cure. No automatic confirmation.')
anchor=('   "group": "Dead references",\n').encode();assert old.count(anchor)==1
new=old.replace(anchor,anchor+b'   "note": '+json.dumps(note).encode()+b',\n')
item['note']=note;assert json.loads(new)==enc
n=_parse(new);assert dataclasses.replace(orig,digest=n.digest)==n
print('old digest',orig.digest,'new',n.digest,'policy fields equal')
if sys.argv[1:]==['--apply']:
    assert Path('RESULTS.md').exists() and Path('evidence.parquet').is_file()
    with tempfile.NamedTemporaryFile(dir=p.parent,prefix='.refs-evidence-',delete=False) as f:
        tmp=Path(f.name);f.write(new);f.flush();os.fsync(f.fileno())
    try:
        tmp.chmod(stat.S_IMODE(p.stat().st_mode))
        assert old==p.read_bytes() and orig==load_holds()
        os.replace(tmp,p)
        assert load_holds()==n
        print('installed and loader62 roundtrip OK')
    finally:tmp.unlink(missing_ok=True)
