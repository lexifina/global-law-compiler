"""In-memory meaningless protocol examples: no source readers, no admissions."""
import guard as g, unittest, tempfile, re, copy, json, z3 as z
from pathlib import Path
from checks import Hold,js,sha,Question
import kit

controls=dict(search=([10,20,0,500,30],2,50,False),
 consistency=([10,70,70,2,1],3,6,False),cycles=([3,1,7,6],3,8,False),
 population=([['gt',1,2],['ge',1,2],['gt',1,2],8,8,2],5,0,True),
 time=([1,7,12,30,2],2,8,False),
 equivalence=([80,20,30,'cap_first',80,20,30,'cap_first'],7,'discount_first',False),
 optimisation=([{'alias':'lab'},'lab',['gt',1,2],'lab',['present','lab'],['gt',1,2],'議長'],2,['ge',2,3],True))

def dummy(st):
    def read(t):
        roles=kit.PROFILES[st][1];m=list(re.finditer(r'\S+',t));p=0 if st=='optimisation' else 1
        return ([dict(role='scope',start=m[0].start(),end=m[-1].end(),value=m[0][0])] if p else [])+[
            dict(role=k,start=x.start(),end=x.end(),value=json.loads(x[0]))for k,x in zip(roles,m[p:],strict=True)]
    return read

def put(r,d):
    b=d if type(d)==bytes else js(d).encode();h=sha(b);(r/h).write_bytes(b);return h

def example(r,st):
    xs,i,w,sign=controls[st];t=' '.join(([kit.SCOPE[st]] if st in kit.SCOPE else [])+list(map(js,xs)))
    card=dict(text=t,version='strong/1',source=dict(cc='fixture',collection='test',act='test',provision='x',url='https://fixture.invalid',lang='test',sha256=sha(t)),fields=[])
    g0=dummy(st)(t)[i+(st in kit.SCOPE)];a,b=g0['start'],g0['end']
    pred=[[True,5],[True,7]] if st=='optimisation' else [[sign,None],[not sign,None]]
    plan=dict(format='kit1.dry1',source=sha(js(card)),strength=st,bad=[a,b,t[a:b],js(w)],stable=[0,0,'',' '],prediction=pred)
    # Deliberately correlated synthetics; identity ≠ independence!
    for k in ('alpha','beta'):
        put(r,k.encode());d=g.channel(card,plan,k,dummy(st),k.encode());plan.setdefault('readings',[]).append(put(r,d))
    return card,plan

class Guard(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.r=Path(tmp.name)
    def test_all(self):
        n=[0]*4
        for st in controls:
            with self.subTest(st=st):
                card,p=example(self.r,st);a=g.replay_candidate(self.r,put(self.r,p),card)
                self.assertEqual(a['disposition'],'quarantine-not-admitted')
                for x in a['trials']:
                    for i,k in enumerate(('queries','distinct','sat','atoms')):n[i]+=x['independent_arithmetic'][k]
        print('queries distinct(within trial) SAT clauses',n)
    def test_interpret(self):
        x,y=z.Ints('x y');m=dict(x=-7,y=2)
        self.assertEqual(g.interpret(x/2,m),-4);self.assertEqual(g.interpret(x%2,m),1)
        self.assertEqual(g.interpret(z.If(y>0,-x,y),m),7)
        f=z.Function('extra',z.IntSort(),z.BoolSort());a=z.Array('a',z.IntSort(),z.IntSort())
        for e in (x/0,x/(-1),x/y,x*y,x%y,x%0,x/(y-y+1),x**2,z.ToReal(x),f(x),a[x],
                  z.ForAll([x],x==0),z.If(z.BoolVal(True),x,x/0),x+z.Int('other')):
            with self.assertRaises(Hold):g.interpret(e,m)
        with self.assertRaises(Hold):g.interpret(x,dict(x=True))
    def test_crosswire(self):
        r=self.r;card,p=example(r,'cycles');a,b=p['readings'];u=g.document(r,a);v=g.document(r,b)
        def check(d,source=card):
            with self.assertRaises(Hold):g.replay_candidate(r,put(r,d),source)
        check(p|{'readings':[a,a]});check(p|{'answer':True});check(p|{'strength':'optimum'})
        check(p|{'stable':p['bad']});check(p|{'prediction':p['prediction'][::-1]})
        check(p,card|{'source':card['source']|{'cc':'other'}})
        check(p,card|{'fields':False})
        for k,w in dict(code=u['code'],channel=u['channel'],strength='search',source=a,extracts={}).items():
            check(p|{'readings':[a,put(r,v|{k:w})]})
        v['extracts'][sha(card['text'])][-1]['start']-=1;check(p|{'readings':[a,put(r,v)]})
        check(b'{"a":0,"a":1}');check(b'{ "a":0}');(r/u['code']).write_bytes(b'tamper');check(p)
        (r/u['code']).unlink();(r/u['code']).symlink_to(r/v['code']);check(p)
    def test_replay(self):
        r=self.r;card,p=example(r,'consistency');_,q=kit.rebuild(card,'consistency',dummy('consistency'),dummy('consistency'))
        good=kit.run(q);g.Replay(q,good).check()
        def tryit(fn):
            bad=copy.deepcopy(good);fn(bad,bad['runs'])
            with self.assertRaises(Hold):g.Replay(q,bad).check()
        tryit(lambda a,b:a.update(core=[]));tryit(lambda a,b:a.update(deletion={}))
        tryit(lambda a,b:a.update(bound=False));tryit(lambda a,b:a.update(adverse=0))
        tryit(lambda a,b:b.pop('live_quota_a'));tryit(lambda a,b:b.update(extra={}))
        tryit(lambda a,b:b['adverse'].update(status='sat'));tryit(lambda a,b:b['background']['model'].update(neither=-1))
        tryit(lambda a,b:b['background']['model'].update(neither=False));tryit(lambda a,b:b['background']['model'].update(other=0))
        tryit(lambda a,b:b['joint'].update(smt='(check-sat)\n',sha256=sha('(check-sat)\n')))
        tryit(lambda a,b:b.update(shrink_quota_a=b['shrink_seats']))
if __name__=='__main__':unittest.main()
