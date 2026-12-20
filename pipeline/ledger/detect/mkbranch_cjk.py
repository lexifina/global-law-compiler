"""Release branch 'cjk' of the detection engine (DET2, 18 Dec 2026; covgap-1218 handoff, reviewed ENG2.patch).

The release in use ('current': detect, rules.py, gate.cpp/gate.so) is not changed. This script derives a separate release, as
widen.py derived 'next': rules_cjk.py and gate-cjk.cpp are rules.py and gate.cpp with the reviewed rules/gate hunks of ENG2.patch
(the reach.py hunk is a reporting fix, applied to reach.py on its own); gate-cjk.so is compiled from gate-cjk.cpp; detect-cjk is the
current runner loading rules_cjk and counting gate-cjk.so in its version; bin/detect gains the release name 'cjk'.

What the branch adds (zh/ja/ko only; every hit of 'current' is kept unchanged):
  par  full-width brackets （）: balanced after an equal-length width fold; reported only when the ASCII rule found nothing, there is
       exactly one imbalance, the mark is a full-width bracket, the provision has no quotation marks 「」『』“” (amendment quotes) and
       the mark does not follow a list label (；一 / 。2 ...).
  num  Gregorian YYYY年M月D日 / YYYY년 M월 D일 that is not a calendar date (year 1583-2299, month 1-12, day 1-32), under the existing
       notdate guards; no era years are inferred.
  seq  native article/item labels (第…条, 제…조, （一）, Статья N, المادة N): diagnostics only, seq stays switched off.
Run on the lint server in detect/ as lint, under a shared lock on .refresh.lock:  ../../venv/bin/python mkbranch_cjk.py PATCH
"""
import hashlib, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

PATCH_SHA = 'b702d2b21f40a7a98f4f96d6b1b998d873f9a46991225bdee7037d9f65bcb419'
BASE = {'rules.py': 'f669f4e7cc25', 'gate.cpp': '1a54499155e7'}   # live 'current' files the patch was made and reviewed against
sha = lambda b: hashlib.sha256(b).hexdigest()

def main(patch_path):
    pb = Path(patch_path).read_bytes(); assert sha(pb) == PATCH_SHA, 'patch hash'
    for f, h in BASE.items(): assert sha(Path(f).read_bytes()).startswith(h), ('base changed', f)
    # Keep only the rules.py and gate.cpp sections of the patch.
    parts = re.split(r'(?m)^(?=--- a/)', pb.decode())
    keep = ''.join(p for p in parts if p.startswith('--- a/rules.py') or p.startswith('--- a/gate.cpp'))
    assert keep.count('--- a/') == 2
    with tempfile.TemporaryDirectory() as t:
        for f in BASE: shutil.copy2(f, Path(t) / f)
        (Path(t) / 'p.patch').write_text(keep)
        for dry in (['--dry-run'], []):
            r = subprocess.run(['patch', '-p1', '--no-backup-if-mismatch', '-s', *dry, '-i', 'p.patch'], cwd=t, capture_output=True, text=True)
            assert r.returncode == 0 and not r.stdout.strip(), (r.stdout, r.stderr)
        rules = (Path(t) / 'rules.py').read_text(); gate = (Path(t) / 'gate.cpp').read_text()
    assert rules.count("ct.CDLL('./gate.so')") == 1
    rules = rules.replace("ct.CDLL('./gate.so')", "ct.CDLL('./gate-cjk.so')")
    compile(rules, 'rules_cjk.py', 'exec')
    runner = Path('detect').read_text()
    for a, b in [('import rules as r', 'import rules_cjk as r'),
                 ("inputs=['detect','rules.py','gate.cpp','common.py','tax.re']",
                  "inputs=[Path(__file__).name,'rules_cjk.py','gate-cjk.cpp','gate-cjk.so','common.py','tax.re']")]:
        assert runner.count(a) == 1, a; runner = runner.replace(a, b)
    compile(runner, 'detect-cjk', 'exec')
    disp = Path('bin/detect').read_text(); a = "exe={'current':'detect','next':'detect-wide'}"
    if "'cjk':'detect-cjk'" not in disp:
        assert disp.count(a) == 1; disp = disp.replace(a, "exe={'current':'detect','next':'detect-wide','cjk':'detect-cjk'}")
    compile(disp, 'bin/detect', 'exec')
    def put(name, text, mode=None):
        tmp = Path('.' + Path(name).name + '.det2tmp'); tmp.write_text(text)
        if mode: os.chmod(tmp, mode)
        os.replace(tmp, name)
    put('gate-cjk.cpp', gate)
    subprocess.run(['g++', '-O3', '-std=c++17', '-shared', '-fPIC', 'gate-cjk.cpp', '-o', 'gate-cjk.tmp'], check=True)
    os.replace('gate-cjk.tmp', 'gate-cjk.so')
    put('rules_cjk.py', rules)
    put('detect-cjk', runner, 0o775)
    if not Path('bin/detect.bak-det2-1218').exists(): shutil.copy2('bin/detect', 'bin/detect.bak-det2-1218')
    put('bin/detect', disp, 0o775)
    for f in ('rules_cjk.py', 'gate-cjk.cpp', 'gate-cjk.so', 'detect-cjk', 'bin/detect'):
        print(f, sha(Path(f).read_bytes())[:16])

if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent); main(sys.argv[1])
