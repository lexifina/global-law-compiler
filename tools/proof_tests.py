"""Run reviewed synthetic checks and parse every solver script without using a corpus."""
import collections,hashlib,os,re,sys,tempfile,subprocess,shutil
from pathlib import Path

# The sandbox keeps the layout the exported suites were written against (checks, z3, ledger, standard at its top,
# feeder beside them); SANDBOX maps each to its folder in the repository (formal/ and pipeline/ since 17 Dec 2026).
SANDBOX={'checks':'pipeline/checks','z3':'formal/z3','ledger':'pipeline/ledger','standard':'formal/admission'}
CASES={
    'standard/quality':'test_q test_q2 test_q3 test_guard tests.Profiles.test_text_attacks tests.Profiles.test_formula_attacks tests.Profiles.test_utf8',
    'checks/guards':'test_prefix',
    'ledger/goal':'links_test test_once test_ed test_t regtest',
    'checks/modules/logic_work':'tests',
    'checks/modules/refs':'tests',
    'checks/modules/cross_work':'tests',
    'checks/modules/text_work':'test_text calendar_test',
    'z3/questions':'test_units test_offline test_rules test_frontend',
    'z3/strong':'test_es22 test_sweep smoketyped',
    'z3/improved/tools':'test_axis_impossible1 test_joint_impossible1',
    'z3/compose':'testlinear testbounds testvote testbox testsheet testgen testcouncil',
}

def verify(root,programs,packages,verbose=False):
    runner=Path(__file__).resolve().with_name('proof_confine.py')
    root=root.resolve();programs=programs.resolve();packages=packages.resolve()
    solver=programs/'z3';fixture=programs/'en.hash'
    if hashlib.sha256(fixture.read_bytes()).hexdigest()!='3999aa184774bb7f2bb0edb8512312fe9037ac0e0f1ca60d60217f4d0df232fe':raise ValueError('Dictionary changed')
    lean=Path(shutil.which('lean')).resolve()
    py=sys.executable
    with tempfile.TemporaryDirectory() as w:
        src=Path(w)/'src'
        for d,repo in SANDBOX.items():
            shutil.copytree(root/repo,src/d)
        shutil.copyfile(fixture,src/'checks/guards/en.hash')
        for base,digest in [('refs_keys','7865c6577ceb72e855158321af503ff1c5510d216a403efb4c07d830ba7d1bf7'),
                            ('cross_pt','1edd7576567c470a96145fae21a51a134e4572b30979757baafdba94e599c4ee')]:
            f=programs/(base+'.json.gz')
            if hashlib.sha256(f.read_bytes()).hexdigest()!=digest:raise ValueError('Lookup changed')
            shutil.copyfile(f,src/'checks/modules'/f.name)
        # Supply only synthetic stop identifiers to exercise the prefix engine in isolation.
        (src/'checks/guards/hold08.sha').write_text('["stop","a","b","c"]')
        (src/'feeder').mkdir()
        for n in ('0011','0053'):
            (src/f'feeder/f{n}.json').write_text('{"rows":[{"cc":"xx","act":"sample","key":"stop"}]}')
        built=root/'formal/lean/juris/.lake/build/lib/lean'
        for f in built.glob('Juris*'):
            if f.is_file():shutil.copyfile(f,src/'z3/questions'/f.name)
            else:shutil.copytree(f,src/'z3/questions'/f.name)
        def run(cwd,*argv,local=False):
            with tempfile.TemporaryDirectory(dir=w) as tmp:
                if local:
                    # Some suites create a temporary directory inside the module tree.
                    work=Path(tmp)/'src'
                    shutil.copytree(src,work)
                    cwd=work/cwd.relative_to(src)
                env=dict(JURIS_CADICAL=str(lean.parent/'cadical'),JURIS_LEAN=str(lean),LEAN_NUM_THREADS='1',HOME=tmp,TMPDIR=tmp,LANG='C.UTF-8',LC_ALL='C.UTF-8',PATH=str(programs),
                         OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',POLARS_MAX_THREADS='2',
                         PYTHONPATH=(str(packages/'guard')+':' if 'test_guard' in argv else '')+str(packages),PYTHONDONTWRITEBYTECODE='1')
                return subprocess.run([py,'-B',runner,src,tmp,solver,packages,*argv],env=env,cwd=cwd,
                    text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,timeout=180)
        probe='''import socket, pathlib
for task in [lambda: socket.socket(), lambda: pathlib.Path('blocked').touch(),lambda: open('/etc/hostname')]:
 try: task()
 except PermissionError: continue
 raise AssertionError('Missing restriction')
'''
        if run(src,py,'-B','-c',probe).returncode:raise RuntimeError('Test restrictions missing')
        print('Restrictions checked',flush=True)
        count=failed=0
        for directory,names in CASES.items():
            for case in names.split():
                unit=directory=='standard/quality'
                args=['-m','unittest',case] if unit else [case+'.py']
                r=run(src/directory,py,'-B',*args,local=case in ('test_q3','test_sweep','test_offline','test_frontend'))
                m=re.search(r'Ran ([1-9]\d*) tests?',r.stdout) if unit else None
                success=r.returncode==0 and (not unit or (m and re.search(r'^OK$',r.stdout,re.M)))
                if not success:failed+=1
                count+=1
                print('OK' if success else 'FAIL',directory+'/'+case,m[1] if m else '',flush=True)
                if verbose: print(r.stdout.strip()[-620:],flush=True)
        print('Python suites',count,'failed',failed,flush=True)
        tally=collections.Counter();scripts=queries=empty=bad=0
        for f in sorted(src.rglob('*.smt2')):
            q=len(re.findall(r'\(\s*check-sat(?:-assuming)?\b',re.sub(';[^\n]*','',f.read_text())))
            r=run(f.parent,solver,'-smt2','-T:30',f)
            answers=re.findall(r'^(sat|unsat|unknown)$',r.stdout,re.M)
            if r.returncode or '(error' in r.stdout or len(answers)!=q or 'timeout' in r.stdout:
                bad+=1
                if bad<=4:print('FAIL',f.relative_to(src),q,len(answers),r.returncode,flush=True)
                if verbose and bad<=4: print(r.stdout[:150])
            tally.update(answers);queries+=q;scripts+=1;empty+=int(not q)
        print('SMT files',scripts,'without queries',empty,'queries',queries,dict(tally),'failed',bad,flush=True)
        if failed or bad or not scripts or not queries or tally['unknown']:raise SystemExit(1)

if __name__=='__main__':
    verify(Path('.'),Path(sys.argv[1]),Path(sys.argv[2]),'--diagnose' in sys.argv)
