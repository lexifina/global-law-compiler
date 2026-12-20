"""Redirect the pinned retirement checks to staged data. No score computation."""
from pathlib import Path as P
import hashlib, io, contextlib, sys, json
assert __debug__
def run(f,d,changes={},args=[]):
    b=P(f).read_bytes();assert hashlib.sha256(b).hexdigest()==d
    text=b.decode(); sys.argv=[f,*args]
    for old,new in changes.items():
        assert text.count(old)>=1,old
        text=text.replace(old,new)
    exec(compile(text,f,'exec'),{'__name__':'__main__'})
sub={'manifest.jsonl':'candidate.jsonl'}
run('../tools/check_circle1.py','2c431b3b32bf26242eb9adb7ea4c4a53ce2589cb330450c1f59a1cd016040c73',sub)
run('../tools/plain_circle_a1.py','62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6',sub,['--test'])
changes={'../sources.json':'sources.json','../manifest.jsonl':'candidate.jsonl','../observations.json':'observations.json','../plan.json':'plan.json',
'938d74cdc88eda41e4915cb1ed79c175622aa6b1948864d1802310ec2d1cc50b':'5fde8023c3bb523f3dd7e7b43626790909851f7f14e9c6acb154e8b4219033e3',
'974fbd73612215e9c618c65cc49994239b34160830289a94770dcd2f1730a2cf':'e5b68f721c0110378383c8844089be9c949f6290c74beaeb26fbfdeed4c1a431'}
a,b=io.StringIO(),io.StringIO()
with contextlib.redirect_stdout(a),contextlib.redirect_stderr(b):
    run('../z3-kit-circle-mixed-620aacac9972/validation-v1/cards.py','59d46be5cc6ddebd3372574afb6c8c36ad9d841c005bd8fffd849dd418f54445',changes)
for f,v in [('reviews.jsonl',a),('cores.json',b)]:
    z=v.getvalue().encode()
    if P(f).exists():assert P(f).read_bytes()==z
    else:
        with open(f,'xb') as fp:fp.write(z)
