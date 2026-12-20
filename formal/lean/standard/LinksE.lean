import SelectE
import SpanProof
namespace RuleSpan.Editor

def measured (s : Tape) (u : Cursor) := u.cp ≤ s.length ∧ cursor (s.take u.cp) = u

theorem measuredHit {xs : List Piece} {h : Hit} (m : h ∈ emit origin xs) :
    measured (doc xs) h.lo ∧ measured (doc xs) h.hi ∧ h.lo.cp ≤ h.hi.cp := by
  obtain ⟨a,b,t,rfl,lo,hi⟩ := (span02 xs origin h).mp m
  have cat : doc (a ++ ⟨t,some h.value⟩::b) =
      (printText a).toList ++ t.toList ++ (printText b).toList := by
    simp [doc,printText,String.join_append]
  rw [cat,hi,lo]
  have pre (u v : Tape) : (u ++ v).take u.length = u := by simp
  have hiSeg := pre ((printText a).toList ++ t.toList) (printText b).toList
  rw [List.length_append,String.length_toList,String.length_toList] at hiSeg
  have loSeg := pre (printText a).toList (t.toList ++ (printText b).toList)
  rw [←List.append_assoc,String.length_toList] at loSeg
  simp only [measured,cursor,advance,origin,Nat.zero_add,loSeg,hiSeg]
  simp [String.length_toList]

private theorem recover (s : Tape) (u : Cursor) (meas : measured s u) :
    (splitAt? s (locate s u)).map (fun a => cursor a.1) = some u := by
  have h := (inv s (locate s u) (s.take u.cp) (s.drop u.cp)).mpr
    ⟨(List.take_append_drop _ _).symm,rfl⟩
  simp [h,meas.2]

theorem edit05 (xs : List Piece) : E05 xs := by
  intro h m
  obtain ⟨lo,hi,le⟩ := measuredHit m
  refine ⟨recover _ _ lo,recover _ _ hi,(choose ..).mpr ?_⟩
  let s := doc xs
  have seg : s.take h.lo.cp ++ (h.chars (printText xs)).toList = s.take h.hi.cp := by
    simp only [Hit.chars,String.toList_ofList]
    change s.take _ ++ List.take _ (s.drop _) = _
    rw [← List.take_add,Nat.add_sub_of_le le]
  exact ⟨s.take h.lo.cp,s.drop h.hi.cp,by rw [seg];exact (List.take_append_drop _ _).symm,
    rfl,by rw [seg];rfl⟩
end RuleSpan.Editor
