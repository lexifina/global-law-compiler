# proof-id: pf-f3e68bf57f93
# Swedish SFB 12, standalone. Run python3 proof.py 17 or 83. Quotes below.
# Domestic singleton, joint from birth, both insured on both bases, qualified,
# timely actual care, disjoint full non-working days. No foreign, transfer,
# adoption or late entry. Fix eligible facts; solve day arithmetic, not rates.
import sys,os,shutil,zipfile,hashlib,subprocess,re
from pathlib import Path
def binary():
 if shutil.which('z3'):return 'z3',()
 for p in Path.home().joinpath('.cache/pip').rglob('*.body'):
  if p.stat().st_size<500000 or not zipfile.is_zipfile(p):continue
  with zipfile.ZipFile(p) as z:
   pass  # a local setup line (host or path) is not published
   if k not in z.namelist():continue
   b=z.read(k);assert hashlib.sha256(b).hexdigest()=='a06c2a851d58c5f5a7c1e5de188fd0e1b1135e778112aee83ffd1a433685516b'
   fd=os.memfd_create('solver');os.write(fd,b);return '/proc/self/fd/'+str(fd),(fd,)
 raise RuntimeError('install z3')
z,f=binary();seed=int(sys.argv[1]);print(subprocess.check_output([z,'-version'],pass_fds=f).decode().strip(),seed)
# u,v prior days, voluntarily restrict to 90..195 each, higher/basic only:
# 12,15,19: 480/2=240 each; (180+210)/2=195 each. d remaining >96.
# a,b after rounding. 15a: r-1/2 <= 96*(240-used)/d < r+1/2.
# Enumerate positive denominator for linear arithmetic. For deletion of tie
# instruction upper bound becomes inclusive (either nearest integer at tie).
def branch(d,op):
 def rule(r,u):
  n=f'(* 192 (- 240 {u}))';t=f'(* {2*d} {r})'
  return f'(<= (- {t} {d}) {n}) ({op} {n} (+ {t} {d}))'
 return f'(and (= d {d}) {rule("a","u")} {rule("b","v")})'
def check(name,extra,want,op='<',fixed=None):
 ds=range(97,301)
 if fixed:
  u,v=fixed;ds=[480-u-v];extra+=f' (= u {u}) (= v {v})'
 opts=' '.join(branch(d,op) for d in ds)
 s=f'(set-option :smt.random_seed {seed})(set-option :sat.random_seed {seed})(set-logic QF_LIA)'
 s+=''.join(f'(declare-const {i} Int)' for i in 'uvdab')
 s+=f'''(assert (and (<= 90 u 195) (<= 90 v 195) (= d (- 480 u v)) (> d 96)
 (or {opts}) {extra}))(check-sat)'''
 if want=='sat':s+='(get-value (u v d a b))'
 out=subprocess.check_output([z,'-in','-smt2'],input=s.encode(),pass_fds=f,timeout=50).decode()
 print(name,' '.join(out.split()));assert out.split()[0]==want
 return list(map(int,re.findall(r'\d+',out)))
# 41e: distribute the number from 12(3); even a weak <= cap fails.
u,v,d,a,b=check('search','(> (+ a b) 96)','sat')
assert a+b==97 and 192*(240-u)==d*(2*a-1) and 192*(240-v)==d*(2*b-1)
check('cap','(<= (+ a b) 96)','unsat',fixed=(u,v))
check('without half-up','(= (+ a b) 96)','sat','<=',(u,v))
for pair in [(166,186)]:
 check("fixed shares","(> (+ a b) 96)","sat",fixed=pair)
 check("fixed cap","(<= (+ a b) 96)","unsat",fixed=pair)
 check("fixed deletion","(= (+ a b) 96)","sat","<=",pair)
check("adjacent history","(= (+ a b) 96)","sat",fixed=(165,186))
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:12 p:02174d21c 
# 12 § Föräldrapenning med anledning av ett barns födelse lämnas under högst 480 dagar sammanlagt för föräldrarna, och vid flerbarnsfödsel under ytterligare högst 180 dagar för varje barn utöver det första.
# 
# Om ett barn blir bosatt här i landet under barnets andra levnadsår lämnas föräldrapenning under högst 200 dagar sammanlagt för föräldrarna, och vid flerbarnsfödsel under ytterligare högst 76 dagar för varje barn utöver det första. Om barnet blir bosatt här i landet efter det andra levnadsåret lämnas föräldrapenning under högst 100 dagar sammanlagt för föräldrarna, och vid flerbarnsfödsel under ytterligare högst 38 dagar för varje barn utöver det första.
# 
# För tid efter barnets fjärde levnadsår, räknat från barnets födelse eller därmed likställd tidpunkt, lämnas föräldrapenning dock under högst 96 dagar sammanlagt för föräldrarna, och vid flerbarnsfödsel under ytterligare högst 36 dagar för varje barn utöver det första. Lag (2017:559).
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:15 p:02174d7f1 
# 15 § Om föräldrarna har gemensam vårdnad om ett barn får vardera föräldern föräldrapenning under hälften av den tid som anges i 12 §. Vardera föräldern får då föräldrapenning under hälften av den tid för vilken förmånen enligt 19 § lämnas på sjukpenning- eller grundnivån och hälften av den tid för vilken den lämnas på lägstanivån. Om endast en av föräldrarna har rätt till föräldrapenning, får han eller hon dock föräldrapenning under hela den tid som anges i 12 §.
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:15a p:02174d866 
# 15 a § Om antalet kvarstående dagar för föräldrapenning omedelbart före utgången av barnets fjärde levnadsår överstiger det antal dagar för vilka föräldrapenning kan lämnas enligt 12 § tredje stycket, fördelas antalet dagar för föräldrapenning enligt nämnda lagrum mellan föräldrar som har gemensam vårdnad om ett barn på så sätt att vardera föräldern får så stor andel av antalet dagar som motsvarar den förälderns andel av de dagar som kvarstod omedelbart före utgången av barnets fjärde levnadsår. Antalet dagar som ingår i respektive beräknad andel avrundas till närmaste hel dag, varvid halv dag avrundas uppåt. Lag (2013:999).
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:19 p:02174dga1 
# 19 § För de första 180 dagarna med rätt till föräldrapenning för vård av ett barn gäller att förmånen kan lämnas på antingen sjukpenningnivån eller grundnivån.
# 
# Efter 180 dagar gäller att föräldrapenning kan lämnas för 210 dagar på antingen sjukpenningnivån eller grundnivån och för 90 dagar på lägstanivån.
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:41e p:02174efdb 
# 41 e § Antalet dagar för vilka föräldrapenning kan lämnas anges i 12 § tredje stycket.
# 
# Vid gemensam vårdnad om ett barn ska det antal dagar som det kan lämnas föräldrapenning för fördelas på det sätt som föreskrivs i 15 a och 15 b §§. Lag (2013:999).
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:15b p:02174d9ef 
# 15 b § Om den ena föräldern får rätt till föräldrapenning först under sådan tid som avses i 12 § tredje stycket, lämnas föräldrapenning till vardera föräldern under hälften av det antal dagar som återstår för föräldrapenning omedelbart efter utgången av barnets fjärde levnadsår. Det antal dagar under vilka den först berättigade föräldern har fått föräldrapenning för nämnda tid, fram till dess att båda föräldrarna fick rätt till föräldrapenning, ska räknas av. I första hand ska avräkning göras från den först berättigade förälderns andel. Lag (2013:999).
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:9 p:02174f1b2 
# 9 § Föräldrapenning lämnas enligt följande förmånsnivåer:
# 
# 1. Hel föräldrapenning lämnas för dag när föräldern inte förvärvsarbetar.
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:2 p:02174dhec 
# 2 § Rätt till föräldrapenning har en försäkrad förälder som vårdar barn under tid när han eller hon inte förvärvsarbetar eller avstår från förvärvsarbete.
# 
# Föräldrapenning lämnas i de fall och under de närmare förutsättningar som anges i detta kapitel. Förmånen kan vara bosättningsbaserad enligt 5 kap. eller arbetsbaserad enligt 6 kap.
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:3 p:02174dwaa 
# 3 § För rätt till föräldrapenning enligt 2 § gäller också som villkor att föräldern under tid som anges där till huvudsaklig del faktiskt vårdar barnet på det sätt som krävs med hänsyn till barnets ålder. Lag (2013:999).
# balkar/2010/2010-110-socialförsäkringsbalk#kap:12/art:41f p:02174ege2 
# 41 f § Om antalet dagar för vilka en förälder kan få föräldrapenning enligt 41 e § överstiger det antal dagar för vilka förmånen kan lämnas på sjukpenningnivå eller grundnivå, lämnas förmånen på lägstanivån för det överskjutande antalet dagar, om föräldern är försäkrad för förmånen på lägstanivå.
