"""Synthetic equivalence and coverage of re.I exceptional folds."""
import prefilter as p, re,random

def check():
    abc=''.join(map(chr,range(0x110000)))
    for a in p._chars:
        for m in re.finditer(re.escape(a),abc,re.I):
            assert m[0].lower()==a or p._rare(m[0])
    r=random.Random(172034)
    cases=p._p+p._t+p._e+['résumé','prompt','http://','12345','FLpassport','abc@t','1234 56 78 9',
                          'I','TAX','@','tax','1','税','xxxx','FINANCE LAW','identity','FRANC','age','XXX']
    cases.extend(x.upper() for x in cases.copy());n=0
    for i in range(6000):
        text=' / '.join(r.choices(cases,k=4)) if i>=len(cases) else cases[i]
        assert p.metadata(text)==p.quick(text) and p.restricted(text)==p.shield(text)
        n+=1
    print('synthetic equivalence',n)
if __name__=='__main__':check()
