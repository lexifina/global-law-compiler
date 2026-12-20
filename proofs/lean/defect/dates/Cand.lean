-- proof-id: pf-be85d444f04a
import Week
-- formal-yield 17 Dec 2026: DEFECT THEOREMS for staged formal candidates (found_by = the formal method).
namespace FY.Cand
-- fy-wd-fb44df776063 cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="Mardi 23 mai 1971"
theorem wd_fb44df776063 : ¬ ((0 < 1971 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1971 5) ∧ (byYears (1971-1) + start 1971 5 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1971 5 23 1).mpr h) (by decide)
-- fy-wd-8a68d0d48c76 cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="samedi 29 septembre 1971"
theorem wd_8a68d0d48c76 : ¬ ((0 < 1971 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1971 9) ∧ (byYears (1971-1) + start 1971 9 + 29 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1971 9 29 5).mpr h) (by decide)
-- fy-wd-819d485898ed cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="samedi 18 juin 1971"
theorem wd_819d485898ed : ¬ ((0 < 1971 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1971 6) ∧ (byYears (1971-1) + start 1971 6 + 18 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1971 6 18 5).mpr h) (by decide)
-- fy-wd-cd204b6e1e51 cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="mardi 21 juin 1971"
theorem wd_cd204b6e1e51 : ¬ ((0 < 1971 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1971 6) ∧ (byYears (1971-1) + start 1971 6 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1971 6 21 1).mpr h) (by decide)
-- fy-wd-a83d6ccbb774 cc=ga prov=autres/1973/decision-153-menrs-sg-de1-ex-e-du-25-10-1973-portant-organisation-de#art:5 words="mercredi 12 décembre 1971"
theorem wd_a83d6ccbb774 : ¬ ((0 < 1971 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1971 12) ∧ (byYears (1971-1) + start 1971 12 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1971 12 12 2).mpr h) (by decide)
-- fy-wd-edebaf08bbba cc=ga prov=autres/1975/decision-41-menrs-sg-de2d-ex-portant-modification-du-calendrier-des-examens-et#art:2 words="vendredi 4 juin 1975"
theorem wd_edebaf08bbba : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1975 6 4 4).mpr h) (by decide)
-- fy-wd-4c8f01ea4881 cc=ga prov=autres/1975/decision-48-menrs-sg-de1d-ex-portant-organisation-de-l-examen-du-c-e-p-e#art:1 words="lundi 19 juin 1975"
theorem wd_4c8f01ea4881 : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 19 0).mpr h) (by decide)
-- fy-wd-373a96794a28 cc=ga prov=autres/1975/decision-67-men-sg-de1-ex-portant-modification-de-la-decision-n-48-menrs-sg#art:1 words="lundi 19 juin 1975"
theorem wd_373a96794a28 : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 19 0).mpr h) (by decide)
-- fy-wd-42c95704cd25 cc=ga prov=autres/1977/decision-2389-men-dgaesup-dei-ex-portant-organisation-de-l-examen-de-sortie-du#art:1 words="lundi 21 juin 1977"
theorem wd_42c95704cd25 : ¬ ((0 < 1977 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1977 6) ∧ (byYears (1977-1) + start 1977 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1977 6 21 0).mpr h) (by decide)
-- fy-wd-8942a4d18822 cc=ga prov=autres/1980/decision-38-menjsl-dg-dgaesp-portant-organisation-de-l-examen-de-fin-d-etudes#art:1 words="mardi 31 juillet 1980"
theorem wd_8942a4d18822 : ¬ ((0 < 1980 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1980 7) ∧ (byYears (1980-1) + start 1980 7 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1980 7 31 1).mpr h) (by decide)
-- fy-wd-57195268b58a cc=ga prov=autres/1980/decision-39-menjsl-dg-sdgesp-dei-ex-du-28-01-1980-portant-organisation-du-brevet-d#art:1 words="mardi 31 juillet 1980"
theorem wd_57195268b58a : ¬ ((0 < 1980 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1980 7) ∧ (byYears (1980-1) + start 1980 7 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1980 7 31 1).mpr h) (by decide)
-- fy-wd-5ff880c3a5bd cc=ga prov=autres/2007/decision-00019-cnc-declarant-l-incompetence-du-conseil-national-de#art:2 words="jeudi 18 septembre 2007"
theorem wd_5ff880c3a5bd : ¬ ((0 < 2007 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2007 9) ∧ (byYears (2007-1) + start 2007 9 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2007 9 18 3).mpr h) (by decide)
-- fy-wd-87835fdb72e9 cc=ga prov=autres/2008/decision-0004-cnc-2008-portant-suspension-du-journal-croissance-saine#art:2 words="mardi 21 décembre 2007"
theorem wd_87835fdb72e9 : ¬ ((0 < 2007 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2007 12) ∧ (byYears (2007-1) + start 2007 12 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2007 12 21 1).mpr h) (by decide)
-- fy-wd-93f9ff0cf7d4 cc=lu prov=avis/conseil-etat/2013/06/50-149-avis-du-18-06-2013#art:2 words="jeudi 15\nseptembre 2014"
theorem wd_93f9ff0cf7d4 : ¬ ((0 < 2014 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2014 9) ∧ (byYears (2014-1) + start 2014 9 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 9 15 3).mpr h) (by decide)
end FY.Cand

-- Senegal, Code de la famille (held text senegal-law/codes/code-de-la-famille/art-276.md and art-335.md):
-- art. 276: "Est mineure la personne de l'un ou de l'autre sexe qui n'a pas encore l'âge de 18 ans accomplis."
-- art. 335: "Le mineur est émancipé de plein droit par le mariage. Il peut être émancipé volontairement par le père, la mère ou le conseil de famille s'il a atteint l'âge de 18 ans."
namespace FY.SN
/-- art. 276: a person aged `age` completed years is a minor exactly when age < 18. -/
def minor (age : Nat) : Prop := age < 18
/-- art. 335 al. 2: the subject is "le mineur" (al. 1) and the condition is having reached 18. -/
def voluntaryEmancipationOpen (age : Nat) : Prop := minor age ∧ 18 ≤ age
/-- The defect: no age satisfies art. 335 al. 2 together with art. 276, so the route can never apply. -/
theorem art335_al2_never_applies : ∀ age : Nat, ¬ voluntaryEmancipationOpen age := by
  intro age h; unfold voluntaryEmancipationOpen minor at h; omega
-- Not vacuous: minors exist and people who reached 18 exist.
theorem background_nonempty : minor 17 ∧ 18 ≤ 18 := by unfold minor; omega
-- Planted twin: had al. 2 said 16, the route would apply at 16.
theorem twin_16_applies : minor 16 ∧ 16 ≤ 16 := by unfold minor; omega
end FY.SN
