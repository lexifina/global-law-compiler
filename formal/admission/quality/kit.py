"""Seven narrow profiles on agreed Strong/1 fragments. No proof admission.
All extra assumptions and domain restrictions in README.md are part of the question.
"""
from checks import *
import population as pop

def val(f,k):return f[k]['value']
def amount(f,k,low=1,high=None):
    n=val(f,k);require(type(n)==int and n>=low and (high is None or n<=high),k)
    return n

def percent(x,c):return (x*c)/100 # exact floor on nonnegative minor units

def search(f):
    # Is the *total* charge guaranteed not to fall on adding one unit to either base?
    x,y=z.Ints('service goods');a,b,c=z.Ints('basecharge plus_service plus_goods')
    low=amount(f,'ordinary',1,100);high=amount(f,'above',1,100)
    rebate=amount(f,'rebate',0,100);cut=amount(f,'joint_limit');minimum=amount(f,'minimum_goods')
    def fee(x,y):
        gross=z.If(x+y>cut,percent(x+y,high),percent(x+y,low))
        return gross-z.If(y>=minimum,percent(gross,rebate),0)
    return Question('search',(x,y,a,b,c),dict(service_units=x>=0,goods_units=y>=0),
        dict(current=a==fee(x,y),extra_service=b==fee(x+1,y),extra_goods=c==fee(x,y+1)),z.Or(a>b,a>c))

def consistency(f):
    # Four disjoint seat classes (credential A? credential B?) and a joint cap.
    x,y,u,v=z.Ints('a_only b_only both neither');n=x+y+u+v
    return Question('consistency',(x,y,u,v),{str(i)+'_count':i>=0 for i in (x,y,u,v)},
        dict(seats=n==amount(f,'seats'),quota_a=100*(x+u)>=amount(f,'pct_a',1,100)*n,
        quota_b=100*(y+u)>=amount(f,'pct_b',1,100)*n,both_limit=u<=amount(f,'dual',0),
        reserved=v>=amount(f,'external',0)),z.BoolVal(True))

def cycles(f):
    # Break an approval cycle by choosing fast route OR a compensating long review.
    # Each route independently changes which prerequisite applies. Unbounded times.
    a,b,c,t=z.Ints('filing clearance review duration')
    return Question('cycles',(a,b,c,t),dict(nonnegative_duration=t>=0),
        dict(first_clear=z.Implies(t<amount(f,'slow_min'),b<a),
             first_review=z.Implies(t>=amount(f,'slow_min'),c<a),
             after_filing=z.Implies(t<amount(f,'bypass'),a+amount(f,'wait')<=c),via_clearance=c<b,
             expiry=t<=amount(f,'expiry'))
        ,z.BoolVal(True))

def population(f):
    # Can a minority prevail among votes cast but fail among those present?
    # Compare two bases on one fixed attendance.
    a,b,c,d=z.Ints('yes no abstain absent');p=a+b+c;n=p+d;cast=a+b
    q=val(f,'quorum');vote=val(f,'vote')
    return Question('population',(a,b,c,d),dict(yes_count=a>=0,no_count=b>=0,abstain_count=c>=0,absent_count=d>=0),
        dict(member_bounds=z.And(n>=amount(f,'min_seats'),n<=amount(f,'max_seats')),
             open=pop.threshold(q,p,n),turnout=pop.threshold(val(f,'participation'),cast,p),
             cap=c<=amount(f,'max_abstain',0)),
        z.And(pop.threshold(vote,a,cast),z.Not(pop.threshold(vote,a,p)),2*a<n))
def time(f):
    # Uniform integer days, index 0 Monday, common epoch, weekends only extension.
    a,b,c,d=z.Ints('notice publication close hearing');raw=b+amount(f,'window')
    return Question('time',(a,b,c,d),dict(epoch=a>=0),
        dict(issue=z.And(a<=b,b<=a+amount(f,'delay',0)),
             rollover=c==z.If(raw%7<5,raw,raw+7-raw%7),
             calendar=z.And(d>=a+amount(f,'earliest'),d<=a+amount(f,'latest'),d%7<5)),
        d<c+amount(f,'lead'))

def equivalence(f):
    # Two independently read fee texts on a *common* base. Cap before rebate vs
    # rebate before cap; compare only where application predicates give same scope.
    x,y,a,b=z.Ints('units supplement left right')
    def fee(tag):
        cap=amount(f,tag+'_cap');r=amount(f,tag+'_pct',1,100);off=amount(f,tag+'_off',1,100)
        gross=percent(x,r);order=val(f,tag+'_order')
        def ceiling(v):return z.If(v<cap,v,cap)
        def discount(v):return z.If(y>=x,v-percent(v,off),v)
        require(order in ('cap_first','discount_first'),'order')
        return discount(ceiling(gross)) if order=='cap_first'else ceiling(discount(gross))
    return Question('equivalence',(x,y,a,b),dict(units_count=x>=0,extra=y>=0),
        dict(left_text=a==fee('left'),right_text=b==fee('right')),a!=b)

PROFILES={k:(fn,roles.split()) for k,fn,roles in [
    ('search',search,'ordinary above rebate joint_limit minimum_goods'),
    ('consistency',consistency,'seats pct_a pct_b dual external'),
    ('cycles',cycles,'slow_min wait bypass expiry'),
    ('population',population,'quorum participation vote min_seats max_seats max_abstain'),
    ('optimisation',pop.scenario,'opener eligible quorum decider basis vote equal'),
    ('time',time,'delay window earliest latest lead'),
    ('equivalence',equivalence,'left_cap left_pct left_off left_order right_cap right_pct right_off right_order')]}

SCOPE=dict(search='units.floor.total_above_joint.less_rebate_if_goods_ge',
    consistency='fixed_seats.min_A_and_B_pct.max_both.min_neither',
    cycles='strict_before.clear_if_short.review_if_long.filing_delay_unless_bypass',
    population='present_over_seats.cast_over_present.yes_over_cast.abstain_limit',
    time='notice_publication_close_hearing.day0_mon.roll_close_weekends.exclusive_start',
    equivalence='paired_common_units.floor_charge.floor_discount_if_supplement_ge_units')

# These functions deliberately have no output channel for proofs. The consumer
# must be proof-audit recomputing from trusted sources with its own receipts.
def signature(review):return [review['adverse'],review['bound']]
def rebuild(r,strength,reader_a,reader_b):
    require(not r['fields'],'producer fields')
    fn,roles=PROFILES[strength]
    if strength=='optimisation':f=bind(r,reader_a,reader_b,roles)
    else:
        f=bind(r,reader_a,reader_b,roles+['scope'])
        require(val(f,'scope')==SCOPE[strength],'unsupported scope')
        a,b=f['scope']['start'],f['scope']['end']
        require(all(a<=x['start']<x['end']<=b for x in f.values()),'outside scope')
        if strength=='equivalence':
            require(max(f[k]['end'] for k in roles if k.startswith('left_'))<=min(f[k]['start'] for k in roles if k.startswith('right_')),'source overlap')
    p=fn(f);require(strength==p.strength,'wrong operation')
    if strength not in ('cycles','consistency'):
        require(not z.is_true(z.simplify(p.target)),'tautology')
    return f,p

def run(p):
    work=Review(p);a=work.run()
    require(a['opposite_free'] or p.strength in ('consistency','cycles'),'automatic result')
    for k,c in p.laws.items():
        require(work.test('live_'+k,[*p.domain.values(),c]),'single impossible law')
        require(work.test('off_'+k,[*p.domain.values(),z.Not(c)]),'tautological law')
    return a

def trial(r,strength,readers,bad,stable,prediction,second,local=None):
    # Edit data and predictions come from separately frozen case-specific tests.
    # `second` is a trusted callback; never from an external bundle.
    t=source(r);docs=[r];out=[]
    require(len(prediction)==2 and prediction[0]!=prediction[1],'prediction')
    for edit in (bad,stable):
        u=text_edit(t,*edit)
        docs.append(dict(r,text=u,source=dict(r['source'],sha256=sha(u))))
    require(len(set(d['text']for d in docs))==3,'duplicate twin')
    for i,d in enumerate(docs):
        f,p=rebuild(d,strength,*readers)
        key=sha(js([p.strength,[str(x)for x in p.symbols],[(k,v.sexpr())for k,v in p.domain.items()],
                    [(k,v.sexpr())for k,v in p.laws.items()],p.target.sexpr(),p.metric.sexpr() if p.metric is not None else None]))
        # Internal process-local cache of byte-identical ASTs only. Never accept a supplied cache.
        if local is not None and key in local:a=local[key]
        else:
            a=run(p)
            if local is not None:local[key]=a
        ver=second(a)
        require(js(signature(a))==js(prediction[i==1]),'unpredicted outcome')
        out.append(dict(role=['base','plant','stable'][i],fields=f,review=a,versions=ver))
    return dict(input=r,edits=[bad,stable],prediction=prediction,trials=out)

def blind(bundle,question):
    # Ask an independent person to reconstruct the outcome using only printed
    # fragments, scenario and conditions; no solver labels, traces or our fields.
    # Omit derived outputs (binding each profile's projection); no twins shown.
    r=bundle['input'];a=bundle['trials'][0]['review'];s=a['strength'];runs=a['runs']
    key='attain' if a['bound'] is not None else 'adverse'
    require(runs[key]['status']=='sat','no adverse witness')
    model=runs[key]['model'];omit={'search':['basecharge','plus_goods','plus_service'],
        'time':['close'],'equivalence':['left','right']}.get(s,[])
    return dict(source=r['source'],text=r['text'],question=question,
                assignment={k:v for k,v in model.items() if k not in omit})
