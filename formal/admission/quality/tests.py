"""Fixtures only. Negative controls for templates, never admissions."""
from kit import *
from second import cross
import unittest,dataclasses
import jp_trials as jp

# base, changed field index + replacement, expected original adverse feasibility
fixtures=dict(search=([10,20,0,500,30],2,50,False),
 consistency=([10,70,70,2,1],3,6,False),cycles=([3,1,7,6],3,8,False),
 population=([['gt',1,2],['ge',1,2],['gt',1,2],8,8,2],5,0,True),
 time=([1,7,12,30,2],2,8,False),
 equivalence=([80,20,30,'cap_first',80,20,30,'cap_first'],7,'discount_first',False))

def raw(t):return dict(text=t,version='strong/1',source=dict(cc='fixture',collection='test',act='test',provision='x',url='https://fixture.invalid',lang='test',sha256=sha(t)),fields=[])

def render(st,xs):return ' '.join([SCOPE[st]]+list(map(js,xs)))

def dummy(st):
    # Same channel twice to exercise plumbing ONLY: no independence asserted.
    def read(t):
        roles=PROFILES[st][1];m=list(re.finditer(r'\S+',t))
        return [dict(role='scope',start=m[0].start(),end=m[-1].end(),value=m[0][0])]+[
            dict(role=k,start=x.start(),end=x.end(),value=json.loads(x[0]))for k,x in zip(roles,m[1:],strict=True)]
    return read

def simulate(st):
    xs,i,w,expect=fixtures[st];t=render(st,xs);r=raw(t);g=dummy(st)(t)[i+1];a,b=g['start'],g['end']
    return r,st,(dummy(st),dummy(st)),(a,b,t[a:b],js(w)),(0,0,'',' '),[[expect,None],[not expect,None]]

class Profiles(unittest.TestCase):
    def test_all(self):
        c={};self.assertEqual(set(fixtures)|{'optimisation'},set(q.STRENGTHS))
        for st in fixtures:
            with self.subTest(st=st):
                result=trial(*simulate(st),lambda a:cross(a,c));self.assertEqual(len(result['trials']),3)
        i,r,b,s=next(jp.cases());t=trial(r,'optimisation',(jp.jp.A.read,jp.jp.adapt),b,s,[[True,5],[True,7]],lambda x:cross(x,c))
        self.assertEqual(t['trials'][0]['review']['core'],['quorum_first','majority_first'])
        self.assertEqual(set(blind(t,'test')['assignment']),set(pop.BUCKETS.split()))
    def test_text_attacks(self):
        r,st,(a,b),bad,stable,pred=simulate('search');args=(r,st,(a,b))
        with self.assertRaises(Hold):rebuild(r,st,a,a)
        with self.assertRaises(Hold):rebuild(r,st,a,lambda t:[])
        with self.assertRaises(Hold):rebuild(r,st,a,lambda t:b(t)[:-1])
        with self.assertRaises(Hold):rebuild(r,st,a,lambda t:b(t)+b(t))
        with self.assertRaises(Hold):rebuild(r,st,a,lambda t:[*b(t)[:-1],dict(b(t)[-1],value=True)])
        with self.assertRaises(Hold):rebuild(dict(r,fields=a(r['text'])),st,a,b)
        with self.assertRaises(Hold):rebuild(dict(r,text=r['text']+' '),st,a,b)
        with self.assertRaises(Hold):trial(*args,(0,0,'','\t'),stable,pred,lambda v:cross(v,{}))
        with self.assertRaises(Hold):trial(*args,bad,bad,pred,lambda v:cross(v,{}))
        with self.assertRaises(Hold):trial(*args,bad,stable,pred[::-1],lambda v:cross(v,{}))
        with self.assertRaises(Hold):text_edit(r['text'],0,1,'z','a')
    def test_formula_attacks(self):
        u,v=z.Ints('u v');p=Question('time',(u,v),dict(dom=u>=0),dict(rule=v==u+1),v<u)
        for d in [dict(domain={'bad':u<u}),dict(laws={'bad':v>v}),dict(target=u==u),
            dict(target=v==z.Int('undeclared_input')),dict(target=z.BoolVal(False)),dict(target=u<0),
            dict(laws=dict(ground=z.IntVal(5)>4)),dict(laws=dict(a=v<u,b=v>u)),
            dict(laws=dict(a=v<=v)),dict(symbols=(u,))]:
            with self.assertRaises(Hold):run(dataclasses.replace(p,**d))
        out=run(p);out['runs']['joint']['smt']+=' '
        with self.assertRaises(Hold):cross(out,{})
    def test_utf8(self):
        f=dict(role='k',start=1,end=2,value=1);x=anchor('ξ六r',f)
        self.assertEqual((x['byte_start'],x['byte_end'],x['slice_sha']),(2,5,sha('六')))
        for d in [dict(start=True),dict(start=2),dict(start=-1),dict(end=5),dict(quote='q')]:
            with self.assertRaises(Hold):anchor('ξ六r',f|d)
if __name__=='__main__':unittest.main()
