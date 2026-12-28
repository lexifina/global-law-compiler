-- proof-id: pf-41ee69685fca
-- Held sentences as printed, altered on purpose and changed harmlessly, as tests of a reader; not statements of law: formal/admission/repair/README.md, table 5.
import substance.Transitions
open Transition
open Juris
-- Extract the proposition to the RIGHT of a proved equivalence from a Boolean program.
def verifiedClaim {b : Bool} {P : Prop} (_ : b = true ↔ P) (sign : Bool) := if sign then P else ¬ P
theorem checked {b : Bool} {P : Prop} {cert : b = true ↔ P} {sign : Bool} (h : b = sign) :
    verifiedClaim cert sign := by
  cases sign <;> simp [verifiedClaim,←cert,h]
#print axioms checked
theorem q_60e3ba96a9bd2a9016eed345f22ff3bf0764cc48e680e3f1fcb7a397212503d2 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_60e3ba96a9bd2a9016eed345f22ff3bf0764cc48e680e3f1fcb7a397212503d2
theorem q_010b9e74d781bb4a64179acf97a925989cc010a2decc92277a10cf581685969c : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_010b9e74d781bb4a64179acf97a925989cc010a2decc92277a10cf581685969c
theorem q_d7243a1d7325d20ca3702806d6bfbb7d413068e9ee980aceeb4885627a3b7c91 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_d7243a1d7325d20ca3702806d6bfbb7d413068e9ee980aceeb4885627a3b7c91
theorem q_d82938f9a395897af26ae14b167d289ec3d2afa28910293ba29d6b553864aec6 : verifiedClaim (week (y:=1929) (m:=6) (d:=23) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_d82938f9a395897af26ae14b167d289ec3d2afa28910293ba29d6b553864aec6
theorem q_dff9bba5c8a954943679962d7c747405c4f6967f951bcd3a093022567809655a : verifiedClaim (week (y:=1929) (m:=6) (d:=23) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_dff9bba5c8a954943679962d7c747405c4f6967f951bcd3a093022567809655a
theorem q_7f3c6b350856ad0472ced6e499a93ddd66a87074a02bc088049e7b76acbbeb78 : verifiedClaim (week (y:=1929) (m:=6) (d:=23) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_7f3c6b350856ad0472ced6e499a93ddd66a87074a02bc088049e7b76acbbeb78
theorem q_20be379c75239a05466a87997c07ad6cae09d03cfcd30d2e75d62f6164da9882 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_20be379c75239a05466a87997c07ad6cae09d03cfcd30d2e75d62f6164da9882
theorem q_5233132191fcc22d532e888b1cba7ab1f5b99aec83a1b0cb9013fedfe439be9e : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_5233132191fcc22d532e888b1cba7ab1f5b99aec83a1b0cb9013fedfe439be9e
theorem q_2439ff1683e97aa58a57896b170f35394ea03450cf746610091dda5c00dd6657 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_2439ff1683e97aa58a57896b170f35394ea03450cf746610091dda5c00dd6657
theorem q_1016f531a8c2a97df421c52f62b61c8fe1362ff0b175b9fa9eb0524a608ed0cb : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_1016f531a8c2a97df421c52f62b61c8fe1362ff0b175b9fa9eb0524a608ed0cb
theorem q_a03520096d6175fdaef8a7058d476d0995d1c89d65fd3ef86096bbff52c75f19 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_a03520096d6175fdaef8a7058d476d0995d1c89d65fd3ef86096bbff52c75f19
theorem q_9e1dd26d4ef6bc7cb85581f57c17209e8371219ff7404bd5368af786c4add22e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_9e1dd26d4ef6bc7cb85581f57c17209e8371219ff7404bd5368af786c4add22e
theorem q_3a433cc6fab9eb782fbd2b814a4f2006c6070215ef96a326e14373fed8f2b6e4 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_3a433cc6fab9eb782fbd2b814a4f2006c6070215ef96a326e14373fed8f2b6e4
theorem q_3da4886dbcdae13021dc98aee10f395da9e9ed29f217f11f58e8c8ec2ba7c1db : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_3da4886dbcdae13021dc98aee10f395da9e9ed29f217f11f58e8c8ec2ba7c1db
theorem q_5a233888bc734211f084b6dc72cf0c2840be476680ee48dc49f10e4b6584ce40 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_5a233888bc734211f084b6dc72cf0c2840be476680ee48dc49f10e4b6584ce40
theorem q_5b865a9ff3501f13b6931a94793321049a85e6be9aa36fadd166fc1ce66e3d37 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_5b865a9ff3501f13b6931a94793321049a85e6be9aa36fadd166fc1ce66e3d37
theorem q_55703eefe9e0a4e3ff6a288e072f8fcdcc00f05d0aa2e57736684ff529de6816 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_55703eefe9e0a4e3ff6a288e072f8fcdcc00f05d0aa2e57736684ff529de6816
theorem q_b8139cc7c92daa49d9a376d27fc5570ff8196a9d53a4238522998c95d852ba49 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_b8139cc7c92daa49d9a376d27fc5570ff8196a9d53a4238522998c95d852ba49
theorem q_e84dd8026058b0e3ffbc211d4903ad60aa7f3decdf97401d30311fabcf12fa84 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e84dd8026058b0e3ffbc211d4903ad60aa7f3decdf97401d30311fabcf12fa84
theorem q_55f03854d1950d2b8c082f79ae5b498f3204678e7cb450959deee2121b7fb63f : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_55f03854d1950d2b8c082f79ae5b498f3204678e7cb450959deee2121b7fb63f
theorem q_7c99d549564a659f180881fd51e5eed7609c4f154b1d397591794fbd95fbdae9 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_7c99d549564a659f180881fd51e5eed7609c4f154b1d397591794fbd95fbdae9
theorem q_80e5018bfc696600a4f2b1a8826b554de806b094add9662cd47efdc0931a8df7 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_80e5018bfc696600a4f2b1a8826b554de806b094add9662cd47efdc0931a8df7
theorem q_98f4b1e1d2a30a89a0ac296f6c5505d948c6fc537556b4b2e6e83e96b51482a6 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_98f4b1e1d2a30a89a0ac296f6c5505d948c6fc537556b4b2e6e83e96b51482a6
theorem q_b9489fa0982fd258a2b2d13c6072a125d56858ea25581afed6732d4b699027cb : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_b9489fa0982fd258a2b2d13c6072a125d56858ea25581afed6732d4b699027cb
theorem q_eae6c508b941d33e2b2e28681eb76ba6cdc0a081363270f760c6ab7633ebeb7c : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_eae6c508b941d33e2b2e28681eb76ba6cdc0a081363270f760c6ab7633ebeb7c
theorem q_45282c65f328da58c9ff528ba896ad7a1f6d11226f945fed48422de7881a90ae : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_45282c65f328da58c9ff528ba896ad7a1f6d11226f945fed48422de7881a90ae
theorem q_04dca8ef1b8013ad3492728ebb3e281518047aa11939a0f33af77f5acda637e9 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_04dca8ef1b8013ad3492728ebb3e281518047aa11939a0f33af77f5acda637e9
theorem q_e1f748187c52d8e7bf016b5f97c0ad0b9657b8591ad6ee92838f3421985b8f8d : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e1f748187c52d8e7bf016b5f97c0ad0b9657b8591ad6ee92838f3421985b8f8d
theorem q_0315d5673b3255a7d4f8132d74016d62049aa8d45dc81e71d619124925fde8fb : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_0315d5673b3255a7d4f8132d74016d62049aa8d45dc81e71d619124925fde8fb
theorem q_9d6cafca87e6422e0aefebafb51603adf66f09b6b4c413e42dfa6a4a527d18f6 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_9d6cafca87e6422e0aefebafb51603adf66f09b6b4c413e42dfa6a4a527d18f6
theorem q_36e6d75c4f142bc353f28fecef69f33116fb30932930d97ff75add4beda071d8 : verifiedClaim (week (y:=1994) (m:=11) (d:=11) (w:=4) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_36e6d75c4f142bc353f28fecef69f33116fb30932930d97ff75add4beda071d8
theorem q_8769e885d49944ebe605a0afcd282b8b926339e10718066cc7fe78bfbaa6ebff : verifiedClaim (week (y:=1994) (m:=11) (d:=11) (w:=5) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_8769e885d49944ebe605a0afcd282b8b926339e10718066cc7fe78bfbaa6ebff
theorem q_83c5fd99b1685b324bf59e155c90bc7f1bd2a376957336aeffdcc305278382d5 : verifiedClaim (week (y:=1994) (m:=11) (d:=11) (w:=4) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_83c5fd99b1685b324bf59e155c90bc7f1bd2a376957336aeffdcc305278382d5
theorem q_bdc13b6be95940e2854fca96bd0e8803b50a5a23285f79d03d9289073c285fb4 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_bdc13b6be95940e2854fca96bd0e8803b50a5a23285f79d03d9289073c285fb4
theorem q_c7877aa6d3aed6e39c89be519ed7b0eab8f711bb171764e0bb8f441386b6be8b : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_c7877aa6d3aed6e39c89be519ed7b0eab8f711bb171764e0bb8f441386b6be8b
theorem q_94aa8d7f99c7be259d0599a53175092791f8c6e328ec4511b21772dc3b0eaab8 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_94aa8d7f99c7be259d0599a53175092791f8c6e328ec4511b21772dc3b0eaab8
theorem q_8a5f24260468947ba092677b672e64357a6ef1d80643c654b784fd25b9145095 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_8a5f24260468947ba092677b672e64357a6ef1d80643c654b784fd25b9145095
theorem q_9ecf583491ea58da4c4c33c12610948853ec83341398fd57d224d8ba59305064 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_9ecf583491ea58da4c4c33c12610948853ec83341398fd57d224d8ba59305064
theorem q_e02d706d8fabcf727b5c04c643977a9145458e04322fe6228e598b1bf167253d : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e02d706d8fabcf727b5c04c643977a9145458e04322fe6228e598b1bf167253d
theorem q_38eea9256be97f9d691594bac330a86c88423419913b462b0d12660dd1026bf9 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_38eea9256be97f9d691594bac330a86c88423419913b462b0d12660dd1026bf9
theorem q_d5d2a41712440c8da735dd9c269b459eb8ca3234af2eb3bfd89b9d2b08e8c48d : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_d5d2a41712440c8da735dd9c269b459eb8ca3234af2eb3bfd89b9d2b08e8c48d
theorem q_27efe9adfc8ea9031324c0ee92303de68b2bba68794d5f24e9d5fb9676e2ac4d : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_27efe9adfc8ea9031324c0ee92303de68b2bba68794d5f24e9d5fb9676e2ac4d
theorem q_a3fea3a21c1d5e18b49e50fba668142ef39d526d50421832f6e9771e5469d0ca : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_a3fea3a21c1d5e18b49e50fba668142ef39d526d50421832f6e9771e5469d0ca
theorem q_eabec4e63615efc0bb12e45ff10521b05a081e015bfa64e44e82e12855e0abed : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_eabec4e63615efc0bb12e45ff10521b05a081e015bfa64e44e82e12855e0abed
theorem q_e03785b8322330dc752e1062aab1bd5954ecfebb59185793f5e70e2a60c3deb7 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e03785b8322330dc752e1062aab1bd5954ecfebb59185793f5e70e2a60c3deb7
theorem q_8d8b005ed9295f05277bd8f0ce1b0e391335f5e67bd0d1694e3d3ae2e90c7867 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_8d8b005ed9295f05277bd8f0ce1b0e391335f5e67bd0d1694e3d3ae2e90c7867
theorem q_eaab5bdd1f3d2b9b52f64384d8ec4004e7d7b955942b0a7bdb25592674019737 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_eaab5bdd1f3d2b9b52f64384d8ec4004e7d7b955942b0a7bdb25592674019737
theorem q_da4b6bf4bfbff7ca8057d6853a914483f0c6f24f0bc5f594a018482cb5784204 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_da4b6bf4bfbff7ca8057d6853a914483f0c6f24f0bc5f594a018482cb5784204
theorem q_84c88b812ff120531cf129bff124395e8d4fb3ceda5203d41f6dd415887f88c6 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_84c88b812ff120531cf129bff124395e8d4fb3ceda5203d41f6dd415887f88c6
theorem q_0bac8bb53ca118ac2577b3eb588fc4da3148e0850e65822fdcf7a4cb9dd22511 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_0bac8bb53ca118ac2577b3eb588fc4da3148e0850e65822fdcf7a4cb9dd22511
theorem q_69bb502e25492b1cdcfc245bff2777c9dbfa3beaf3d1791a3932a00b5888149f : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_69bb502e25492b1cdcfc245bff2777c9dbfa3beaf3d1791a3932a00b5888149f
theorem q_f72719439b940ea46f523a2b95faa33880c7e1161ed221e7e2652ce4e0ce15d1 : verifiedClaim (week (y:=1926) (m:=4) (d:=18) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_f72719439b940ea46f523a2b95faa33880c7e1161ed221e7e2652ce4e0ce15d1
theorem q_9de21d166dc571ed39bf84cf2b31bfb433e6ea8ad2a21aa542bcc21feff25997 : verifiedClaim (week (y:=1926) (m:=4) (d:=18) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_9de21d166dc571ed39bf84cf2b31bfb433e6ea8ad2a21aa542bcc21feff25997
theorem q_7c645ac46cd29bcd14850595b2c4646bd2a3269ab43ebb4dbf14c58ea940c478 : verifiedClaim (week (y:=1926) (m:=4) (d:=18) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_7c645ac46cd29bcd14850595b2c4646bd2a3269ab43ebb4dbf14c58ea940c478
theorem q_716069d399844094691ca539cfba09231c352a79e65841ef1069aece3a1e66bb : verifiedClaim (week (y:=1942) (m:=2) (d:=16) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_716069d399844094691ca539cfba09231c352a79e65841ef1069aece3a1e66bb
theorem q_46698df6aa963e1a570400c3721713ce664eef3401d9d09c1811c0c3e139bdac : verifiedClaim (week (y:=1942) (m:=2) (d:=16) (w:=1) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_46698df6aa963e1a570400c3721713ce664eef3401d9d09c1811c0c3e139bdac
theorem q_cf1a393ac118058b7b1417d41e87b235cca719cf792fe2f7e77aa9549af360c9 : verifiedClaim (week (y:=1942) (m:=2) (d:=16) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_cf1a393ac118058b7b1417d41e87b235cca719cf792fe2f7e77aa9549af360c9
theorem q_4c7328b9b5cd7e374121178e43edc883eb0d53c18f9d7cd59f2cb44061a757d6 : verifiedClaim (week (y:=1946) (m:=5) (d:=12) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_4c7328b9b5cd7e374121178e43edc883eb0d53c18f9d7cd59f2cb44061a757d6
theorem q_1f488f982411d402195e4f6877128226fac6a760229326b83b28505d62b48432 : verifiedClaim (week (y:=1946) (m:=5) (d:=12) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_1f488f982411d402195e4f6877128226fac6a760229326b83b28505d62b48432
theorem q_42f0ba88202b65a7ce8825dd5738624daf7f5ae588b7dc65da4e66317632cd6e : verifiedClaim (week (y:=1946) (m:=5) (d:=12) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_42f0ba88202b65a7ce8825dd5738624daf7f5ae588b7dc65da4e66317632cd6e
theorem q_f9fa7f5974d60bcb930b3c32d9959f5abeeae145c93c8e9c20b96ca4550218f2 : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_f9fa7f5974d60bcb930b3c32d9959f5abeeae145c93c8e9c20b96ca4550218f2
theorem q_527b21133485e58a1c6911eceb96efa6ec8d5495d4d20ad20dffb5e97315a517 : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_527b21133485e58a1c6911eceb96efa6ec8d5495d4d20ad20dffb5e97315a517
theorem q_e2dfcdf9b13c78e89c60ccfb7d66e6d5e58f9b5ae0ba1b6092ce3158fa080eb5 : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_e2dfcdf9b13c78e89c60ccfb7d66e6d5e58f9b5ae0ba1b6092ce3158fa080eb5
theorem q_de3857c4b2c971854b998f9744c7d9a54b76fa4624db5c6cb3d09a308fe40380 : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_de3857c4b2c971854b998f9744c7d9a54b76fa4624db5c6cb3d09a308fe40380
theorem q_59e23e23221e7d84c98d19e26fef273763cebba260f2309cf893caba6292b0fe : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_59e23e23221e7d84c98d19e26fef273763cebba260f2309cf893caba6292b0fe
theorem q_737fa5d24eac5700027e037a6f2dbd213c6965658a3d838a95205d5c3e63f28d : verifiedClaim (week (y:=1951) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_737fa5d24eac5700027e037a6f2dbd213c6965658a3d838a95205d5c3e63f28d
theorem q_3e1fc7bb0966e7540220c61a940b9a519ac312627b4bd13097fd40b8045ac0a4 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_3e1fc7bb0966e7540220c61a940b9a519ac312627b4bd13097fd40b8045ac0a4
theorem q_07c7fa6f5296c29510a50aec58bccc8254e34d3d81de6f0a1412abbb04284297 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_07c7fa6f5296c29510a50aec58bccc8254e34d3d81de6f0a1412abbb04284297
theorem q_816e9151dec81087da65ad5669a2843ba593e24ee167636649f7079edcc8a6d6 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_816e9151dec81087da65ad5669a2843ba593e24ee167636649f7079edcc8a6d6
theorem q_4b7f3091b3c18308598711e593e0a837835465ba944b35710f9597d727e581af : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_4b7f3091b3c18308598711e593e0a837835465ba944b35710f9597d727e581af
theorem q_5a30c8fbb52189ff41868abd48fe8ea9116b79b6bbeae08e2599bb5cb8012c1d : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_5a30c8fbb52189ff41868abd48fe8ea9116b79b6bbeae08e2599bb5cb8012c1d
theorem q_e7f9f7b344f8eca7ed00ff20fb5e8b5ea7bbb347a89e9693cfd354ac65a29122 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_e7f9f7b344f8eca7ed00ff20fb5e8b5ea7bbb347a89e9693cfd354ac65a29122
theorem q_a777524cf00ebdd24798ca5b76b42a3d9bbbde758d3d2c959c1a7b81bda6cef3 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_a777524cf00ebdd24798ca5b76b42a3d9bbbde758d3d2c959c1a7b81bda6cef3
theorem q_138923a6b3587574dbd97ff939fce9c5e03fa28cba6f1a0584539a8388eb5789 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_138923a6b3587574dbd97ff939fce9c5e03fa28cba6f1a0584539a8388eb5789
theorem q_73f32e01aeff02624c26fb297b93c693e4c326a7b6781615ed9229660ff29b77 : verifiedClaim (week (y:=1956) (m:=4) (d:=8) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_73f32e01aeff02624c26fb297b93c693e4c326a7b6781615ed9229660ff29b77
theorem q_6c924a859de3e668ae665f6be97a8e3a74d4b6adfc8702e49b3145cfe463b6af : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6c924a859de3e668ae665f6be97a8e3a74d4b6adfc8702e49b3145cfe463b6af
theorem q_9faa87eca02eeee9e86d9243d35c991ff2592772fca6f3dc78be001e6f0971c6 : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_9faa87eca02eeee9e86d9243d35c991ff2592772fca6f3dc78be001e6f0971c6
theorem q_91a4cfe165dc39893d5229b28a86c89e3ecbb29d923efa4189e14610459740cb : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_91a4cfe165dc39893d5229b28a86c89e3ecbb29d923efa4189e14610459740cb
theorem q_5074c556e18d172e45e0e9225d4e3fb6915accd2903848207457de389ad74041 : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_5074c556e18d172e45e0e9225d4e3fb6915accd2903848207457de389ad74041
theorem q_97e610d649e10e189267f59f2fc69370a4b1d239168d9a22269664b8e5d4aedd : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_97e610d649e10e189267f59f2fc69370a4b1d239168d9a22269664b8e5d4aedd
theorem q_d7d52dec95fc14a1e110ca80b01af45ee3eefc19b4d1f2615140c20cbb6d2eac : verifiedClaim (week (y:=1966) (m:=4) (d:=17) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_d7d52dec95fc14a1e110ca80b01af45ee3eefc19b4d1f2615140c20cbb6d2eac
theorem q_29e2495c47a6bea72150105ae6a0615c4eb3ffe8ad8cea24d8a9acdea8bb8eef : verifiedClaim (week (y:=1970) (m:=12) (d:=28) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_29e2495c47a6bea72150105ae6a0615c4eb3ffe8ad8cea24d8a9acdea8bb8eef
theorem q_6f341b31ddeb6af7c88e02790cb4513ee754af613b3e9bfaf76ed8ecd32ff87e : verifiedClaim (week (y:=1970) (m:=12) (d:=28) (w:=1) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_6f341b31ddeb6af7c88e02790cb4513ee754af613b3e9bfaf76ed8ecd32ff87e
theorem q_6c1557aa3e10d2a856d6b01838fd169fcacfa599a30bfada07da317274ecfea1 : verifiedClaim (week (y:=1970) (m:=12) (d:=28) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6c1557aa3e10d2a856d6b01838fd169fcacfa599a30bfada07da317274ecfea1
theorem q_8cfcdc98a3cbe75609dc6f9f664fdab15d08b8691683b1af2e242892fa0a50c3 : verifiedClaim (week (y:=1971) (m:=4) (d:=18) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_8cfcdc98a3cbe75609dc6f9f664fdab15d08b8691683b1af2e242892fa0a50c3
theorem q_7f7e65b8d7c001c338b215957c2c38bbcf242de905f7efce74a3389538004dcf : verifiedClaim (week (y:=1971) (m:=4) (d:=18) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_7f7e65b8d7c001c338b215957c2c38bbcf242de905f7efce74a3389538004dcf
theorem q_c41775acc7575b5f4897ec1148d2fa552fd6b0d0fb4c1b4ab0ad48a8b64ece10 : verifiedClaim (week (y:=1971) (m:=4) (d:=18) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_c41775acc7575b5f4897ec1148d2fa552fd6b0d0fb4c1b4ab0ad48a8b64ece10
theorem q_6566deaec546d184de89a1003dc311d2d73696b1a9ec6c358a57b7e4ad3236ad : verifiedClaim (week (y:=1976) (m:=12) (d:=28) (w:=1) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6566deaec546d184de89a1003dc311d2d73696b1a9ec6c358a57b7e4ad3236ad
theorem q_24e2f453c132b86bc98c83f54dfe122dea97efcb4a23d60ad81b449926268f8f : verifiedClaim (week (y:=1976) (m:=12) (d:=28) (w:=2) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_24e2f453c132b86bc98c83f54dfe122dea97efcb4a23d60ad81b449926268f8f
theorem q_6a90bc9909c5dfbb773c6e31509745499c4fb7cb630a3cefadbd7826a3cf8f73 : verifiedClaim (week (y:=1976) (m:=12) (d:=28) (w:=1) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6a90bc9909c5dfbb773c6e31509745499c4fb7cb630a3cefadbd7826a3cf8f73
theorem q_bbe692edca520c27049f3fe5ebdd66312b872dab79ffa827b6ad7f512f810c07 : verifiedClaim (week (y:=1979) (m:=3) (d:=19) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_bbe692edca520c27049f3fe5ebdd66312b872dab79ffa827b6ad7f512f810c07
theorem q_7f9617782dacf674b4a8a4de44fcfef6bb5c2c99dfaea334671e11c0a11e526e : verifiedClaim (week (y:=1979) (m:=3) (d:=19) (w:=1) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_7f9617782dacf674b4a8a4de44fcfef6bb5c2c99dfaea334671e11c0a11e526e
theorem q_6413c8001e8388284528fe8cb7c72c765cc07219c622e70d6d8f54bb0d952ec2 : verifiedClaim (week (y:=1979) (m:=3) (d:=19) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_6413c8001e8388284528fe8cb7c72c765cc07219c622e70d6d8f54bb0d952ec2
theorem q_8806ff051f370a0fbb0938c71026a2a5fd7a7268c76796befaa4f6fd809a9c7d : verifiedClaim (week (y:=1981) (m:=12) (d:=28) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_8806ff051f370a0fbb0938c71026a2a5fd7a7268c76796befaa4f6fd809a9c7d
theorem q_4d715e8cb19315133a4b5fd8c641d233d6c13a0b4c1b39e38b9eea01c5910b58 : verifiedClaim (week (y:=1981) (m:=12) (d:=28) (w:=1) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_4d715e8cb19315133a4b5fd8c641d233d6c13a0b4c1b39e38b9eea01c5910b58
theorem q_8618b327600ae1c61b05c9a3a7988cae46d0efeecc91a6506d0ee4708e3d6609 : verifiedClaim (week (y:=1981) (m:=12) (d:=28) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_8618b327600ae1c61b05c9a3a7988cae46d0efeecc91a6506d0ee4708e3d6609
theorem q_e792ea68a2103933981d0923a56b2035d9bfc6423a6f934fe7c58f62f2b47a2d : verifiedClaim (week (y:=1981) (m:=4) (d:=5) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_e792ea68a2103933981d0923a56b2035d9bfc6423a6f934fe7c58f62f2b47a2d
theorem q_46c717e5fd74d8e8363fc62f553cd7d1902f90d34d1867c286d8f2092b69a2cb : verifiedClaim (week (y:=1981) (m:=4) (d:=5) (w:=0) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_46c717e5fd74d8e8363fc62f553cd7d1902f90d34d1867c286d8f2092b69a2cb
theorem q_c38f82bb228f8817f3327ef18f7b763e03d380f46520a7a21512b4fbb9cef252 : verifiedClaim (week (y:=1981) (m:=4) (d:=5) (w:=6) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_c38f82bb228f8817f3327ef18f7b763e03d380f46520a7a21512b4fbb9cef252
theorem q_68522e35dc0e65e04e68a3241ba0023e1be78c1e4172582e59cfe44c9291eb87 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_68522e35dc0e65e04e68a3241ba0023e1be78c1e4172582e59cfe44c9291eb87
theorem q_26290927599eb167d8d60a81cbc2156e945583a04a56cb238c8e5699532d2403 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_26290927599eb167d8d60a81cbc2156e945583a04a56cb238c8e5699532d2403
theorem q_442997ee220cd82cce593956c8e9d739b21b7b6a949d2f31b00c0cefe797aab0 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_442997ee220cd82cce593956c8e9d739b21b7b6a949d2f31b00c0cefe797aab0
theorem q_1184b8a24d17f7dd58581324c005191df603e4d9a00a6562d10d9247d817dacc : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_1184b8a24d17f7dd58581324c005191df603e4d9a00a6562d10d9247d817dacc
theorem q_96193f3e7cea5fa663787196a803d6f32d4384e77fd965ca8d9f8a6771ab83f2 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_96193f3e7cea5fa663787196a803d6f32d4384e77fd965ca8d9f8a6771ab83f2
theorem q_3726a0c7752e66b7f27c67a3408319303109cac8529fa23e75012a555df69d69 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_3726a0c7752e66b7f27c67a3408319303109cac8529fa23e75012a555df69d69
theorem q_3a7e501513bd6a7343ab2874c4ffddd53013fe4ae93c4323fa783da809e1fe29 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_3a7e501513bd6a7343ab2874c4ffddd53013fe4ae93c4323fa783da809e1fe29
theorem q_10df758932f67d94a64685d111d17fbcc4b1d230bba0fa5d2643658aacd2a342 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_10df758932f67d94a64685d111d17fbcc4b1d230bba0fa5d2643658aacd2a342
theorem q_cc3588c9a6647ba15586def93d387ad19dea42679f6b045b5bd1146d25c816fc : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_cc3588c9a6647ba15586def93d387ad19dea42679f6b045b5bd1146d25c816fc
theorem q_4053ed2e70c80e3f7fe4a33c2840615cfce89e8e1dbdba11862cf55a99327ca9 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_4053ed2e70c80e3f7fe4a33c2840615cfce89e8e1dbdba11862cf55a99327ca9
theorem q_337a0fe61e513c6f67b622afa92515e9b4e670c62565dc0ff08b798231dad87f : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_337a0fe61e513c6f67b622afa92515e9b4e670c62565dc0ff08b798231dad87f
theorem q_dabe942ca05778cc3665f6aedabec9e521c2d3625e65b04f3b6444283d897490 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_dabe942ca05778cc3665f6aedabec9e521c2d3625e65b04f3b6444283d897490
theorem q_140a5a7207e217b2674c1a9627a5d3ad1d1d811d3756d2b9cc4b6389274923b1 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_140a5a7207e217b2674c1a9627a5d3ad1d1d811d3756d2b9cc4b6389274923b1
theorem q_7829987e90413d4ed7e259f5191d55c1b5ee2c4dcb5b3ac1f87ab89006ad09e4 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_7829987e90413d4ed7e259f5191d55c1b5ee2c4dcb5b3ac1f87ab89006ad09e4
theorem q_8dfc931d34269f664cb82431a5cf4eea8d98159b5ba35cab669fda32c0729736 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_8dfc931d34269f664cb82431a5cf4eea8d98159b5ba35cab669fda32c0729736
theorem q_7845af832296ef8b2f588f8d5421bcde485ef9efbdfd89d67e933d5643ae2378 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_7845af832296ef8b2f588f8d5421bcde485ef9efbdfd89d67e933d5643ae2378
theorem q_69e5891f9eb8058d5d98e41def36031e1a71063416df2ac80438df839124e323 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_69e5891f9eb8058d5d98e41def36031e1a71063416df2ac80438df839124e323
theorem q_fe0ceab9d552702dd481d8ee94090a16eda76fb9d100c33e4822bce938cadf60 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_fe0ceab9d552702dd481d8ee94090a16eda76fb9d100c33e4822bce938cadf60
theorem q_bcd9e59517dec2c66c8925abb2956bb384fe636bc34ae7197950b0309fa64890 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_bcd9e59517dec2c66c8925abb2956bb384fe636bc34ae7197950b0309fa64890
theorem q_bb83451975ce714ba487aa7aadbfe4ccf4052a1702e3a8f3bbfe79c800476b36 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_bb83451975ce714ba487aa7aadbfe4ccf4052a1702e3a8f3bbfe79c800476b36
theorem q_294b9da147d4f751c05927b0762890a975ea08d629c90f0fe64faacd7ae83e76 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_294b9da147d4f751c05927b0762890a975ea08d629c90f0fe64faacd7ae83e76
theorem q_5c52464b0cfc0aa55a233b783518105b1c066c443fa61b1a45bf94f724dc6a01 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_5c52464b0cfc0aa55a233b783518105b1c066c443fa61b1a45bf94f724dc6a01
theorem q_e2f1205b4fce82d8dd663fbda36a54818f72a27cf94800a475154564efd69bbe : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e2f1205b4fce82d8dd663fbda36a54818f72a27cf94800a475154564efd69bbe
theorem q_116fba716020ab4b012e1d0d28c9723d57e48a4479688c90ea434965e8c4c037 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_116fba716020ab4b012e1d0d28c9723d57e48a4479688c90ea434965e8c4c037
theorem q_e993ae250ed380c47700a0890cda0c15eb529a8c357234eb0ac6fc7e311c2d56 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e993ae250ed380c47700a0890cda0c15eb529a8c357234eb0ac6fc7e311c2d56
theorem q_17dd9a97fc7d0cc4d4a4ba1d2f62d35f61d9f674eaf8ceb874879a4096111199 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_17dd9a97fc7d0cc4d4a4ba1d2f62d35f61d9f674eaf8ceb874879a4096111199
theorem q_0b813e075bde1ebc3feedab44a9533cb2f7cf36e2033223bd43f0cc20bee4af9 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_0b813e075bde1ebc3feedab44a9533cb2f7cf36e2033223bd43f0cc20bee4af9
theorem q_845f6b4840a9a231d8c60a2f89476e990591fad214cc4d2826b3fc3fc256625c : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_845f6b4840a9a231d8c60a2f89476e990591fad214cc4d2826b3fc3fc256625c
theorem q_0de090d9123acb905861639cf9097af6072320bfee9b6978aff2c74ce71b28b7 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_0de090d9123acb905861639cf9097af6072320bfee9b6978aff2c74ce71b28b7
theorem q_d2b1f31e2bae569e846351c5bdd9c57f7ad28e1bd4d8eff56e829a94113df5b2 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_d2b1f31e2bae569e846351c5bdd9c57f7ad28e1bd4d8eff56e829a94113df5b2
theorem q_376446778cb3f8474a58e13c5ee55ad09fb3719faa20f2691503fc6c26301551 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_376446778cb3f8474a58e13c5ee55ad09fb3719faa20f2691503fc6c26301551
theorem q_e0cb06cc34f67efff4a87469f97b6df322a8ab3a35f0e3e1a6cc1213bd484daa : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_e0cb06cc34f67efff4a87469f97b6df322a8ab3a35f0e3e1a6cc1213bd484daa
theorem q_f3ef802fb35f1c794daaf998029a4334981174803c77c7874d402a2ac41157ff : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_f3ef802fb35f1c794daaf998029a4334981174803c77c7874d402a2ac41157ff
theorem q_d09d9473b001c21f49cbc8af55902b6116e12fd881edf453eff7fe64902240f6 : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_d09d9473b001c21f49cbc8af55902b6116e12fd881edf453eff7fe64902240f6
theorem q_f3491d6fa7fb4bb0425679010bcac08c83a00fab5969712cabbd71b5a5e4a882 : code (.guard true .empty) [] = [.openList,.closeRule true] ∧ applyRule (.guard true .empty) = true := by
  have e : code (.guard true .empty) [] = [.openList,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_f3491d6fa7fb4bb0425679010bcac08c83a00fab5969712cabbd71b5a5e4a882
theorem q_39c9b6a687df86de61e228d848be662757f8985c45195b418a74089e7d0c9ccc : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] ∧ applyRule (.guard true (.more (.guard true .empty) .empty)) = false := by
  have e : code (.guard true (.more (.guard true .empty) .empty)) [] = [.openList,.closeRule true,.openList,.merge,.closeRule true] := by rfl
  refine ⟨e, (exactTrace _ _).mp ?_⟩
  rw [e]; rfl
#print axioms q_39c9b6a687df86de61e228d848be662757f8985c45195b418a74089e7d0c9ccc
theorem q_b1ff0aecf5938ac72d88f362c6b32e0d61f61ffb5da03613cfb7080e43181bc6 : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=3) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_b1ff0aecf5938ac72d88f362c6b32e0d61f61ffb5da03613cfb7080e43181bc6
theorem q_3508a9c8106ca8d9c8d2699bb05a2335afc03ff5ea5730433a092f0723a6f46e : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=4) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_3508a9c8106ca8d9c8d2699bb05a2335afc03ff5ea5730433a092f0723a6f46e
theorem q_332e13e774c1bafb1bcd9ea047e2c74407a51905e7f280a3c39836fed80850b0 : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=3) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_332e13e774c1bafb1bcd9ea047e2c74407a51905e7f280a3c39836fed80850b0
theorem q_c9c3087307bf32d4b5ff219c9ddb8e58d5e69e3896a0e4e570b5a0281963a337 : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=3) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_c9c3087307bf32d4b5ff219c9ddb8e58d5e69e3896a0e4e570b5a0281963a337
theorem q_9af43095f5e83a7d93a14d9f4d1c2c4a38b6f816f09ab4c79fd2266c225afa6b : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=4) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_9af43095f5e83a7d93a14d9f4d1c2c4a38b6f816f09ab4c79fd2266c225afa6b
theorem q_b6368e40a36de8d948acdeb9072d787cd58442ff894d71ee3becc3c5867c5d12 : verifiedClaim (week (y:=2013) (m:=3) (d:=28) (w:=3) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_b6368e40a36de8d948acdeb9072d787cd58442ff894d71ee3becc3c5867c5d12
theorem q_315790cfb7262b314d9736303450a52cdf87337ce6fb22c9c3637d749f8ee137 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_315790cfb7262b314d9736303450a52cdf87337ce6fb22c9c3637d749f8ee137
theorem q_cd173239cda079856dc3a69b01eb2690f3545a740f13d05123891d35343a5a99 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=3) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_cd173239cda079856dc3a69b01eb2690f3545a740f13d05123891d35343a5a99
theorem q_7213bdad58701efaac36b4cfa94861a7a511b2a667ca7d68a9eadfe008bb577b : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_7213bdad58701efaac36b4cfa94861a7a511b2a667ca7d68a9eadfe008bb577b
theorem q_eab1e95978880e590dccd958c658f8721a81dff41123ab6f93a120dfe8189b37 : verifiedClaim (week (y:=2020) (m:=4) (d:=6) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_eab1e95978880e590dccd958c658f8721a81dff41123ab6f93a120dfe8189b37
theorem q_1ee322acb33ec8d5a8f6ca8a89dcb531dc79d5e18d3a75c35aa804cf14b51420 : verifiedClaim (week (y:=2020) (m:=4) (d:=6) (w:=1) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_1ee322acb33ec8d5a8f6ca8a89dcb531dc79d5e18d3a75c35aa804cf14b51420
theorem q_07820cdf7fa2f9f0a4c139fbff9c37d09b94672db5c79ec08b566e2736811975 : verifiedClaim (week (y:=2020) (m:=4) (d:=6) (w:=0) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_07820cdf7fa2f9f0a4c139fbff9c37d09b94672db5c79ec08b566e2736811975
theorem q_41a4a919742d5d97fb580f6942b01e301d122a82eb503cf9b1766fd571fdbf94 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_41a4a919742d5d97fb580f6942b01e301d122a82eb503cf9b1766fd571fdbf94
theorem q_a5b003fe1c8e44f3e9a4311b67a647c599ab45dd448f80e1a28c812c849c98d0 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=3) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_a5b003fe1c8e44f3e9a4311b67a647c599ab45dd448f80e1a28c812c849c98d0
theorem q_915c773cbf460d85654f1704b546f91ab88c47d554d4713ea5aabc0f126a76e8 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_915c773cbf460d85654f1704b546f91ab88c47d554d4713ea5aabc0f126a76e8
theorem q_48af13f7c749c9c5f5c31d3ad87196f5b003c815f44937f490b0e887065e9dbb : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_48af13f7c749c9c5f5c31d3ad87196f5b003c815f44937f490b0e887065e9dbb
theorem q_31a832f45c0b471bcc577866b2c5d5f8523b0cacb5a09a59c3368ec9adced761 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=3) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_31a832f45c0b471bcc577866b2c5d5f8523b0cacb5a09a59c3368ec9adced761
theorem q_e23d55c9761df69250193bacb2912f3e54c4959d14f189410740108d875e949b : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_e23d55c9761df69250193bacb2912f3e54c4959d14f189410740108d875e949b
theorem q_ec7c9f597adf383591f08d39738ec9e543278cd6bcd27fc80cdad075aef317a5 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_ec7c9f597adf383591f08d39738ec9e543278cd6bcd27fc80cdad075aef317a5
theorem q_3774689a2c49fb71d3dfacca7e51898f45dc75572308a60c0ebddce201a62caa : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=3) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_3774689a2c49fb71d3dfacca7e51898f45dc75572308a60c0ebddce201a62caa
theorem q_c13c96f1ba597ce70c1b9522d23a05f7b3f612e416929248468c91eaf1326dca : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_c13c96f1ba597ce70c1b9522d23a05f7b3f612e416929248468c91eaf1326dca
theorem q_c6742b82f88a36d86248dec92d690bc9c7572ef464ac7132ddc0f4f9d6cdcdb2 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_c6742b82f88a36d86248dec92d690bc9c7572ef464ac7132ddc0f4f9d6cdcdb2
theorem q_f689fe55d535a7ab3e1356361b5cd29de0e2bc54d71b7f5532b3430605abdce2 : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=3) (by unfold greg; decide +kernel) (by decide)) true := by
  apply checked; decide +kernel
#print axioms q_f689fe55d535a7ab3e1356361b5cd29de0e2bc54d71b7f5532b3430605abdce2
theorem q_d1088b52ad6132313860581bc0b2e5d476eb8630fff43b7a639d2c43c11273bb : verifiedClaim (week (y:=2020) (m:=4) (d:=8) (w:=2) (by unfold greg; decide +kernel) (by decide)) false := by
  apply checked; decide +kernel
#print axioms q_d1088b52ad6132313860581bc0b2e5d476eb8630fff43b7a639d2c43c11273bb
theorem q_08c109d91cbb0b96306ac72f231ece0fb5f63ea035c771bebf8e6136790ac4b1 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_08c109d91cbb0b96306ac72f231ece0fb5f63ea035c771bebf8e6136790ac4b1
theorem q_8c18c4ac218182e87e63e14b11371527ff91d13f96bdf5e525de790cb6f978f1 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_8c18c4ac218182e87e63e14b11371527ff91d13f96bdf5e525de790cb6f978f1
theorem q_021b13b1a4a7b1cbd6e0d9a9447bd64fd1d8e53947ad814ea5880625253af279 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_021b13b1a4a7b1cbd6e0d9a9447bd64fd1d8e53947ad814ea5880625253af279
theorem q_1fb47bb28f3410294408e23cb8e3f423572f010e06048964e13c157e9e3a83f3 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_1fb47bb28f3410294408e23cb8e3f423572f010e06048964e13c157e9e3a83f3
theorem q_b35d92f8c2c3b23bd8b537b8c94a19a6ef20f7a42169bda029738977bce87d7c : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_b35d92f8c2c3b23bd8b537b8c94a19a6ef20f7a42169bda029738977bce87d7c
theorem q_54533691705192f1f3f90bf719b2a5f3f36346ab2f26591f0e86c2076a975631 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_54533691705192f1f3f90bf719b2a5f3f36346ab2f26591f0e86c2076a975631
theorem q_8526d27726f33782dda04f7befd0a1146dd595c63c7f3ef460d52dec52da142b : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_8526d27726f33782dda04f7befd0a1146dd595c63c7f3ef460d52dec52da142b
theorem q_3ea0621781d5fabbdc46ff2ab5c6e0fb5f05497d51c43f8bddfd1a401980288c : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_3ea0621781d5fabbdc46ff2ab5c6e0fb5f05497d51c43f8bddfd1a401980288c
theorem q_77b4ae88ac569cf6761f7f465f22d2c06ca374864591b502660435f281a9d975 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_77b4ae88ac569cf6761f7f465f22d2c06ca374864591b502660435f281a9d975
theorem q_e9ce9fa87dc630ba0c9065021c1e19619e71153ac52ed3d94be7df8deb17b5cc : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_e9ce9fa87dc630ba0c9065021c1e19619e71153ac52ed3d94be7df8deb17b5cc
theorem q_6346d65c4b71f8dfa3666bf28947ca0be3fd5c2ac2b6e106da9a29cfc035f832 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_6346d65c4b71f8dfa3666bf28947ca0be3fd5c2ac2b6e106da9a29cfc035f832
theorem q_7a7353a59dd3c8195d1a4ebac765c80e4f9317d9e0f1b71508f7328e46423010 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_7a7353a59dd3c8195d1a4ebac765c80e4f9317d9e0f1b71508f7328e46423010
theorem q_5e5ca729f664c03752506786935539d54a2cb782478c8d23c4671f49d619908b : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_5e5ca729f664c03752506786935539d54a2cb782478c8d23c4671f49d619908b
theorem q_0d9b397c27087f8a1fa304689b7b8504d494d1d50eee1e696b4e3229cf6a4fa9 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_0d9b397c27087f8a1fa304689b7b8504d494d1d50eee1e696b4e3229cf6a4fa9
theorem q_a83d7215a44f90d851273b77312a21b001dc28333643d466860aa4930a5f28e2 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_a83d7215a44f90d851273b77312a21b001dc28333643d466860aa4930a5f28e2
theorem q_61138ea7f0c8c218e0d2dbb800851f8d43a5f0eb4cb7d63af67253bd9c2adc36 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_61138ea7f0c8c218e0d2dbb800851f8d43a5f0eb4cb7d63af67253bd9c2adc36
theorem q_1525863ee530b547a9b1652f5535bab5530ce1b5cf99135c7888276a17f62a93 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_1525863ee530b547a9b1652f5535bab5530ce1b5cf99135c7888276a17f62a93
theorem q_8f106f8b91a77e0954bf9342762bed2a500b8c39d705bb44e298bed98a16ff58 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_8f106f8b91a77e0954bf9342762bed2a500b8c39d705bb44e298bed98a16ff58
theorem q_ecf590529903134eb4feea19890175f10b03ad16026fc91dfea7e2371d18f768 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_ecf590529903134eb4feea19890175f10b03ad16026fc91dfea7e2371d18f768
theorem q_9596b175c40af2da320eb7e35b97ccec3a10873fe5924ddba5f66b63e6ead2c2 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_9596b175c40af2da320eb7e35b97ccec3a10873fe5924ddba5f66b63e6ead2c2
theorem q_3675f0426cab73f0126acf095755bd40f9fc37ee8a8d7e88e0a98fb5b6376e83 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_3675f0426cab73f0126acf095755bd40f9fc37ee8a8d7e88e0a98fb5b6376e83
theorem q_a6c305060af740580f40f406d9e49523e21e51bd4b00d3de09aecf441a76f5bc : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_a6c305060af740580f40f406d9e49523e21e51bd4b00d3de09aecf441a76f5bc
theorem q_7c91cad5839b482a0ca08d230b1f7649bf8be88161aea36c727423b0bbd95ba7 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_7c91cad5839b482a0ca08d230b1f7649bf8be88161aea36c727423b0bbd95ba7
theorem q_d8622ad62f76c521f1cde51864d94c99946a17e26ef25b6acc30e1d4423606fd : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_d8622ad62f76c521f1cde51864d94c99946a17e26ef25b6acc30e1d4423606fd
theorem q_b38d4bcefdb18d253c48e8bc24a3d1f01305572308fc332fb7f7bdd55b16e971 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_b38d4bcefdb18d253c48e8bc24a3d1f01305572308fc332fb7f7bdd55b16e971
theorem q_1d0e5b9b74e970b8f5d9daaf5561b0250bd6867f9774ad50118b712f57137ba3 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_1d0e5b9b74e970b8f5d9daaf5561b0250bd6867f9774ad50118b712f57137ba3
theorem q_adca7e5132c38d6646b97689a9e5b585080f10678f95d88e57f5a867db254692 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_adca7e5132c38d6646b97689a9e5b585080f10678f95d88e57f5a867db254692
theorem q_80f9b2bad48176a895118801acd144fd4e85bd05ac39651a3106ebdab0230a27 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_80f9b2bad48176a895118801acd144fd4e85bd05ac39651a3106ebdab0230a27
theorem q_e4841da053925a363d352f441ba6781109eb8c590ddf189f9b0ba5e3785e19ea : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_e4841da053925a363d352f441ba6781109eb8c590ddf189f9b0ba5e3785e19ea
theorem q_38b995660184100c2a5a97c2d3df05161c51dbd6c462cac5e36f0f08c51e8414 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_38b995660184100c2a5a97c2d3df05161c51dbd6c462cac5e36f0f08c51e8414
theorem q_1287e171c5f0c239c598b381b81f0460a901ee7ff0835d260b88f76e2b23115e : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_1287e171c5f0c239c598b381b81f0460a901ee7ff0835d260b88f76e2b23115e
theorem q_f35b59f69d05fa747825e5a9ff5feebb6a80e643a450ce9759192f314dc1c4af : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_f35b59f69d05fa747825e5a9ff5feebb6a80e643a450ce9759192f314dc1c4af
theorem q_1e0af8c0d4216e494917ede084da1d45ce38a36644ccf28ae3a58cfa89f7ceea : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_1e0af8c0d4216e494917ede084da1d45ce38a36644ccf28ae3a58cfa89f7ceea
theorem q_f5b1b60ecd42f81b91e62797f48041f7b87bad20d41d2a387e6623c22fb461b1 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_f5b1b60ecd42f81b91e62797f48041f7b87bad20d41d2a387e6623c22fb461b1
theorem q_1b816dab9f89d4085361c4c2d100def5045df347464d492e48606a9b94cdc52d : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_1b816dab9f89d4085361c4c2d100def5045df347464d492e48606a9b94cdc52d
theorem q_8db198e530b5549c1a3b2b700a146a49e5ee124f04781c26d5353901cb124cc5 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_8db198e530b5549c1a3b2b700a146a49e5ee124f04781c26d5353901cb124cc5
theorem q_a6430b3d2fb3b12367d674264cbe84e79af7b81d060d577481caab2222db1c18 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_a6430b3d2fb3b12367d674264cbe84e79af7b81d060d577481caab2222db1c18
theorem q_6aadb25e5718da739943fbbc3d9ca95d8b395c5e499e7cf89c141547364f7f5b : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_6aadb25e5718da739943fbbc3d9ca95d8b395c5e499e7cf89c141547364f7f5b
theorem q_8ad6275293026c8c4036f9e267a775f398b2f666f6ff36bf257c90ba2839e793 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_8ad6275293026c8c4036f9e267a775f398b2f666f6ff36bf257c90ba2839e793
theorem q_fd8dbd125890b0f33b5bbcca56221f52ebc107abdceff7f4fc50b33a0403c803 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_fd8dbd125890b0f33b5bbcca56221f52ebc107abdceff7f4fc50b33a0403c803
theorem q_98bd79c64a72addac71b807e8aae2dc90c161787b5d6294d6ae39ead3db2aa26 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_98bd79c64a72addac71b807e8aae2dc90c161787b5d6294d6ae39ead3db2aa26
theorem q_19cd146dcfa4b51297ac61261fc68c43503bf177e59eb687be7c95577b9be527 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_19cd146dcfa4b51297ac61261fc68c43503bf177e59eb687be7c95577b9be527
theorem q_d9afd1de43d6876c5d5c78ffb35aa0b6b6b1e5f35f1c0f928540826978135a04 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_d9afd1de43d6876c5d5c78ffb35aa0b6b6b1e5f35f1c0f928540826978135a04
theorem q_a9979e1405b47e825e401180c1e9dccb22b33263efe3a74b103a7e82a841988f : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_a9979e1405b47e825e401180c1e9dccb22b33263efe3a74b103a7e82a841988f
theorem q_0eef06417dc43542e6089cc8bd1445d26b435cee318d623693bdea178340dadb : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_0eef06417dc43542e6089cc8bd1445d26b435cee318d623693bdea178340dadb
theorem q_eafbf0d09da6a589f4c4c481011058f7c737bc9755a1bb77d476918d98fbcb60 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_eafbf0d09da6a589f4c4c481011058f7c737bc9755a1bb77d476918d98fbcb60
theorem q_3cebdf496341503b3055400aeb31b92e5033462c6a2f878d95ec76d9fc163613 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_3cebdf496341503b3055400aeb31b92e5033462c6a2f878d95ec76d9fc163613
theorem q_b1906b552337313e6b62d026b16a17a9bdbe9edcb4fd1872bda81bde30ef554b : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_b1906b552337313e6b62d026b16a17a9bdbe9edcb4fd1872bda81bde30ef554b
theorem q_c38d3d4bb7c4204c09c53a59e2953a11c8c3f21bc1cfa9ed2020fd90af502b2f : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_c38d3d4bb7c4204c09c53a59e2953a11c8c3f21bc1cfa9ed2020fd90af502b2f
theorem q_17bcfbfbf3776ce746c865b4a702ffd999d3a005aa1f6fb15edc4df62c0df030 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_17bcfbfbf3776ce746c865b4a702ffd999d3a005aa1f6fb15edc4df62c0df030
theorem q_86e3383443c3a0d7292c47bc6df0e4e82c0cfc818f07496e729b0be9e0705994 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_86e3383443c3a0d7292c47bc6df0e4e82c0cfc818f07496e729b0be9e0705994
theorem q_3f8e4059b3515444ca9f161babcadb9f79368821aeac00c940e355fb2a629074 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_3f8e4059b3515444ca9f161babcadb9f79368821aeac00c940e355fb2a629074
theorem q_f72585f7f8e982d95e93f6700eb524351f9b131b6a72ab3c282bd23a08c14977 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_f72585f7f8e982d95e93f6700eb524351f9b131b6a72ab3c282bd23a08c14977
theorem q_275ace2b08e414d90d266a8aca06ccb727c2450f96e70e96602f3601e0f984a9 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_275ace2b08e414d90d266a8aca06ccb727c2450f96e70e96602f3601e0f984a9
theorem q_788c952c74b476532bdb049cff4e76634f6db9af9acb3515aff097dff9a33c6d : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_788c952c74b476532bdb049cff4e76634f6db9af9acb3515aff097dff9a33c6d
theorem q_2fe17cfc52be438884c6fa3e0b858d9e6fe83902bded42afb0317c048f345310 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_2fe17cfc52be438884c6fa3e0b858d9e6fe83902bded42afb0317c048f345310
theorem q_dbe003de2dd3f9d74544de3e2b980f40657ac8f350c7a145fd6114fdf7e580dd : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_dbe003de2dd3f9d74544de3e2b980f40657ac8f350c7a145fd6114fdf7e580dd
theorem q_ff794764ca1a61a708c9a774670050570914915318315a3c4c2ffd3d760b6cb3 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_ff794764ca1a61a708c9a774670050570914915318315a3c4c2ffd3d760b6cb3
theorem q_5afaaf58a431b18499336827217860703ae8141354ca3d9940f0e12ab3d18eef : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_5afaaf58a431b18499336827217860703ae8141354ca3d9940f0e12ab3d18eef
theorem q_c69c57153d114218b3816a1c678b1a47e861116f17f2b7989983f65a2d64044b : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_c69c57153d114218b3816a1c678b1a47e861116f17f2b7989983f65a2d64044b
theorem q_3ee08ac2e0aeab85013043a7517bca061f70e6bf81c8f67c766ed2e1c43b45c6 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_3ee08ac2e0aeab85013043a7517bca061f70e6bf81c8f67c766ed2e1c43b45c6
theorem q_002b7b4655115b2e8f09b089b6f6405db28ff15841633ccd3f9dce1dd0e2f529 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_002b7b4655115b2e8f09b089b6f6405db28ff15841633ccd3f9dce1dd0e2f529
theorem q_de7ea87e45f5cb05c71a01818348bd009b9df9882f55cfa687ec844d8fd3fca0 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_de7ea87e45f5cb05c71a01818348bd009b9df9882f55cfa687ec844d8fd3fca0
theorem q_14579a6a1cc022709012c70df19c3c0bfaf034d495849337de8f78243f4ab643 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_14579a6a1cc022709012c70df19c3c0bfaf034d495849337de8f78243f4ab643
theorem q_71014260e919455352ff66b5712dd7c880478d6a6ad04e9e314b99369532be36 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_71014260e919455352ff66b5712dd7c880478d6a6ad04e9e314b99369532be36
theorem q_0dbc417b18531349c2cf58ae6ba89c526d2d34a57270dd223159e10b2cfa019a : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_0dbc417b18531349c2cf58ae6ba89c526d2d34a57270dd223159e10b2cfa019a
theorem q_7325a338fc5fd91e57027fc531dacc767167364caed0e3f0e9bc9dc3dbd1c873 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_7325a338fc5fd91e57027fc531dacc767167364caed0e3f0e9bc9dc3dbd1c873
theorem q_29b488db66785e0611c4a6f076bb7631b72ac1f2d604bb8e76e049b848c04fe9 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_29b488db66785e0611c4a6f076bb7631b72ac1f2d604bb8e76e049b848c04fe9
theorem q_187d892643d8d9a44d5a29ec3ba6e12898d317198386c4c02956e9d16cfd50e9 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_187d892643d8d9a44d5a29ec3ba6e12898d317198386c4c02956e9d16cfd50e9
theorem q_75756c802f1de674e940fd33cd7c3a7a182ab7a8f383666ca677f9186180f2d7 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_75756c802f1de674e940fd33cd7c3a7a182ab7a8f383666ca677f9186180f2d7
theorem q_aa8d5347704f43a1898681657f8922113bf0cf57ff95d6e811c3f291351def7c : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_aa8d5347704f43a1898681657f8922113bf0cf57ff95d6e811c3f291351def7c
theorem q_aea5af093ccb036e8a45d6bbf02feab5fd857bb228a18c37984410e20bac276d : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_aea5af093ccb036e8a45d6bbf02feab5fd857bb228a18c37984410e20bac276d
theorem q_9e68442e917d1ecfb1060dbbcd50c157971bb1d68edf4f3aea88b8ca8224939b : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_9e68442e917d1ecfb1060dbbcd50c157971bb1d68edf4f3aea88b8ca8224939b
theorem q_f6e5b9440a75ac8758d0a505e88628a539f1eac91908e7f95ac5ad5f1ce6dff4 : (∃ xs, Agrees [false] false (false::xs)) ∧ (∃ xs, Agrees [false] true (true::xs)) := by
  exact ⟨(closed _ _).mpr rfl,(closed _ _).mpr rfl⟩
#print axioms q_f6e5b9440a75ac8758d0a505e88628a539f1eac91908e7f95ac5ad5f1ce6dff4
theorem q_03aa62c059fecd2b0ff61a35344930739a0bc5b4af816a97af8c4d5d6e6c2720 : (∃ t, Agrees [false] true (follow [false] true :: t)) ∧ (∀ xs, Agrees [false] true xs → xs = chain [false] true) := by
  obtain ⟨t,_,p⟩ := line [false] true; exact ⟨⟨t,p⟩,fun _ h => only h⟩
#print axioms q_03aa62c059fecd2b0ff61a35344930739a0bc5b4af816a97af8c4d5d6e6c2720
