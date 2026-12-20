"""One hypothetical voting scenario pair on a fixed group. NOT a legal finding."""
from checks import *

def threshold(value,a,b):
    cmp,num,den=value
    require(cmp in ('gt','ge') and type(num)==type(den)==int and 0<num<=den,'threshold')
    return den*a>num*b if cmp=='gt' else den*a>=num*b

BUCKETS='yes_both yes_first yes_second yes_absent no_both no_first no_second no_absent'

def scenario(f):
    q=f['quorum']['value'];v=f['vote']['value']
    require(f['basis']['value']==['present',f['eligible']['value']],'referent')
    require(f['decider']['value']==f['opener']['value']['alias'],'body')
    require(v==['gt',1,2] and f['equal']['value']in ('会長','委員長','議長'),'non-tie scope')
    xs=tuple(z.Ints(BUCKETS));yb,y1,y2,ya,nb,n1,n2,na=xs
    total=sum(xs);support=sum(xs[:4]);first=yb+y1+nb+n1;second=yb+y2+nb+n2
    base={str(x)+'_natural':x>=0 for x in xs};base['common_member']=yb+nb>=1
    rules=dict(quorum_first=threshold(q,first,total),quorum_second=threshold(q,second,total),
               majority_first=threshold(v,yb+y1,first),majority_second=threshold(v,nb+n2,second))
    return Question('optimisation',xs,base,rules,2*support<total,total)

def enum(stricter):
    # Independent small-size projection by subsets; some common member as chair.
    # Relabel yes bloc to prefix; check both possible orientations of chair via intersection.
    for n in range(1,8):
        for y in range((n+1)//2):
            yes=(1<<y)-1;win=[];lose=[]
            for u in range(1,1<<n):
                p=u.bit_count()
                if (3*p<2*n if stricter else 2*p<=n):continue
                a=(yes&u).bit_count();neg=p-a
                if a>neg:win.append(u)
                if a<neg:lose.append(u)
            for a,b in itertools.product(win,lose):
                if a&b:return n,y,a,b
    raise Hold('no small witness')

if __name__=='__main__':
    import jp_reconcile as jp
    r=next(v for i,v in jp.records() if i==27);f=jp.align(r);t=r['text']
    for change in (False,True):
        if change:
            g=f['quorum'];u=text_edit(t,g['start'],g['end'],'過半数','三分の二以上')
            f=jp.align(dict(r,text=u,source=dict(r['source'],sha256=sha(u))))
        p=scenario(f);a=Review(p).run();print(a['bound'],enum(change),a['core'],[k for k,v in a['deletion'].items()if not v]);print(a['runs']['attain']['model'])
