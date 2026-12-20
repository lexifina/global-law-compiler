import Reply
import FactsTheorems
open Page Facts
namespace Delivery
private abbrev State := Option (Page.Result String) × String
private def step (mode q : String) (s : State) : Id (ForInStep State) :=
  match fields q >>= evaluate mode with
    | some b => pure (.yield (none,s.2.push (if b then '1' else '0')))
    | _ => pure (.done (some (.unfinished "packet"),s.2))

private def finish (s : State) : Result String := Id.run do
  match s.1 with
    | some r => return r
    | none => return .answered s.2

private theorem scan (m : Mode) (qs : List String) (acc : String) :
    finish (forIn (m := Id) qs (none,acc) (step (name m))) =
    match qs.mapM fields >>= run m with
    | some bs => .answered (acc ++ digits bs)
    | none => .unfinished "packet" := by
  induction qs generalizing acc with
  | nil => simp [finish,run,digits]; rfl
  | cons q qs ih =>
    rw [List.forIn_cons,List.mapM_cons]
    cases hp : fields q with
    | none => simp [step,hp,finish]; rfl
    | some p =>
      cases he : evaluate (name m) p with
      | none =>
        cases h : qs.mapM fields <;> simp [step,hp,he,finish,run] <;> rfl
      | some b =>
        simp [step,hp,he]
        rw [ih]
        cases h : qs.mapM fields with
        | none => simp
        | some ps =>
          cases hbs : ps.mapM (evaluate (name m)) <;>
            simp [run,he,hbs,digits,-String.append_singleton,String.push_eq_append,String.append_assoc]

private theorem batch (m : Mode) (q : String) (qs : List String) :
    answers (name m) (q::qs) =
    match (q::qs).mapM fields >>= run m with
    | some bs => .answered (digits bs)
    | none => .unfinished "packet" := by
  have h := scan m (q::qs) ""
  simp only [String.empty_append] at h
  unfold answers
  simp only [List.isEmpty_cons, Bool.false_eq_true, ↓reduceIte]
  refine Eq.trans ?_ h
  dsimp only [Id.run, bind, pure]
  generalize hg : forIn (m := Id) (q::qs) ((none, "") : State) _ = state
  have eq : forIn (m := Id) (q::qs) ((none, "") : State) (step (name m)) = state := by
    refine Eq.trans ?_ hg
    apply congrArg (forIn (m := Id) (q::qs) ((none, "") : State))
    funext x s
    unfold step fields
    dsimp only [bind,pure]
    cases (List.mapM String.toInt? (x.splitOn ",")).bind (evaluate (name m)) <;> rfl
  rw [eq]
  cases state with | mk r a => cases r <;> rfl

/-- Exactly the replies of Main.answers, including both failure classes. -/
theorem exactReply (m : Mode) (qs : List String) (r : Page.Result String) :
    answers (name m) qs = r ↔ contract m qs r := by
  cases qs with
  | nil =>
    change Result.missing "no-question" = r ↔ _
    cases r <;> simp [contract,eq_comm]
  | cons q qs =>
    have ok (bs) : ((q::qs).mapM fields >>= run m) = some bs ↔ valid m (q::qs) bs := by
      change Option.bind _ (run m) = some bs ↔ _
      rw [Option.bind_eq_some_iff]
      simp only [valid, Facts.allSent]
    rw [batch]
    cases e : ((q::qs).mapM fields >>= run m) <;> cases r <;>
      simp only [contract, ← ok, e] <;> simp [eq_comm]
end Delivery
