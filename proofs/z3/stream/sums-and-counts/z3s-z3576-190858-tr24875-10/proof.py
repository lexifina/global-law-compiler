# proof-id: pf-a1e7607b04e8
# Execute from out with streams/lib/z3 on PYTHONPATH, passing integer seed.
import sys,hashlib,json,z3 as z
from wll_z3 import closed_pair_roster,formula_key_memo,memo_get,check_sat
seed=int(sys.argv[1]); print(z.get_version_string(),seed)
job='z3s-z3576-190858'
for s,h in zip(map(json.loads,open('sources')),['2d3fb790124637a896fee7d9e9c8298da532db1d72b436c8f18402da468dfa19','d8d4216ac552e2d4951b5a81505ea730956f0a002e4a7b819f781726a26797ce']):
 q=s['quoted'];assert h==s['sha256']==hashlib.sha256(q.encode()).hexdigest()
 name=s['prov_id'].split('/')[-1].split('#')[0]
 assert 'yayımı tarihinde yürürlüğe girer' in q
 # Exhaustive population quotient for art 10(1). Each person in a counted role
 # contributes once to exactly one Venn atom, even if both roles are held.
 space,x,a,b,n=closed_pair_roster('tr'+name)
 # Constructive subset ONLY for SAT: disjoint pools of people satisfying all
 # qualifications named below, no turnover, no deputation. Times in years
 # since publication; all officers present, first constitution, first month.
 start,dep,appointed,now=z.Reals('directorStart deputyStart appointed now')
 facts=[start>0,dep>start,appointed>dep,now>appointed,12*(now-start)<1,
        now<start+3,x[2]==0]
 show=x+[a,b,n,start,dep,appointed,now]
 if name=='24875':
  assert 'altı aday arasından Rektör tarafından görevlendirilen üç yardımcısı' in q
  assert 'Merkez Müdürü ve müdür yardımcıları da dâhil' in q and 'dört üye ile birlikte toplam sekiz' in q
  assert 'görevlendirilen dört kişi olmak üzere toplam onbeş kişiden oluşur' in q
  assert 'Merkez Yönetim Kurulunun salt çoğunluğunun kararı' in q
  # Arts 8-9: first set exactly the eight, including director, deputies
  # and 'diğer üyeleri'. Art 10 second set one pooled selection, not per source.
  space+=[a==8];quota=b==4;total=n==15
  pool=z.Ints('universityFaculty nominated deputyCount activeUniversityTeachers proposed rectorSelected present yes')
  faculty,nom,d,active,proposed,r,p,y=pool
  outsiders=z.Ints('experiencedUniversityTeachers willingPublic willingPrivate internal public private')
  exp,wp,wv,i,u,v=outsiders
  meeting=z.Real('calledByDirector')
  # Rector appoints director and chooses d of nominated faculty. Other
  # four active in centre field proposed by director and appointed by Rector.
  # All vote yes on each candidate. Public/private also experienced, request
  # inclusion, and can represent employers. Senate authorises if required.
  facts += [faculty>=1+nom,nom==6,d==3,d<=nom,active>=proposed,proposed>=r,
   r==4,a==1+d+r,meeting>appointed,meeting<now,now<appointed+3,
   p==a,2*p>a,y==p,2*y>a,2*y>p,i>=1,u>=1,v>=1,i<=exp,u<=wp,v<=wv,b==i+u+v]
  show+=pool+outsiders+[meeting]
 else:
  assert name=='23554' and 'bir kişi Rektör tarafından üç yıl süreyle Müdür Yardımcısı' in q
  assert 'Müdürün önerisi ve Rektörün onayıyla görevlendirilen üç kişi olmak üzere toplam beş üyeden oluşur' in q
  # Arts 7-10: chair may count or not, never two concurrent directors.
  space+=[a<=1];quota=b==3;total=n==5
  pool=z.Ints('fullTimeUniversityTeachingStaff deputyProposals rectorDeputies directorProposals rectorApprovals')
  ft,dp,rd,dpb,rb=pool
  # Disjoint full-time director and deputy in office for three years;
  # separate board cohort appointed on proposal with approval; no meeting needed.
  facts += [a==1,dp==1,rd==1,rd<=dp,ft>=1+dp+dpb,dpb>=rb,rb==b,now<dep+3]
  show+=pool
 def test(label,formula,expected):
  key=formula_key_memo(formula,'|min=');old=memo_get(key)
  res,w=check_sat(formula,show=show if expected=='sat' else [],seed=seed,job=job,use_memo=seed==71)
  print(name,label,res,key,bool(old),w);assert res==expected
  if old:assert old['result']==res
 test('base/delete-total',space+facts+[quota],'sat')
 # Universal no-go on a SUPERSET, even dispensing with eligibility and timing.
 test('full',space+[quota,total],'unsat')
 test('delete-appointment-count',space+facts+[total],'sat')
