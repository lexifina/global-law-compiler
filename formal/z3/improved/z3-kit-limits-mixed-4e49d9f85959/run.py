"""Bind run_limits4 to this still-unlocated cohort."""
import sys,hashlib,json
from pathlib import Path
assert __debug__
sys.path.insert(0,str(Path('../tools').resolve()))
raw=Path('../tools/run_limits4.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a7f74422110fc4e741b2da388063921b9cc73ae23b7d182f15423b7595d5c572'
assert Path('ids').read_text().splitlines()==json.loads(Path('ids.json').read_text())
s=raw.decode(); assert s.count('exec(compile(')==1
extra='''
replace('g=P.cwd().name',"g='z3-kit-limits-mixed-4e49d9f85959'; assert P.cwd().name in [g,'.'+g+'.proofimp-z3-20261217-1240']")
replace("q['remaining']==['L014','L017']", "q['remaining']==q['original']==['L014','L017','L018'] and pr['src']==pr['second']=='unlocated' and not pr['permitted_source_hash']")
replace('L014: no independently admitted readings','L014: no independently admitted readings; L018: neither side located')
'''
exec(compile(s.replace('exec(compile(',extra+'exec(compile('),'run_limits4+unlocated','exec'))
