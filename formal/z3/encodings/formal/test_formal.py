"""From kit root: python -m unittest formal.test_formal"""
import unittest,random,copy,json
from unittest.mock import patch
from . import lock,solve,proof_lock,prove,loads,pair,limit,number,bridge
from .replay import point,replay
from .schema import ROOT

PROOF={
 'calendar':([2000,2,29],[1900,2,28],[1900,2,29]),
 'weekday':([2024,2,29,3],[1,1,1,0],[2024,2,29,4]),
 'numbering':([1,[1,2,3]],[20,[20,21]],[1,[1,3,4]]),
 'reference':tuple(dict(tree=[[2,True],[4,False],[7,True]],targets=t) for t in [[2,7],[7],[2,4]]),
 'circle':([True,True],[False,False],[True,False]),
 'bands':([[5,None],[0,5]],[[0,None]],[[0,7],[6,None]]),
 'majority':([3,5,True],[3,6,False],[3,6,True])}


def sample(t='bands'):
    import pyarrow.parquet as pq
    tbl=pq.read_table(ROOT/'study.parquet',columns=['locked'],filters=[('template','=',t),('split','=','held')],use_threads=False)
    return loads(tbl[0][0].as_py())['question']


def proof_q(t):
    q={k:v for k,v in sample().items() if k in ('doc','second','law','edition')}
    data,yes,no=copy.deepcopy(PROOF[t])
    def case(d,e): return dict(test=t,data=d,expected=e)
    return dict(**q,scope='Synthetic arithmetic tests only; not readings of the source',unit='test input',
                hit='Check the named predicate: '+t,claim=case(data,True),
                decided=[dict(case=case(d,e),basis='hand worked synthetic control') for d,e in [(yes,True),(no,False)]])


class Lean(unittest.TestCase):
    def test_prove(self):
        for t in PROOF:
            with self.subTest(test=t):
                q=loads((ROOT/'examples'/('lean-'+t+'.json')).read_text())
                out=prove(proof_lock(q))
                print(t,out['status'],out['ms'])
                self.assertEqual(out['status'],'proved',out.get('output'))
    def test_other_statement(self):
        q=proof_q('numbering'); candidate=q['decided'][0]['case']
        out=prove(proof_lock(q),candidate)
        self.assertEqual(out['status'],'refused',out.get('output'))
    def test_wrong(self):
        q=proof_q('majority'); q['claim']['expected']=False
        out=prove(proof_lock(q)); self.assertEqual(out['status'],'refuted',out.get('output'))
    def test_control(self):
        q=proof_q('calendar');q['decided'][0]['case']['expected']=False
        out=prove(proof_lock(q)); self.assertEqual(out['status'],'review',out.get('output'))

    def test_invalid(self):
        from .schema import seal
        q=proof_q('majority'); r=proof_lock(q); bad=r['statements']
        bad[0]['asked']='True'
        with self.assertRaisesRegex(ValueError,'compiler mismatch'):
            prove(seal(q,'lean',bad))
        q=proof_q('majority'); q['claim']['data'][0]='1; #eval'
        with self.assertRaises(ValueError):proof_lock(q)
        q=proof_q('reference'); q['claim']['data']['targets']=[19]
        with self.assertRaises(ValueError):proof_lock(q)
        self.assertEqual(prove(proof_lock(proof_q('bands')),seconds=.00001)['status'],'unknown')


def variant(t,d,r,twin,x):
    q=sample(t); a,b=d
    return dict(q,rules=r,twin=dict(rules=twin,x=x),domain=d,
        decided=[dict(x=n,hit=point(t,r,n)['hit'],basis='synthetic control') for n in d])


class Safety(unittest.TestCase):
    def test_bound_receipt(self):
        q=sample(); r=lock(q); saved=r['receipt']; record=copy.deepcopy(r)
        self.assertEqual(r['id'],lock(q)['id'])
        self.assertEqual(solve(r,pin=saved)['status'],'clear')
        for k in ('edition','law','scope','unit','hit'):
            new=lock(dict(q,**{k:'something else'})); self.assertNotEqual(r['id'],new['id'])
            with self.assertRaisesRegex(ValueError,'pinned'): solve(new,pin=saved)
        for fn in [lambda r:r['question']['doc'].update(end=1),lambda r:r.update(locked_at='backdated'),
                   lambda r:r['question']['decided'][1].update(basis='changed'),lambda r:r.update(engine='stale')]:
            r=copy.deepcopy(record); fn(r)
            with self.assertRaises(ValueError):solve(r)

    def test_malformed(self):
        with self.assertRaisesRegex(ValueError,'duplicate'): loads('{"unit":"day", "unit":"hour"}')
        for fn in [lambda q:q.update(domain=[0,0]),lambda q:q.update(domain=[0,True]),
                   lambda q:q.update(domain=[1,2.0]),lambda q:q.update(extra=True),
                   lambda q:q.update(decided=2*q['decided']),lambda q:q.update(decided=q['decided'][:1]),
                   lambda q:q['twin'].update(rules=q['rules']),lambda q:q['doc'].update(sha='0')]:
            q=sample(); fn(q)
            with self.assertRaises(ValueError):lock(q)
        q=sample('countries'); q['second']=q['doc']
        with self.assertRaises(ValueError):lock(q)
        q=sample('circle'); q['rules']['steps'][0].update(no=[[0,1]])
        with self.assertRaises(ValueError):lock(q)
        q=sample('clocks'); q['rules']['b']['include_first']=True
        with self.assertRaises(ValueError):lock(q)

    def test_guards(self):
        for fn,why in [(lambda q:q['decided'][0].update(hit=True),'wrong decided answer'),
                       (lambda q:q['twin'].update(x=q['domain'][0]),'missed twin'),
                       (lambda q:q['rules']['rows'].append([-2,-1]),'unreachable'),
                       (lambda q:q['twin']['rules']['rows'].append([-2,-1]),'twin unreachable')]:
            q=sample(); fn(q); a=solve(lock(q)); self.assertEqual(a['status'],'review')
            self.assertIn(why,','.join(a['review']))
        q=sample('chain'); q['rules']['nodes']['b_pin']='unknown'
        self.assertEqual(solve(lock(q))['status'],'unknown')
        del q['rules']['nodes']['b_pin']
        with self.assertRaisesRegex(ValueError,'target'):lock(q)

    def test_unknown_and_injected_error(self):
        from .solver import z
        with patch.object(z.Solver,'check',return_value=z.unknown),patch.object(z.Solver,'reason_unknown',return_value='timeout'):
            out=solve(lock(sample()))
            self.assertEqual(out['status'],'unknown'); self.assertIn('timeout',out['reason'])
        def broken(*args):
            rg,grid=replay(*args); rg['hit']=[[1,1]]; return rg,grid
        with patch('formal.solver.replay',side_effect=broken):
            r=lock(sample()); out=solve(r)
            self.assertEqual(out['status'],'disagreement'); self.assertEqual(out['regression'],r)

    def test_bridge(self):
        q=sample('limits'); d,e=q['doc'],q['second']
        self.assertEqual(bridge({'link':dict(doc=d,second=e)}),dict(doc=d,second=e))
        with self.assertRaises(ValueError): pair({'doc':d,'second':None})
        row=dict(doc=d,kind='limit',start=2,end=9,data=dict(value='7/2',unit='hour',op='lt',upper_closed=False))
        self.assertEqual(bridge(dict(fact=row,unit='hour',scale=60,domain=[0,300]))['interval'],[0,209])
        self.assertEqual(number(dict(row,data=json.dumps(row['data'])),'hour',60),210)
        for unit,scale in [('hour',1),('minute',60)]:
            with self.assertRaises(ValueError):number(row,unit,scale)
        row['data'].update(op='range',upper='5',lower_closed=False)
        self.assertEqual(limit(row,'hour',[0,500],60),[211,299])
        for change in [dict(flags=['ambiguous']),dict(reasons=['unclear']),dict(data=dict(row['data'],upper_closed=None))]:
            with self.assertRaises(ValueError):limit(dict(row,**change),'hour',[0,500],60)


class Semantics(unittest.TestCase):
    def test_examples(self):
        for t in ['bands','limits','clocks','outcomes','chain','circle','countries','power','impossible']:
            q=loads((ROOT/'examples'/(t+'.json')).read_text())
            self.assertIn(solve(lock(q))['status'],('hit','clear'))

    def test_day_hour(self):
        day=dict(start=10,amount=1,period='day',include_first=True,excluded_hours=2)
        hour=dict(start=11,amount=24,period='hour',include_first=False,excluded_hours=0)
        a=dict(a=day,b=hour); b=dict(a=dict(day,include_first=False),b=hour)
        q=variant('clocks',[11,51],a,b,26); ans=solve(lock(q))
        self.assertEqual(ans['status'],'hit'); self.assertEqual(ans['original']['ranges']['b_only'],[[26,35]])
        self.assertEqual(ans['twin']['ranges']['a_only'],[[36,49]])
        self.assertEqual(solve(lock(dict(q,domain=[9,51])))['status'],'review')

    def test_priorities(self):
        order=['express','higher','special','later']
        for i in range(4):
            def build(n):return dict(order=order,rows=[dict(when=[1,3],answer='A',rank=[0]*4),
                dict(when=[2,4],answer='B',rank=[0]*i+[n]+[-1]*(3-i) if n else [0]*4)])
            q=variant('outcomes',[0,4],build(1),build(0),3); ans=solve(lock(q))
            self.assertEqual(ans['status'],'clear'); self.assertEqual(ans['original']['ranges']['win:0'],[[1,1]])
            self.assertEqual(ans['original']['ranges']['silent'],[[0,0]])
            self.assertEqual(ans['twin']['ranges']['hit'],[[2,3]])

    def test_replay_all(self):
        import pyarrow.parquet as pq
        tbl=pq.read_table(ROOT/'study.parquet',columns=['locked','answer'],use_threads=False)
        for a,b in zip(*tbl.columns):
            q=loads(a.as_py())['question']; ans=loads(b.as_py()); lo,hi=q['domain']; t=q['template']
            self.assertEqual(ans['readback'].count('.'),2)
            self.assertNotIn(ans['status'],('review','unknown','disagreement'))
            for r,side in ((q['rules'],'original'),(q['twin']['rules'],'twin')):
                rg,grid=replay(t,r,q['domain'])
                self.assertEqual(ans[side]['ranges'],rg)
                for x in (range(lo,hi+1) if hi-lo<100 else grid):
                    self.assertEqual(point(t,r,x),{k:any(a<=x<=b for a,b in rs) for k,rs in rg.items()})

    def test_irregular_bands(self):
        rng=random.Random(72)
        for _ in range(24):
            rows=[sorted(rng.sample(range(-10,11),2)) for j in range(6)]
            r=dict(rows=rows); changing=next(x for x in range(-10,11) if sum(a<=x<=b for a,b in rows)!=1)
            twin=dict(rows=[[-10,10]])
            a=solve(lock(variant('bands',[-10,10],r,twin,changing)))
            self.assertEqual(a['status'],'hit')
            for x in range(-10,11):
                self.assertEqual(any(i<=x<=j for i,j in a['original']['ranges']['hit']),sum(i<=x<=j for i,j in rows)!=1)


class Archive(unittest.TestCase):
    def test_point_oracle_and_source(self):
        import pyarrow.parquet as pq
        from links import source
        from .audit import audit_row
        row=pq.read_table(ROOT/'study.parquet',filters=[('template','=','countries'),('split','=','held')],use_threads=False).slice(0,1).to_pylist()[0]
        ident,n=audit_row(row,source)
        self.assertEqual((ident,n),(loads(row['locked'])['id'],8))
        with self.assertRaisesRegex(ValueError,'oracle mismatch'):
            audit_row(dict(row,point_gold='[]'),source)
        with self.assertRaisesRegex(ValueError,'doc mismatch'):
            audit_row(dict(row,doc=dict(row['doc'],lang='it')),source)
        saved=loads(row['answer']); saved['original']['witness']['hit']=1
        with self.assertRaisesRegex(ValueError,'bad witness'):
            audit_row(dict(row,answer=json.dumps(saved)),source)
