from pathlib import Path
import sys,re,random,time,json
import pyarrow as pa, pyarrow.compute as pc
f=Path(__file__).resolve().parents[1]/'logic.py'
if 'draft' in sys.argv:f=f.with_suffix('.py.new')
exec(compile(f.read_bytes(),str(f),'exec'))
r=random.Random(90516)
def twins(i):
    n=r.randint(4,19);z=n+r.randint(2,10);loc=r.choice(['県','市','村','町']);tok='第'+str(i+1)+'条'
    a,b=r.sample('前後',2)
    t=f'{tok}による改正{a}の南{loc}職員の給与に関する条例（以下「改正{b}の条例」という。)の規定は…'
    yield 'nd-01','ja',t,t.replace(f'改正{b}',f'改正{a}')
    a,b=[('日の属する日の翌月','日の属する月の翌月'),('月の翌日の初日','月の翌月の初日'),('月の属する月の初日','日の属する月の初日'),('4月1日から翌日の3月31日','4月1日から翌年の3月31日')][i%4]
    yield 'nd-02','ja',tok+a,tok+b
    t=tok+r.choice(['深夜','勤務時間','給与'])+'（午後'+r.choice(['10','１０','十'])+'時から翌日の午後'+r.choice('5５五')+'時まで）'
    yield 'nd-03','ja',t,t.replace('日の午後','日の午前')
    for k,x,y in [('na-01','inferior','superior'),('na-02','','não '),('na-03','ou','e'),('na-10',f'{n} {z}',f'{z} {n}')]:
        a,b=r.sample([x,y],2);s,e={'na-01':('valor ',' a 8'), 'na-02':('os artigos ','se aplicam'), 'na-03':('documento ',' certificado'), 'na-10':('preços ',' euros')}[k];s=str(i+1)+' '+s
        t=f'Onde se lê «{s}{a}{e}», deve ler-se «{s}{b}{e}».'
        yield k,'pt',t,t.replace(f'{s}{b}{e}',f'{s}{a}{e} corrigidos')
    t=f'The Board shall consist of {n} members. The quorum shall be {z} members.'
    yield 'board','en',t,t.replace(str(z)+' members.',str(n-1)+' members.')
    t=f'The penalty is imprisonment for not less than {z} years and not more than {n} years.'
    yield 'penalty','en',t,t.replace(str(z)+' years',str(z)+' months')
    t=f'c) de {n} a {z} assalariats: tres. d) de més de {z+1} assalariats: cinc.'
    yield 'gaps','ca',t,t.replace('de més de '+str(z+1),'de més de '+str(z))
    t=f'Applicants shall be at least {z} but less than {n} years old.'
    yield 'impossible','en',t,t.replace(str(n)+' years',str(z+1)+' years')
    t=f'If the firm has at least {z} employees, it must file unless the firm has at least {n} employees.'
    yield 'exception','en',t,t.replace(str(n)+' employees.',str(z+1)+' employees.')
    who=r.choice(['Board','trustee','association','Secretary']);what=r.choice(['submit the form','make the application','give written notice','record the date','complete the review','close the file']);modal=r.choice(['shall','must'])
    t=f'The {who} {modal} {what}. The {who} {modal} not {what}.'
    yield 'contradictions','en',t,t.replace('not ','not delay the decision to ')
    w=r.choice(['blue','red','white','green','black'])+' '+r.choice(['card','ticket','form','notice','order','list','registration','file','document','letter','paper'])
    t=f'“{w}” means “register”; “register” means “{w}”.'
    yield 'circles','en',t,t.replace('means “'+w+'”','means “the public file”')
def examine(t,lang):
    en={k for k,v in CHECKS.items() if lang in v['langs'] and pc.match_substring_regex(pa.scalar(t),v['gate']).as_py()}
    h=list(scan(t,lang,'acts','p','a',cc='xx',title='neutral',enabled=en))
    assert all(0<=a<b<=len(t) and k in en and 0<=s<=100 for k,a,b,s,_ in h),h
    return {x[0] for x in h}
if __name__=='__main__':
    seen=Counter();fp=Counter()
    for i in range(40):
        for k,l,t,w in twins(i):
            pre=f'§ {1+i}. 🟢. '
            if k in examine(pre+t,l):seen[k]+=1
            elif i==0:print('FN',k,t)
            if k in examine(pre+w,l):fp[k]+=1
    print('planted',seen,'clean hits',fp)
    for l in ('en','ja','pt'):
        for g in ('A'*120000, 'if the user has at least 17 years '*900, '改正後の村条例'*10000):
            st=time.monotonic();list(scan(g,l,'acts','p','a',cc='xx',title='',enabled=set(CHECKS)));print(round(time.monotonic()-st,3),end=' ')
    print(); assert len(seen)==len(CHECKS) and min(seen.values())==40 and not fp
for a in '前後':
 for b in '前後':
  for c in '前後':
   t=f'改正{a}の規則による場合、改正{b}の南村職員の給与に関する条例（以下「改正{c}の条例」という。)' 
   got=list(scan(t,'ja','','','',cc='jp',title='',enabled={'nd-01'}));assert len(got)==int(b!=c) and (not got or got[0][1]==t.rfind('改正',0,t.index('（'))),(t,got)
print('8 nested label controls pass')
