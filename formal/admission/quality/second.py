"""Use only on closed questions rebuilt by trusted code. Never execute claimant input."""
from checks import *
import cvc5

def again(data):
    tm=cvc5.TermManager();s=cvc5.Solver(tm);s.setOption('tlimit-per','5000')
    p=cvc5.InputParser(s);p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,data,'review.smt2')
    replies=[]
    while not p.done():
        c=p.nextCommand()
        if c.isNull():break
        a=c.invoke(s,p.getSymbolManager()).strip()
        if a:replies.append(a)
    require(len(replies)==1 and replies[0] in ('sat','unsat'),'second solver')
    return replies[0]

def cross(report,cache):
    for e in report['runs'].values():
        data=e['smt'];h=sha(data);require(h==e['sha256'],'bytes')
        if h not in cache:cache[h]=again(data)
        require(cache[h]==e['status'],'solver disagreement')
    return dict(z3=z.get_version_string(),cvc5=cvc5.__version__)
