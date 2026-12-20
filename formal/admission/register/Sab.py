from s45 import *
def build():
 packet=(g/'Packet.lean').read_text(); proof=(g/'SpanProof.lean').read_text(); base=proof.split('end RuleSpan')[0]
 for mod in ['emit','atByte','rejected']:
  sig={'emit':'Cursor → List Piece → List Hit','atByte':'List Piece → Nat → Option Hit','rejected':'List Piece → Nat → Nat → Option Hit'}[mod]
  base+=f'opaque hid{mod} : {sig}\n'
 base+='''def fake : Hit := ⟨⟨0,0⟩,⟨1,1⟩,⟨1,2,.strict⟩⟩
def wrongemit (_ : Cursor) (_ : List Piece) := [fake,fake]
def wrongatByte (_ : List Piece) (_ : Nat) : Option Hit := none
def wrongrejected (_ : List Piece) (_ _ : Nat) : Option Hit := none
''';alt='import AppsS\nnamespace Hostile\nopen RuleSpan Streams\n'+base[base.index('def fake :'):];seg={}
 for i in range(1,11):
  k='%02d'%i;mod=('emit' if i<=6 else 'atByte' if i<=8 else 'rejected');D=packet.split('def S'+k)[1].split('\n\n')[0];T=proof.split('theorem span'+k)[1].split('\n\n')[0].split('\nend RuleSpan')[0]
  for damage in ['hid','wrong']:
   decl='def '+damage+k+D.replace(mod,damage+mod)+'\n'
   if damage=='wrong':alt+=decl
   base+=decl;lo=len(base.splitlines())+1;base+=f'theorem fail{damage}{k}'+T.replace(': S'+k,': '+damage+k)+'\n';seg[damage+k]=lo,len(base.splitlines())
 alt+='''set_option maxRecDepth 16384
set_option maxHeartbeats 600000
def f : Fraction := ⟨1,2,.strict⟩
def u : Fraction := ⟨2,3,.inclusive⟩
def p : Piece := ⟨"過半数",some f⟩
-- Exact marked subsequences of real streams, local coordinates.
def q0 : List Piece := [p]
def q92 : List Piece := [p,⟨"三分の二以上",some u⟩]
example : s0.filter (fun a => a.mark.isSome) = q0 ∧ s92.filter (fun a => a.mark.isSome) = q92 := by decide
def x : Hit := ⟨⟨0,0⟩,⟨3,9⟩,f⟩
def y : Hit := ⟨⟨3,9⟩,⟨9,27⟩,u⟩
-- Enter both antecedents on printed stream, including an earlier marked occurrence before a first failure.
example : x ∈ emit origin s0 ∧ p ∈ s0 ∧ p.mark = some f ∧ f.applies 3 5 ∧
  rejected s0 3 5 = none ∧ rejected s0 1 2 = some x ∧ atByte s0 64 = some x ∧
  atByte s0 72 = none ∧ x.bytes (printText s0) = p.text.toUTF8 ∧ x.chars (printText s0) = p.text := by decide
example : p ∈ s92.take 3 ∧ p.mark = some f ∧ f.applies 3 5 ∧ u.applies 3 5 = false ∧
  rejected s92 3 5 = some y ∧ y ∈ emit origin s92 ∧
  s92 = s92.take 3 ++ ⟨"三分の二以上",some u⟩ :: s92.drop 4 ∧
  y.lo = advance origin (printText (s92.take 3)) ∧ y.hi = advance y.lo "三分の二以上" := by decide
-- No choice of suffix makes the incorrect RHS recover a mark in s0.
theorem only (a b : List Piece) (s : String) (e : s0 = a ++ ⟨s,some f⟩ :: b) : s = p.text := by
  have hm : (⟨s,some f⟩ : Piece) ∈ s0 := by rw [e]; simp
  simp [q0,p] at hm
  exact hm
theorem w01 : ¬wrong01 s0 := by
  intro z
  exact (by decide : wrongemit origin (s0 ++ s0) ≠ wrongemit origin s0 ++ wrongemit (advance origin (printText s0)) s0) (z s0 origin)
theorem w02 : ¬wrong02 s0 := by
  intro z
  have xmem : x ∈ emit origin s0 := by decide
  exact (by decide : x ∉ wrongemit origin s0) ((z origin x).mpr ((span02 s0 origin x).mp xmem))
theorem w03 : ¬wrong03 s0 := by
  intro z
  obtain ⟨a,b,t,e,_,w⟩ := z fake (by decide)
  rw [only a b t e] at w
  exact (by decide : fake.bytes (printText s0) ≠ p.text.toUTF8) w
theorem w04 : ¬wrong04 s0 := by
  intro z
  have t := z origin
  simp [wrongemit,fake] at t
theorem w05 : ¬wrong05 s0 := by
  intro z
  exact (by decide : wrongemit (origin.shift x.lo) s0 ≠ (wrongemit origin s0).map (Hit.shift x.lo)) (z origin x.lo)
theorem w06 : ¬wrong06 s0 := by
  intro z
  exact (by decide : ((wrongemit origin s0).filter Hit.positive).map Hit.value ≠
      (s0.filter fun a => a.text != "").filterMap Piece.mark) (z origin)
theorem w07 : ¬wrong07 s0 := by
  intro z
  have bad := (z 64 x).mpr (by decide)
  contradiction
theorem w08 : ¬wrong08 s0 := by
  intro z
  have bad := (span08 s0 64).mpr ((z 64).mp rfl)
  exact (by decide : atByte s0 64 ≠ none) bad
theorem w09 : ¬wrong09 s0 := by
  intro z
  have bad := (z 1 2).mp rfl p (by decide) f rfl
  contradiction
theorem w10 : ¬wrong10 s92 := by
  intro z
  have bad := (z 3 5 y).mpr ((span10 s92 3 5 y).mp (by decide))
  contradiction
'''
 alt+=(R/'dropS.txt').read_text();h,t=alt.split('def x : Hit');alt=h+'def x : Hit'+t.replace('s0','q0').replace('s92','q92').replace('take 3','take 1').replace('drop 4','drop 2').replace(' 64',' 1').replace(' 72',' 9').replace('simp [q92] at e','simp [q92,p,u,f] at e').replace('x.lo) q0','x.hi) q0').replace('shift x.lo','shift x.hi').replace('z origin x.lo','z origin x.hi');return base+'end RuleSpan\n',seg,alt+'end Hostile\n'
if __name__=='__main__':
 a,b,c=build();(g/'Sab.lean').write_text(a);(g/'Twins.lean').write_text(c);print(b)
