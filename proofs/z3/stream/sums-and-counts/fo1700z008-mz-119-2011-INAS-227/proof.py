# proof-id: pf-2aed31df43c3
# DM 119/2011 Mozambique p:01mysvhc5. Run with row.json from layout.py, verify.json, wll_z3.py.
import sys,json,hashlib,z3 as z,wll_z3 as lib
job='z3s-fo1700z008-191720'; seed=int(sys.argv[1]); replay=seed!=17
p=json.load(open('verify.json'))[0]['provisions'][0];text=p['quoted']
assert hashlib.sha256(text.encode()).hexdigest()==p['sha256']=='c64ff70c72797456314d76fc6a840fcb4c748ffda155913c2867ebb9bf7c0a19'
r=json.load(open('row.json'));parts=r['values'][:-1];total=r['values'][-1]
assert r['row'] in text and '1 1 1 319 2 2 2 38' in text and parts==[1]*19 and total==319
# Art 1: approved capacity by district and TOTAL, as printed at folio 227.
slots=[z.Int('est%d'%i) for i in range(len(parts))];W,D=z.Ints('established duplicated')
domain,local,entire=lib.fixed_post_row(slots,parts,W,total,D)
# Art 3: publication is day 0. No conclusions about subsequent amendments.
day=z.Int('days_from_publication');active=day>=0
A=z.Implies(active,local);B=z.Implies(active,entire)
# Art 2: budget availability necessary, not sufficient for filling. Relax every other appointment restriction.
filled=z.Int('filled_posts');funds=z.Bool('budget_available')
base=[domain,filled>=0,filled<=W,z.Implies(z.And(active,filled>0),funds)]
snapshot=base+[day==0,D==0]
def run(name,conds,expected):
 key=lib.formula_key_memo(conds,'|min=');hit=lib.memo_get(key)
 if replay:assert hit and hit['result']==expected
 result,wit=lib.check_sat(conds,[W,D,day,funds,filled,*slots],seed=seed,job=job,use_memo=not replay)
 print(json.dumps(dict(name=name,key=key,seed=seed,version=z.get_version_string(),prior=bool(hit),result=result,witness=wit)))
 assert result==expected
run('admissible_zero_filling',snapshot+[A,filled==0,z.Not(funds)],'sat')
run('allow_duplicate_incidences',base+[day==0,A,B],'unsat')
run('approved_row',snapshot+[A,B],'unsat')
run('delete_TOTAL',snapshot+[A],'sat')
run('delete_district_counts',snapshot+[B],'sat')
run('before_publication',base+[day<0,D==0,A,B],'sat')
run('fill_without_budget',snapshot+[A,filled>0,z.Not(funds)],'unsat')
run('budget_condition_met',snapshot+[A,filled>0,funds],'sat')
