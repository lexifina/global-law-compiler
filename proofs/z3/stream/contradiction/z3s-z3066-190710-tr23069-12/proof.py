# proof-id: pf-2638f735901f
# Run with streams/lib/z3 on PYTHONPATH. seed 71 primary; other seeds fresh.
import sys,json,hashlib,pathlib,z3 as z
from wll_z3 import check_sat,memo_get,formula_key_memo
root=pathlib.Path(__file__).parent
src=[json.loads((root/'source.json').read_text())]+list(map(json.loads,(root/'context.jsonl').read_text().splitlines()))
for entry in src: assert hashlib.sha256(entry['quoted'].encode()).hexdigest()==entry['sha256']
a,d,m,e=[s['quoted'] for s in src]
assert src[0]['sha256']=='a3a8f13e978c7a9b27d2a0fad62f15db1b0522673ea50bdb059219a59caf11fd'
assert 'öğretim elemanlarından beş ve kamu ve özel sektör kurum ve kuruluşlarını temsil edecek iki kişi olmak üzere toplam dokuz kişiden oluşur' in a
assert 'Müdürün başkanlığında' in a and 'Yönetim Kurulu tarafından belirlenir' in a
# Every counted person has a nonempty set of counted roles. No bound on population.
x=z.Ints('F R FR D FD RD FRD')
def count(bit):return sum(v for i,v in enumerate(x,1) if i&bit)
f,r,c=map(count,(1,2,4)); n=sum(x)
space=[v>=0 for v in x]+[c<=1]
quota=[f==5,r==2,n==9]
# Existence construction only: give every required position a separate eligible person.
# Each pool represents people satisfying ALL indicated attributes, not all employees.
assert 'Ziraat Fakültesi Bitki Koruma Bölümü öğretim üyeleri arasından, Rektör tarafından üç yıl' in d
assert 'kadrolu öğretim elemanları arasından Rektör tarafından üç yıl süreyle görevlendirilen altı üye olmak üzere toplam yedi' in m
assert 'Müdürün çağrısı' in m and 'Rektörün onayı ile yürürlüğe girer' in m
assert 'üyeleri üç yıl için görevlendirilir' in a and 'yayımı tarihinde' in e
tech,work,expert,pub,priv=z.Ints('plantFacultyDoingTechnicalWork relatedWorkPermanentStaff knowledgeableExperiencedUniversityStaff publicInstitutionDelegates privateInstitutionDelegates')
# Disjoint pools, director also presides but not counted in this appointment slate.
# First monthly meeting, all in office continuously without absences. Rector appoints
# director and staff at year t; director calls; all vote yes; approval at u, slate starts then.
t,meeting,u,now=z.Reals('t meeting approval now'); seats,present,yes=z.Ints('otherMembers present yes')
public,private=z.Ints('public private')
base=space+[tech>=1,work>=seats,seats==6,seats+1==7,present==seats+1,
  2*present>seats+1,yes==present,2*yes>present,t>0,t<meeting,12*(meeting-t)<1,
  meeting<u,u<now,now<t+3,now<u+3,c==0,x[2]==0,expert>=f,
  public>=1,private>=1,public<=pub,private<=priv,public+private==r]
show=x+[tech,work,expert,pub,priv,t,meeting,u,now,seats,present,yes,public,private]
seed=int(sys.argv[1]);print(z.get_version_string(),seed)
def test(label,domain,expected):
    key=formula_key_memo(domain,'|min='); old=memo_get(key)
    res,w=check_sat(domain,show=show if expected=='sat' else [],seed=seed,
      job='z3s-z3066-190710',use_memo=seed==71)
    print(label,key,bool(old),res,w);assert res==expected
    if old:assert res==old['result']
test('base with staff and delegates only',base+quota[:2],'sat')
test('all choices incl separate chair',space+quota,'unsat')
for i,role in enumerate(['staff','delegates','total']):
    test('remove '+role,base+quota[:i]+quota[i+1:],'sat')
