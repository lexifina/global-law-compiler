"""Bind run_limits4 to this CM cohort."""
import sys,hashlib,json
from pathlib import Path
assert __debug__
sys.path.insert(0,str(Path('../tools').resolve()))
raw=Path('../tools/run_limits4.py').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a7f74422110fc4e741b2da388063921b9cc73ae23b7d182f15423b7595d5c572'
assert Path('ids').read_text().splitlines()==json.loads(Path('ids.json').read_text())
s=raw.decode(); assert s.count('exec(compile(')==1
extra='''
replace('; no renewed byte verification. See original codes.', '; whole file and positioned token replay in cm.py / addresses.json.gz. Character coordinates converted to bytes; not two blind readings or scope alignment.')
replace('len(ids)==len(set(ids))','ids==sorted(set(ids))')
replace('g=P.cwd().name',"g='z3-kit-limits-cm-77cf17ebeed8'; assert P.cwd().name in [g,'.'+g+'.proofimp-z3-20261217-1420']")
'''
exec(compile(s.replace('exec(compile(',extra+'exec(compile('),'run_limits4+cm','exec'))
