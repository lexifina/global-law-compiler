import Split45

/-! A met premise for `Compose.Lia.splitCert`: twice a whole number is never one. glc-prov: method -/
namespace Compose.Lia

def odd : Guard := .eq (.mul 2 (.var 0)) (.lit 1)

theorem split_at (a : Env) (c : Nat → Prop) : ¬ odd.holds a c :=
  splitCert odd 0 0 [[(1, 1), (2, 2)]] [[(0, 1), (2, 2)]] (by decide) a c

end Compose.Lia
