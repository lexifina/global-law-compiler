# proof-id: pf-3c08d26ef6f2
exec(open("es_alab.py").read().split("import sys")[0])
p=pop[2018]; names=[k for k in p if k not in ("Ceuta","Melilla")]
P=[p[k] for k in names]; T=sum(P)
# all remainders distinct for every n in 198..298?
for n in range(198,299):
    rs=[(x*n)%T for x in P]; assert len(set(rs))==len(rs),n
s350,_=hamN(p,350); off=[s350[k] for k in names]
steps=[]; 
for H in range(300,400):
    a,_=hamN(p,H); b,_=hamN(p,H+1)
    l=[(k,a[k],b[k]) for k in names if b[k]<a[k]]
    if l: steps.append(H); print(H,l)
print(names.index("León"), sum(P), steps)
L=open("EsAlabama2018.lean","w")
L.write("""-- Spain, LOREG (Ley Organica 5/1985) art. 162: largest-remainder apportionment of the Congress.
-- Population: official padron figures at 1 January 2018 (basis of RD 129/2019), INE table 2852, 50 provinces in BOE annex order.
def pops : List Nat := %s
def total : Nat := pops.foldl (fun a b => a + b) 0
-- art. 162.3 with n seats to distribute (n = size - 102); returns seats per province including the 2-seat minimum of art. 162.2
def seats (n : Nat) : List Nat :=
  let fl := pops.map (fun p => p * n / total)
  let r := n - fl.foldl (fun a b => a + b) 0
  let rs := pops.map (fun p => p * n %% total)
  (fl.zip rs).map (fun fx => fx.1 + 2 + (if (rs.filter (fun y => decide (y > fx.2))).length < r then 1 else 0))
-- every remainder distinct (no lot needed, art. 162.3 c is well defined) for every size 300..400
def distinctRems (n : Nat) : Bool := (pops.map (fun p => p * n %% total)).Nodup
def lost (H : Nat) : Bool := ((seats (H - 102)).zip (seats (H - 101))).any (fun ab => decide (ab.2 < ab.1))
def alabamaSteps : List Nat := ((List.range 100).map (fun i => 300 + i)).filter lost

theorem reproduces_RD_129_2019 : seats 248 = %s := by decide +kernel
theorem no_lot_300_400 : ((List.range 101).all (fun i => distinctRems (198 + i))) = true := by decide +kernel
-- Alabama paradox: exactly these sizes H in [300,399] make some province lose a deputy when the Congress grows from H to H+1
theorem alabama_steps : alabamaSteps = %s := by decide +kernel
-- Leon (index 26): 4 deputies with 353 seats, 3 with 354
theorem leon_353_354 : (seats 251).getD 26 0 = 4 /\\ (seats 252).getD 26 0 = 3 := by decide +kernel
""" % (str(P), str(off), str(steps)))
L.close()
