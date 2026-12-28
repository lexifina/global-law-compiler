-- proof-id: pf-0cea4df4bb97
import Nationality.ExactGap
/-!
# Births that leave a child without a nationality

Each theorem names one birth (the last argument: parents, countries, marriage, paternity, descent, residence and
registration, in the order of `Case`) that no country of the set covers, once for each of two independent readings of
the nationality laws (`worldR1`, `worldR2`; codes are places in those lists). `Uncovered` and its sound and complete check
are in lib/Nationality/Uncovered.lean; `.gap` gives the plain statement that such a birth exists.
Each is a corollary of the theorem `_exact` above it, which gives all births in that country to those parents that no
country covers: a list of alternatives, each a list of facts `(country, fact, yes or no)`; an empty alternative means
every such birth. `paternity` is fatherhood by marriage or otherwise; `mBornX` and `fBornX` are false for a parent who
holds that nationality by descent from birth abroad. The check of an exact set is in lib/Nationality/ExactGap.lean.
Encoded: the at-birth rules of the countries in lib/Nationality/Countries.lean, with safeguards and the options or
registrations parents can make. Assumed: those readings; the parents' countries are countries of the set, and a
country outside it to which the child has no other link does not grant. The counts of parent pairs in the comments come
from the search that found the cases and are not proved here.
-/
namespace Natl

/-- Born in bh, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bh_mfore_ffore_exact :
    ExactGap worldR1 oOpt 2 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_bh_mfore_ffore : Uncovered worldR1 oOpt 2 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 2, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 2, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bh_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_bh_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bs_mfore_ffore_exact :
    ExactGap worldR1 oOpt 4 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (209 such parent pairs in both readings). -/
theorem defect_bs_mfore_ffore : Uncovered worldR1 oOpt 4 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 4, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 4, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bs_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_bs_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar and the mother does not live in de as its law asks and the father does not live in de as its law asks; or the mother was not born in ar and the mother does not live in de as its law asks and the father does not live in de as its law asks and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_de_mfore_ffore_exact :
    ExactGap worldR1 oOpt 7 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false), (7, .mRes, false), (7, .fRes, false)], [(0, .mBornX, false), (7, .mRes, false), (7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false), (6, .mRes, false), (6, .fRes, false)], [(0, .mBornX, false), (6, .mRes, false), (6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (242 such parent pairs in both readings). -/
theorem defect_de_mfore_ffore : Uncovered worldR1 oOpt 7 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 7, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 6, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_de_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_de_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother ar, father ar: exactly when a child is left without a nationality. First reading: the mother was not born in ar and the father was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks; or the mother was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. Second reading: the mother was not born in ar and the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established; or the mother was not born in ar and the father was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks. -/
theorem defect_gb_mfore_ffore_exact :
    ExactGap worldR1 oOpt 11 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false), (11, .mRes, false), (11, .fRes, false)], [(0, .mBornX, false), (11, .mRes, false), (11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 (.nat 0) (.nat 0) [[(0, .mBornX, false), (9, .mRes, false), (0, .paternity, false)], [(0, .mBornX, false), (0, .fBornX, false), (9, .mRes, false), (9, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (209 such parent pairs in both readings). -/
theorem defect_gb_mfore_ffore : Uncovered worldR1 oOpt 11 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 11, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 9, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_gb_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_gb_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_jp_mfore_ffore_exact :
    ExactGap worldR1 oOpt 16 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (242 such parent pairs in both readings). -/
theorem defect_jp_mfore_ffore : Uncovered worldR1 oOpt 16 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 16, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 13, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_jp_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_jp_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mfore_ffore_exact :
    ExactGap worldR1 oOpt 18 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (216 such parent pairs in both readings). -/
theorem defect_kw_mfore_ffore : Uncovered worldR1 oOpt 18 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 18, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 15, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_kw_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_kw_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_np_mfore_ffore_exact :
    ExactGap worldR1 oOpt 24 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (238 such parent pairs in both readings). -/
theorem defect_np_mfore_ffore : Uncovered worldR1 oOpt 24 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 24, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 20, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_np_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_np_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_om_mfore_ffore_exact :
    ExactGap worldR1 oOpt 25 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_om_mfore_ffore : Uncovered worldR1 oOpt 25 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 25, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 21, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_om_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_om_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mfore_ffore_exact :
    ExactGap worldR1 oOpt 27 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (216 such parent pairs in both readings). -/
theorem defect_qa_mfore_ffore : Uncovered worldR1 oOpt 27 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 27, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 23, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_qa_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_qa_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother ar, father ar: exactly when a child is left without a nationality. The mother was not born in ar and the father was not born in ar; or the mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_sz_mfore_ffore_exact :
    ExactGap worldR1 oOpt 29 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)], [(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother foreign, father foreign (e.g. mother ar, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (236 such parent pairs in both readings). -/
theorem defect_sz_mfore_ffore : Uncovered worldR1 oOpt 29 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 29, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 0) (.nat 0)
      ⟨(.nat 0), (.nat 0), 25, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_sz_mfore_ffore_exact.1.uncovered (by decide +kernel), defect_sz_mfore_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother ar, father bh: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bh_mfore_fnati_exact :
    ExactGap worldR1 oOpt 2 (.nat 0) (.nat 2) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 0) (.nat 2) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother foreign, father national (e.g. mother ar, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_bh_mfore_fnati : Uncovered worldR1 oOpt 2 (.nat 0) (.nat 2)
      ⟨(.nat 0), (.nat 2), 2, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 0) (.nat 2)
      ⟨(.nat 0), (.nat 2), 2, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bh_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_bh_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother ar, father bs: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bs_mfore_fnati_exact :
    ExactGap worldR1 oOpt 4 (.nat 0) (.nat 4) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 (.nat 0) (.nat 4) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother foreign, father national (e.g. mother ar, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_bs_mfore_fnati : Uncovered worldR1 oOpt 4 (.nat 0) (.nat 4)
      ⟨(.nat 0), (.nat 4), 4, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 (.nat 0) (.nat 4)
      ⟨(.nat 0), (.nat 4), 4, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bs_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_bs_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother ar, father de: exactly when a child is left without a nationality. The mother was not born in ar and the mother does not live in de as its law asks and the father does not live in de as its law asks and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_de_mfore_fnati_exact :
    ExactGap worldR1 oOpt 7 (.nat 0) (.nat 7) [[(0, .mBornX, false), (7, .mRes, false), (7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 (.nat 0) (.nat 6) [[(0, .mBornX, false), (6, .mRes, false), (6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother foreign, father national (e.g. mother ar, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_de_mfore_fnati : Uncovered worldR1 oOpt 7 (.nat 0) (.nat 7)
      ⟨(.nat 0), (.nat 7), 7, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 (.nat 0) (.nat 6)
      ⟨(.nat 0), (.nat 6), 6, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_de_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_de_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother ar, father gb: exactly when a child is left without a nationality. First reading: the mother was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. Second reading: the mother was not born in ar and the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. -/
theorem defect_gb_mfore_fnati_exact :
    ExactGap worldR1 oOpt 11 (.nat 0) (.nat 11) [[(0, .mBornX, false), (11, .mRes, false), (11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 (.nat 0) (.nat 9) [[(0, .mBornX, false), (9, .mRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother foreign, father national (e.g. mother ar, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_gb_mfore_fnati : Uncovered worldR1 oOpt 11 (.nat 0) (.nat 11)
      ⟨(.nat 0), (.nat 11), 11, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 (.nat 0) (.nat 9)
      ⟨(.nat 0), (.nat 9), 9, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_gb_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_gb_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother ar, father jp: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_jp_mfore_fnati_exact :
    ExactGap worldR1 oOpt 16 (.nat 0) (.nat 16) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 (.nat 0) (.nat 13) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother foreign, father national (e.g. mother ar, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_jp_mfore_fnati : Uncovered worldR1 oOpt 16 (.nat 0) (.nat 16)
      ⟨(.nat 0), (.nat 16), 16, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 (.nat 0) (.nat 13)
      ⟨(.nat 0), (.nat 13), 13, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_jp_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_jp_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother ar, father kw: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mfore_fnati_exact :
    ExactGap worldR1 oOpt 18 (.nat 0) (.nat 18) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 0) (.nat 15) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother foreign, father national (e.g. mother ar, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_kw_mfore_fnati : Uncovered worldR1 oOpt 18 (.nat 0) (.nat 18)
      ⟨(.nat 0), (.nat 18), 18, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 0) (.nat 15)
      ⟨(.nat 0), (.nat 15), 15, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_kw_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_kw_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother ar, father np: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_np_mfore_fnati_exact :
    ExactGap worldR1 oOpt 24 (.nat 0) (.nat 24) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 (.nat 0) (.nat 20) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother foreign, father national (e.g. mother ar, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_np_mfore_fnati : Uncovered worldR1 oOpt 24 (.nat 0) (.nat 24)
      ⟨(.nat 0), (.nat 24), 24, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 (.nat 0) (.nat 20)
      ⟨(.nat 0), (.nat 20), 20, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_np_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_np_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother ar, father om: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_om_mfore_fnati_exact :
    ExactGap worldR1 oOpt 25 (.nat 0) (.nat 25) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 0) (.nat 21) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother foreign, father national (e.g. mother ar, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_om_mfore_fnati : Uncovered worldR1 oOpt 25 (.nat 0) (.nat 25)
      ⟨(.nat 0), (.nat 25), 25, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 0) (.nat 21)
      ⟨(.nat 0), (.nat 21), 21, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_om_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_om_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother ar, father qa: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mfore_fnati_exact :
    ExactGap worldR1 oOpt 27 (.nat 0) (.nat 27) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 0) (.nat 23) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother foreign, father national (e.g. mother ar, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_qa_mfore_fnati : Uncovered worldR1 oOpt 27 (.nat 0) (.nat 27)
      ⟨(.nat 0), (.nat 27), 27, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 0) (.nat 23)
      ⟨(.nat 0), (.nat 23), 23, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_qa_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_qa_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_bh_mfore_fstat_exact :
    ExactGap worldR1 oOpt 2 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_bh_mfore_fstat : Uncovered worldR1 oOpt 2 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 2, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 2, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bh_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_bh_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_bs_mfore_fstat_exact :
    ExactGap worldR1 oOpt 4 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 4 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_bs_mfore_fstat : Uncovered worldR1 oOpt 4 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 4, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 4, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bs_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_bs_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar and the mother does not live in de as its law asks and the father does not live in de as its law asks (both readings). -/
theorem defect_de_mfore_fstat_exact :
    ExactGap worldR1 oOpt 7 (.nat 0) .stateless [[(0, .mBornX, false), (7, .mRes, false), (7, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 6 (.nat 0) .stateless [[(0, .mBornX, false), (6, .mRes, false), (6, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_de_mfore_fstat : Uncovered worldR1 oOpt 7 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 7, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 6, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_de_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_de_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother ar, father s: exactly when a child is left without a nationality. First reading: the mother was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks. Second reading: the mother was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks; or the mother was not born in ar and the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. -/
theorem defect_gb_mfore_fstat_exact :
    ExactGap worldR1 oOpt 11 (.nat 0) .stateless [[(0, .mBornX, false), (11, .mRes, false), (11, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 9 (.nat 0) .stateless [[(0, .mBornX, false), (9, .mRes, false), (9, .fRes, false)], [(0, .mBornX, false), (9, .mRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_gb_mfore_fstat : Uncovered worldR1 oOpt 11 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 11, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 9, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_gb_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_gb_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_jp_mfore_fstat_exact :
    ExactGap worldR1 oOpt 16 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 13 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_jp_mfore_fstat : Uncovered worldR1 oOpt 16 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 16, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 13, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_jp_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_jp_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_kw_mfore_fstat_exact :
    ExactGap worldR1 oOpt 18 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_kw_mfore_fstat : Uncovered worldR1 oOpt 18 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 18, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 15, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_kw_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_kw_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_np_mfore_fstat_exact :
    ExactGap worldR1 oOpt 24 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 20 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (14 such parent pairs in both readings). -/
theorem defect_np_mfore_fstat : Uncovered worldR1 oOpt 24 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 24, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 20, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_np_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_np_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_om_mfore_fstat_exact :
    ExactGap worldR1 oOpt 25 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_om_mfore_fstat : Uncovered worldR1 oOpt 25 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 25, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 21, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_om_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_om_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_qa_mfore_fstat_exact :
    ExactGap worldR1 oOpt 27 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_qa_mfore_fstat : Uncovered worldR1 oOpt 27 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 27, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 23, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_qa_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_qa_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother ar, father s: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_sz_mfore_fstat_exact :
    ExactGap worldR1 oOpt 29 (.nat 0) .stateless [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 0) .stateless [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother foreign, father stateless (e.g. mother ar, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (13 such parent pairs in both readings). -/
theorem defect_sz_mfore_fstat : Uncovered worldR1 oOpt 29 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 29, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 0) .stateless
      ⟨(.nat 0), .stateless, 25, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_sz_mfore_fstat_exact.1.uncovered (by decide +kernel), defect_sz_mfore_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother ar, father sz: exactly when a child is left without a nationality. The mother was not born in ar and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_sz_mfore_fnati_exact :
    ExactGap worldR1 oOpt 29 (.nat 0) (.nat 29) [[(0, .mBornX, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 0) (.nat 25) [[(0, .mBornX, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother foreign, father national (e.g. mother ar, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_sz_mfore_fnati : Uncovered worldR1 oOpt 29 (.nat 0) (.nat 29)
      ⟨(.nat 0), (.nat 29), 29, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 0) (.nat 25)
      ⟨(.nat 0), (.nat 25), 25, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_sz_mfore_fnati_exact.1.uncovered (by decide +kernel), defect_sz_mfore_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_bh_mfore_funkn_exact :
    ExactGap worldR1 oOpt 2 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_bh_mfore_funkn : Uncovered worldR1 oOpt 2 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 2, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 2, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bh_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_bh_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_bs_mfore_funkn_exact :
    ExactGap worldR1 oOpt 4 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 4 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_bs_mfore_funkn : Uncovered worldR1 oOpt 4 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 4, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 4, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_bs_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_bs_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar and the mother does not live in de as its law asks (both readings). -/
theorem defect_de_mfore_funkn_exact :
    ExactGap worldR1 oOpt 7 (.nat 0) .unknown [[(0, .mBornX, false), (7, .mRes, false)]] ∧
    ExactGap worldR2 oOpt 6 (.nat 0) .unknown [[(0, .mBornX, false), (6, .mRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_de_mfore_funkn : Uncovered worldR1 oOpt 7 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 7, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 6, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_de_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_de_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar and the mother does not live in gb as its law asks (both readings). -/
theorem defect_gb_mfore_funkn_exact :
    ExactGap worldR1 oOpt 11 (.nat 0) .unknown [[(0, .mBornX, false), (11, .mRes, false)]] ∧
    ExactGap worldR2 oOpt 9 (.nat 0) .unknown [[(0, .mBornX, false), (9, .mRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_gb_mfore_funkn : Uncovered worldR1 oOpt 11 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 11, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 9, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_gb_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_gb_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_jp_mfore_funkn_exact :
    ExactGap worldR1 oOpt 16 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 13 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_jp_mfore_funkn : Uncovered worldR1 oOpt 16 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 16, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 13, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_jp_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_jp_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_kw_mfore_funkn_exact :
    ExactGap worldR1 oOpt 18 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_kw_mfore_funkn : Uncovered worldR1 oOpt 18 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 18, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 15, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_kw_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_kw_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_np_mfore_funkn_exact :
    ExactGap worldR1 oOpt 24 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 20 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_np_mfore_funkn : Uncovered worldR1 oOpt 24 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 24, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 20, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_np_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_np_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_om_mfore_funkn_exact :
    ExactGap worldR1 oOpt 25 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_om_mfore_funkn : Uncovered worldR1 oOpt 25 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 25, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 21, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_om_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_om_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_qa_mfore_funkn_exact :
    ExactGap worldR1 oOpt 27 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (7 such parent pairs in both readings). -/
theorem defect_qa_mfore_funkn : Uncovered worldR1 oOpt 27 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 27, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 23, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_qa_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_qa_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother ar, father u: exactly when a child is left without a nationality. The mother was not born in ar (both readings). -/
theorem defect_sz_mfore_funkn_exact :
    ExactGap worldR1 oOpt 29 (.nat 0) .unknown [[(0, .mBornX, false)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 0) .unknown [[(0, .mBornX, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother foreign, father unknown (e.g. mother ar, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (8 such parent pairs in both readings). -/
theorem defect_sz_mfore_funkn : Uncovered worldR1 oOpt 29 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 29, 0, 0, false, false, true, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 0) .unknown
      ⟨(.nat 0), .unknown, 25, 0, 0, false, false, true, false, false, false, true⟩ :=
  ⟨defect_sz_mfore_funkn_exact.1.uncovered (by decide +kernel), defect_sz_mfore_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother bh, father ar: exactly when a child is left without a nationality. The father was not born in ar and the parents are married or fatherhood is established (both readings). -/
theorem defect_bh_mnati_ffore_exact :
    ExactGap worldR1 oOpt 2 (.nat 2) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 2) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother national, father foreign (e.g. mother bh, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_bh_mnati_ffore : Uncovered worldR1 oOpt 2 (.nat 2) (.nat 0)
      ⟨(.nat 2), (.nat 0), 2, 0, 0, false, true, false, true, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 2) (.nat 0)
      ⟨(.nat 2), (.nat 0), 2, 0, 0, false, true, false, true, false, false, true⟩ :=
  ⟨defect_bh_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_bh_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother bh, father s: exactly when a child is left without a nationality. The parents are married or fatherhood is established (both readings). -/
theorem defect_bh_mnati_fstat_exact :
    ExactGap worldR1 oOpt 2 (.nat 2) .stateless [[(0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 2 (.nat 2) .stateless [[(0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother national, father stateless (e.g. mother bh, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mnati_fstat : Uncovered worldR1 oOpt 2 (.nat 2) .stateless
      ⟨(.nat 2), .stateless, 2, 0, 0, false, true, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 (.nat 2) .stateless
      ⟨(.nat 2), .stateless, 2, 0, 0, false, true, false, false, false, false, true⟩ :=
  ⟨defect_bh_mnati_fstat_exact.1.uncovered (by decide +kernel), defect_bh_mnati_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother kw, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mnati_ffore_exact :
    ExactGap worldR1 oOpt 18 (.nat 18) (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 15) (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother national, father foreign (e.g. mother kw, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_mnati_ffore : Uncovered worldR1 oOpt 18 (.nat 18) (.nat 0)
      ⟨(.nat 18), (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 15) (.nat 0)
      ⟨(.nat 15), (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_kw_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother kw, father kw: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mnati_fnati_exact :
    ExactGap worldR1 oOpt 18 (.nat 18) (.nat 18) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 (.nat 15) (.nat 15) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother national, father national (e.g. mother kw, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_fnati : Uncovered worldR1 oOpt 18 (.nat 18) (.nat 18)
      ⟨(.nat 18), (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 15) (.nat 15)
      ⟨(.nat 15), (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mnati_fnati_exact.1.uncovered (by decide +kernel), defect_kw_mnati_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother kw, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_kw_mnati_fstat_exact :
    ExactGap worldR1 oOpt 18 (.nat 18) .stateless [[]] ∧
    ExactGap worldR2 oOpt 15 (.nat 15) .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother national, father stateless (e.g. mother kw, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_fstat : Uncovered worldR1 oOpt 18 (.nat 18) .stateless
      ⟨(.nat 18), .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 15) .stateless
      ⟨(.nat 15), .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mnati_fstat_exact.1.uncovered (by decide +kernel), defect_kw_mnati_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother kw, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_kw_mnati_funkn_exact :
    ExactGap worldR1 oOpt 18 (.nat 18) .unknown [[]] ∧
    ExactGap worldR2 oOpt 15 (.nat 15) .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother national, father unknown (e.g. mother kw, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mnati_funkn : Uncovered worldR1 oOpt 18 (.nat 18) .unknown
      ⟨(.nat 18), .unknown, 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 (.nat 15) .unknown
      ⟨(.nat 15), .unknown, 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mnati_funkn_exact.1.uncovered (by decide +kernel), defect_kw_mnati_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother np, father ar: exactly when a child is left without a nationality. The father was not born in ar and the parents are married (both readings). -/
theorem defect_np_mnati_ffore_exact :
    ExactGap worldR1 oOpt 24 (.nat 24) (.nat 0) [[(0, .fBornX, false), (0, .married, true)]] ∧
    ExactGap worldR2 oOpt 20 (.nat 20) (.nat 0) [[(0, .fBornX, false), (0, .married, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother national, father foreign (e.g. mother np, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (4 such parent pairs in both readings). -/
theorem defect_np_mnati_ffore : Uncovered worldR1 oOpt 24 (.nat 24) (.nat 0)
      ⟨(.nat 24), (.nat 0), 24, 0, 0, true, false, false, true, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 (.nat 20) (.nat 0)
      ⟨(.nat 20), (.nat 0), 20, 0, 0, true, false, false, true, false, false, true⟩ :=
  ⟨defect_np_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_np_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother om, father ar: exactly when a child is left without a nationality. The father was not born in ar and the parents are married or fatherhood is established (both readings). -/
theorem defect_om_mnati_ffore_exact :
    ExactGap worldR1 oOpt 25 (.nat 25) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 21) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother national, father foreign (e.g. mother om, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_om_mnati_ffore : Uncovered worldR1 oOpt 25 (.nat 25) (.nat 0)
      ⟨(.nat 25), (.nat 0), 25, 0, 0, false, true, false, true, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 21) (.nat 0)
      ⟨(.nat 21), (.nat 0), 21, 0, 0, false, true, false, true, false, false, true⟩ :=
  ⟨defect_om_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_om_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother om, father s: exactly when a child is left without a nationality. The parents are married or fatherhood is established (both readings). -/
theorem defect_om_mnati_fstat_exact :
    ExactGap worldR1 oOpt 25 (.nat 25) .stateless [[(0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 21 (.nat 21) .stateless [[(0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother national, father stateless (e.g. mother om, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mnati_fstat : Uncovered worldR1 oOpt 25 (.nat 25) .stateless
      ⟨(.nat 25), .stateless, 25, 0, 0, false, true, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 (.nat 21) .stateless
      ⟨(.nat 21), .stateless, 21, 0, 0, false, true, false, false, false, false, true⟩ :=
  ⟨defect_om_mnati_fstat_exact.1.uncovered (by decide +kernel), defect_om_mnati_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother qa, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mnati_ffore_exact :
    ExactGap worldR1 oOpt 27 (.nat 27) (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 23) (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother national, father foreign (e.g. mother qa, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_mnati_ffore : Uncovered worldR1 oOpt 27 (.nat 27) (.nat 0)
      ⟨(.nat 27), (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 23) (.nat 0)
      ⟨(.nat 23), (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_qa_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother qa, father qa: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mnati_fnati_exact :
    ExactGap worldR1 oOpt 27 (.nat 27) (.nat 27) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 (.nat 23) (.nat 23) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother national, father national (e.g. mother qa, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_fnati : Uncovered worldR1 oOpt 27 (.nat 27) (.nat 27)
      ⟨(.nat 27), (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 23) (.nat 23)
      ⟨(.nat 23), (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mnati_fnati_exact.1.uncovered (by decide +kernel), defect_qa_mnati_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother qa, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_qa_mnati_fstat_exact :
    ExactGap worldR1 oOpt 27 (.nat 27) .stateless [[]] ∧
    ExactGap worldR2 oOpt 23 (.nat 23) .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother national, father stateless (e.g. mother qa, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_fstat : Uncovered worldR1 oOpt 27 (.nat 27) .stateless
      ⟨(.nat 27), .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 23) .stateless
      ⟨(.nat 23), .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mnati_fstat_exact.1.uncovered (by decide +kernel), defect_qa_mnati_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother qa, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_qa_mnati_funkn_exact :
    ExactGap worldR1 oOpt 27 (.nat 27) .unknown [[]] ∧
    ExactGap worldR2 oOpt 23 (.nat 23) .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother national, father unknown (e.g. mother qa, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mnati_funkn : Uncovered worldR1 oOpt 27 (.nat 27) .unknown
      ⟨(.nat 27), .unknown, 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 (.nat 23) .unknown
      ⟨(.nat 23), .unknown, 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mnati_funkn_exact.1.uncovered (by decide +kernel), defect_qa_mnati_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bh_mstat_ffore_exact :
    ExactGap worldR1 oOpt 2 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bh_mstat_ffore : Uncovered worldR1 oOpt 2 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_bh_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bs_mstat_ffore_exact :
    ExactGap worldR1 oOpt 4 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bs_mstat_ffore : Uncovered worldR1 oOpt 4 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_bs_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar and the mother does not live in de as its law asks and the father does not live in de as its law asks; or the mother does not live in de as its law asks and the father does not live in de as its law asks and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_de_mstat_ffore_exact :
    ExactGap worldR1 oOpt 7 .stateless (.nat 0) [[(0, .fBornX, false), (7, .mRes, false), (7, .fRes, false)], [(7, .mRes, false), (7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 .stateless (.nat 0) [[(0, .fBornX, false), (6, .mRes, false), (6, .fRes, false)], [(6, .mRes, false), (6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_de_mstat_ffore : Uncovered worldR1 oOpt 7 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_de_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother s, father ar: exactly when a child is left without a nationality. First reading: the father was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks; or the mother does not live in gb as its law asks and the father does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. Second reading: the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established; or the father was not born in ar and the mother does not live in gb as its law asks and the father does not live in gb as its law asks. -/
theorem defect_gb_mstat_ffore_exact :
    ExactGap worldR1 oOpt 11 .stateless (.nat 0) [[(0, .fBornX, false), (11, .mRes, false), (11, .fRes, false)], [(11, .mRes, false), (11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 .stateless (.nat 0) [[(9, .mRes, false), (0, .paternity, false)], [(0, .fBornX, false), (9, .mRes, false), (9, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_gb_mstat_ffore : Uncovered worldR1 oOpt 11 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_gb_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_jp_mstat_ffore_exact :
    ExactGap worldR1 oOpt 16 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_jp_mstat_ffore : Uncovered worldR1 oOpt 16 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_jp_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mstat_ffore_exact :
    ExactGap worldR1 oOpt 18 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_mstat_ffore : Uncovered worldR1 oOpt 18 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_kw_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_np_mstat_ffore_exact :
    ExactGap worldR1 oOpt 24 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_np_mstat_ffore : Uncovered worldR1 oOpt 24 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_np_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_om_mstat_ffore_exact :
    ExactGap worldR1 oOpt 25 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_om_mstat_ffore : Uncovered worldR1 oOpt 25 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_om_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mstat_ffore_exact :
    ExactGap worldR1 oOpt 27 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_mstat_ffore : Uncovered worldR1 oOpt 27 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_qa_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother s, father ar: exactly when a child is left without a nationality. The father was not born in ar; or the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_sz_mstat_ffore_exact :
    ExactGap worldR1 oOpt 29 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 .stateless (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother stateless, father foreign (e.g. mother s, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_sz_mstat_ffore : Uncovered worldR1 oOpt 29 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .stateless (.nat 0)
      ⟨.stateless, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_mstat_ffore_exact.1.uncovered (by decide +kernel), defect_sz_mstat_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother s, father bh: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bh_mstat_fnati_exact :
    ExactGap worldR1 oOpt 2 .stateless (.nat 2) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 .stateless (.nat 2) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother stateless, father national (e.g. mother s, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_fnati : Uncovered worldR1 oOpt 2 .stateless (.nat 2)
      ⟨.stateless, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .stateless (.nat 2)
      ⟨.stateless, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_bh_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother s, father bs: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_bs_mstat_fnati_exact :
    ExactGap worldR1 oOpt 4 .stateless (.nat 4) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 .stateless (.nat 4) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother stateless, father national (e.g. mother s, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_fnati : Uncovered worldR1 oOpt 4 .stateless (.nat 4)
      ⟨.stateless, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .stateless (.nat 4)
      ⟨.stateless, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_bs_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother s, father de: exactly when a child is left without a nationality. The mother does not live in de as its law asks and the father does not live in de as its law asks and the parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_de_mstat_fnati_exact :
    ExactGap worldR1 oOpt 7 .stateless (.nat 7) [[(7, .mRes, false), (7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 .stateless (.nat 6) [[(6, .mRes, false), (6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother stateless, father national (e.g. mother s, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_fnati : Uncovered worldR1 oOpt 7 .stateless (.nat 7)
      ⟨.stateless, (.nat 7), 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .stateless (.nat 6)
      ⟨.stateless, (.nat 6), 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_de_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother s, father gb: exactly when a child is left without a nationality. First reading: the mother does not live in gb as its law asks and the father does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. Second reading: the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. -/
theorem defect_gb_mstat_fnati_exact :
    ExactGap worldR1 oOpt 11 .stateless (.nat 11) [[(11, .mRes, false), (11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 .stateless (.nat 9) [[(9, .mRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother stateless, father national (e.g. mother s, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_fnati : Uncovered worldR1 oOpt 11 .stateless (.nat 11)
      ⟨.stateless, (.nat 11), 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .stateless (.nat 9)
      ⟨.stateless, (.nat 9), 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_gb_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother s, father jp: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_jp_mstat_fnati_exact :
    ExactGap worldR1 oOpt 16 .stateless (.nat 16) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 .stateless (.nat 13) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother stateless, father national (e.g. mother s, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_mstat_fnati : Uncovered worldR1 oOpt 16 .stateless (.nat 16)
      ⟨.stateless, (.nat 16), 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .stateless (.nat 13)
      ⟨.stateless, (.nat 13), 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_jp_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother s, father kw: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_kw_mstat_fnati_exact :
    ExactGap worldR1 oOpt 18 .stateless (.nat 18) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 .stateless (.nat 15) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother stateless, father national (e.g. mother s, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_fnati : Uncovered worldR1 oOpt 18 .stateless (.nat 18)
      ⟨.stateless, (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .stateless (.nat 15)
      ⟨.stateless, (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_kw_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother s, father np: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_np_mstat_fnati_exact :
    ExactGap worldR1 oOpt 24 .stateless (.nat 24) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 .stateless (.nat 20) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother stateless, father national (e.g. mother s, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_fnati : Uncovered worldR1 oOpt 24 .stateless (.nat 24)
      ⟨.stateless, (.nat 24), 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .stateless (.nat 20)
      ⟨.stateless, (.nat 20), 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_np_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother s, father om: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_om_mstat_fnati_exact :
    ExactGap worldR1 oOpt 25 .stateless (.nat 25) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 .stateless (.nat 21) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother stateless, father national (e.g. mother s, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_fnati : Uncovered worldR1 oOpt 25 .stateless (.nat 25)
      ⟨.stateless, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .stateless (.nat 21)
      ⟨.stateless, (.nat 21), 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_om_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother s, father qa: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_qa_mstat_fnati_exact :
    ExactGap worldR1 oOpt 27 .stateless (.nat 27) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 .stateless (.nat 23) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother stateless, father national (e.g. mother s, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_fnati : Uncovered worldR1 oOpt 27 .stateless (.nat 27)
      ⟨.stateless, (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .stateless (.nat 23)
      ⟨.stateless, (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_qa_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bh_mstat_fstat_exact :
    ExactGap worldR1 oOpt 2 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 2 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_fstat : Uncovered worldR1 oOpt 2 .stateless .stateless
      ⟨.stateless, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .stateless .stateless
      ⟨.stateless, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_bh_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bs_mstat_fstat_exact :
    ExactGap worldR1 oOpt 4 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 4 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_fstat : Uncovered worldR1 oOpt 4 .stateless .stateless
      ⟨.stateless, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .stateless .stateless
      ⟨.stateless, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_bs_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother s, father s: exactly when a child is left without a nationality. The mother does not live in de as its law asks and the father does not live in de as its law asks (both readings). -/
theorem defect_de_mstat_fstat_exact :
    ExactGap worldR1 oOpt 7 .stateless .stateless [[(7, .mRes, false), (7, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 6 .stateless .stateless [[(6, .mRes, false), (6, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_fstat : Uncovered worldR1 oOpt 7 .stateless .stateless
      ⟨.stateless, .stateless, 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .stateless .stateless
      ⟨.stateless, .stateless, 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_de_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother s, father s: exactly when a child is left without a nationality. First reading: the mother does not live in gb as its law asks and the father does not live in gb as its law asks. Second reading: the mother does not live in gb as its law asks and the father does not live in gb as its law asks; or the mother does not live in gb as its law asks and the parents are unmarried and fatherhood is not established. -/
theorem defect_gb_mstat_fstat_exact :
    ExactGap worldR1 oOpt 11 .stateless .stateless [[(11, .mRes, false), (11, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 9 .stateless .stateless [[(9, .mRes, false), (9, .fRes, false)], [(9, .mRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_fstat : Uncovered worldR1 oOpt 11 .stateless .stateless
      ⟨.stateless, .stateless, 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .stateless .stateless
      ⟨.stateless, .stateless, 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_gb_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_kw_mstat_fstat_exact :
    ExactGap worldR1 oOpt 18 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 15 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_fstat : Uncovered worldR1 oOpt 18 .stateless .stateless
      ⟨.stateless, .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .stateless .stateless
      ⟨.stateless, .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_kw_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_np_mstat_fstat_exact :
    ExactGap worldR1 oOpt 24 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 20 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_fstat : Uncovered worldR1 oOpt 24 .stateless .stateless
      ⟨.stateless, .stateless, 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .stateless .stateless
      ⟨.stateless, .stateless, 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_np_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_om_mstat_fstat_exact :
    ExactGap worldR1 oOpt 25 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 21 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_fstat : Uncovered worldR1 oOpt 25 .stateless .stateless
      ⟨.stateless, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .stateless .stateless
      ⟨.stateless, .stateless, 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_om_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_qa_mstat_fstat_exact :
    ExactGap worldR1 oOpt 27 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 23 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_fstat : Uncovered worldR1 oOpt 27 .stateless .stateless
      ⟨.stateless, .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .stateless .stateless
      ⟨.stateless, .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_qa_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother s, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_sz_mstat_fstat_exact :
    ExactGap worldR1 oOpt 29 .stateless .stateless [[]] ∧
    ExactGap worldR2 oOpt 25 .stateless .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother stateless, father stateless (e.g. mother s, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_fstat : Uncovered worldR1 oOpt 29 .stateless .stateless
      ⟨.stateless, .stateless, 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .stateless .stateless
      ⟨.stateless, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_mstat_fstat_exact.1.uncovered (by decide +kernel), defect_sz_mstat_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother s, father sz: exactly when a child is left without a nationality. The parents are unmarried and fatherhood is not established (both readings). -/
theorem defect_sz_mstat_fnati_exact :
    ExactGap worldR1 oOpt 29 .stateless (.nat 29) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 .stateless (.nat 25) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother stateless, father national (e.g. mother s, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_fnati : Uncovered worldR1 oOpt 29 .stateless (.nat 29)
      ⟨.stateless, (.nat 29), 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .stateless (.nat 25)
      ⟨.stateless, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_mstat_fnati_exact.1.uncovered (by decide +kernel), defect_sz_mstat_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bh_mstat_funkn_exact :
    ExactGap worldR1 oOpt 2 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 2 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_mstat_funkn : Uncovered worldR1 oOpt 2 .stateless .unknown
      ⟨.stateless, .unknown, 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .stateless .unknown
      ⟨.stateless, .unknown, 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_bh_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bs_mstat_funkn_exact :
    ExactGap worldR1 oOpt 4 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 4 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_mstat_funkn : Uncovered worldR1 oOpt 4 .stateless .unknown
      ⟨.stateless, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .stateless .unknown
      ⟨.stateless, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_bs_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother s, father u: exactly when a child is left without a nationality. The mother does not live in de as its law asks (both readings). -/
theorem defect_de_mstat_funkn_exact :
    ExactGap worldR1 oOpt 7 .stateless .unknown [[(7, .mRes, false)]] ∧
    ExactGap worldR2 oOpt 6 .stateless .unknown [[(6, .mRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_mstat_funkn : Uncovered worldR1 oOpt 7 .stateless .unknown
      ⟨.stateless, .unknown, 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .stateless .unknown
      ⟨.stateless, .unknown, 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_de_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother s, father u: exactly when a child is left without a nationality. The mother does not live in gb as its law asks (both readings). -/
theorem defect_gb_mstat_funkn_exact :
    ExactGap worldR1 oOpt 11 .stateless .unknown [[(11, .mRes, false)]] ∧
    ExactGap worldR2 oOpt 9 .stateless .unknown [[(9, .mRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_mstat_funkn : Uncovered worldR1 oOpt 11 .stateless .unknown
      ⟨.stateless, .unknown, 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .stateless .unknown
      ⟨.stateless, .unknown, 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_gb_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_jp_mstat_funkn_exact :
    ExactGap worldR1 oOpt 16 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 13 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_mstat_funkn : Uncovered worldR1 oOpt 16 .stateless .unknown
      ⟨.stateless, .unknown, 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .stateless .unknown
      ⟨.stateless, .unknown, 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_jp_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_kw_mstat_funkn_exact :
    ExactGap worldR1 oOpt 18 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 15 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_mstat_funkn : Uncovered worldR1 oOpt 18 .stateless .unknown
      ⟨.stateless, .unknown, 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .stateless .unknown
      ⟨.stateless, .unknown, 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_kw_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_np_mstat_funkn_exact :
    ExactGap worldR1 oOpt 24 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 20 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_mstat_funkn : Uncovered worldR1 oOpt 24 .stateless .unknown
      ⟨.stateless, .unknown, 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .stateless .unknown
      ⟨.stateless, .unknown, 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_np_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_om_mstat_funkn_exact :
    ExactGap worldR1 oOpt 25 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 21 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_mstat_funkn : Uncovered worldR1 oOpt 25 .stateless .unknown
      ⟨.stateless, .unknown, 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .stateless .unknown
      ⟨.stateless, .unknown, 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_om_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_qa_mstat_funkn_exact :
    ExactGap worldR1 oOpt 27 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 23 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_mstat_funkn : Uncovered worldR1 oOpt 27 .stateless .unknown
      ⟨.stateless, .unknown, 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .stateless .unknown
      ⟨.stateless, .unknown, 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_qa_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother s, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_sz_mstat_funkn_exact :
    ExactGap worldR1 oOpt 29 .stateless .unknown [[]] ∧
    ExactGap worldR2 oOpt 25 .stateless .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother stateless, father unknown (e.g. mother s, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mstat_funkn : Uncovered worldR1 oOpt 29 .stateless .unknown
      ⟨.stateless, .unknown, 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .stateless .unknown
      ⟨.stateless, .unknown, 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_mstat_funkn_exact.1.uncovered (by decide +kernel), defect_sz_mstat_funkn_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother sz, father ar: exactly when a child is left without a nationality. The father was not born in ar and the parents are married or fatherhood is established (both readings). -/
theorem defect_sz_mnati_ffore_exact :
    ExactGap worldR1 oOpt 29 (.nat 29) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 25) (.nat 0) [[(0, .fBornX, false), (0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother national, father foreign (e.g. mother sz, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (6 such parent pairs in both readings). -/
theorem defect_sz_mnati_ffore : Uncovered worldR1 oOpt 29 (.nat 29) (.nat 0)
      ⟨(.nat 29), (.nat 0), 29, 0, 0, false, true, false, true, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 25) (.nat 0)
      ⟨(.nat 25), (.nat 0), 25, 0, 0, false, true, false, true, false, false, true⟩ :=
  ⟨defect_sz_mnati_ffore_exact.1.uncovered (by decide +kernel), defect_sz_mnati_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother sz, father s: exactly when a child is left without a nationality. The parents are married or fatherhood is established (both readings). -/
theorem defect_sz_mnati_fstat_exact :
    ExactGap worldR1 oOpt 29 (.nat 29) .stateless [[(0, .paternity, true)]] ∧
    ExactGap worldR2 oOpt 25 (.nat 25) .stateless [[(0, .paternity, true)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother national, father stateless (e.g. mother sz, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_mnati_fstat : Uncovered worldR1 oOpt 29 (.nat 29) .stateless
      ⟨(.nat 29), .stateless, 29, 0, 0, false, true, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 (.nat 25) .stateless
      ⟨(.nat 25), .stateless, 25, 0, 0, false, true, false, false, false, false, true⟩ :=
  ⟨defect_sz_mnati_fstat_exact.1.uncovered (by decide +kernel), defect_sz_mnati_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_bh_munkn_ffore_exact :
    ExactGap worldR1 oOpt 2 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bh_munkn_ffore : Uncovered worldR1 oOpt 2 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_bh_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_bs_munkn_ffore_exact :
    ExactGap worldR1 oOpt 4 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_bs_munkn_ffore : Uncovered worldR1 oOpt 4 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_bs_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar and the father does not live in de as its law asks; or the father does not live in de as its law asks and fatherhood is not established (both readings). -/
theorem defect_de_munkn_ffore_exact :
    ExactGap worldR1 oOpt 7 .unknown (.nat 0) [[(0, .fBornX, false), (7, .fRes, false)], [(7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 .unknown (.nat 0) [[(0, .fBornX, false), (6, .fRes, false)], [(6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_de_munkn_ffore : Uncovered worldR1 oOpt 7 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_de_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother u, father ar: exactly when a child is left without a nationality. First reading: the father was not born in ar and the father does not live in gb as its law asks; or the father does not live in gb as its law asks and fatherhood is not established. Second reading: fatherhood is not established; or the father was not born in ar and the father does not live in gb as its law asks. -/
theorem defect_gb_munkn_ffore_exact :
    ExactGap worldR1 oOpt 11 .unknown (.nat 0) [[(0, .fBornX, false), (11, .fRes, false)], [(11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 .unknown (.nat 0) [[(0, .paternity, false)], [(0, .fBornX, false), (9, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_gb_munkn_ffore : Uncovered worldR1 oOpt 11 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_gb_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_jp_munkn_ffore_exact :
    ExactGap worldR1 oOpt 16 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_jp_munkn_ffore : Uncovered worldR1 oOpt 16 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_jp_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_kw_munkn_ffore_exact :
    ExactGap worldR1 oOpt 18 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_kw_munkn_ffore : Uncovered worldR1 oOpt 18 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_kw_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_np_munkn_ffore_exact :
    ExactGap worldR1 oOpt 24 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_np_munkn_ffore : Uncovered worldR1 oOpt 24 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_np_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_om_munkn_ffore_exact :
    ExactGap worldR1 oOpt 25 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_om_munkn_ffore : Uncovered worldR1 oOpt 25 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_om_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_qa_munkn_ffore_exact :
    ExactGap worldR1 oOpt 27 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_qa_munkn_ffore : Uncovered worldR1 oOpt 27 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_qa_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother u, father ar: exactly when a child is left without a nationality. The father was not born in ar; or fatherhood is not established (both readings). -/
theorem defect_sz_munkn_ffore_exact :
    ExactGap worldR1 oOpt 29 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 .unknown (.nat 0) [[(0, .fBornX, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother unknown, father foreign (e.g. mother u, father ar): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (26 such parent pairs in both readings). -/
theorem defect_sz_munkn_ffore : Uncovered worldR1 oOpt 29 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .unknown (.nat 0)
      ⟨.unknown, (.nat 0), 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_munkn_ffore_exact.1.uncovered (by decide +kernel), defect_sz_munkn_ffore_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother u, father bh: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_bh_munkn_fnati_exact :
    ExactGap worldR1 oOpt 2 .unknown (.nat 2) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 2 .unknown (.nat 2) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother unknown, father national (e.g. mother u, father bh): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_munkn_fnati : Uncovered worldR1 oOpt 2 .unknown (.nat 2)
      ⟨.unknown, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .unknown (.nat 2)
      ⟨.unknown, (.nat 2), 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_bh_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother u, father bs: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_bs_munkn_fnati_exact :
    ExactGap worldR1 oOpt 4 .unknown (.nat 4) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 4 .unknown (.nat 4) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother unknown, father national (e.g. mother u, father bs): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_fnati : Uncovered worldR1 oOpt 4 .unknown (.nat 4)
      ⟨.unknown, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .unknown (.nat 4)
      ⟨.unknown, (.nat 4), 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_bs_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother u, father de: exactly when a child is left without a nationality. The father does not live in de as its law asks and fatherhood is not established (both readings). -/
theorem defect_de_munkn_fnati_exact :
    ExactGap worldR1 oOpt 7 .unknown (.nat 7) [[(7, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 6 .unknown (.nat 6) [[(6, .fRes, false), (0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother unknown, father national (e.g. mother u, father de): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_munkn_fnati : Uncovered worldR1 oOpt 7 .unknown (.nat 7)
      ⟨.unknown, (.nat 7), 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .unknown (.nat 6)
      ⟨.unknown, (.nat 6), 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_de_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother u, father gb: exactly when a child is left without a nationality. First reading: the father does not live in gb as its law asks and fatherhood is not established. Second reading: fatherhood is not established. -/
theorem defect_gb_munkn_fnati_exact :
    ExactGap worldR1 oOpt 11 .unknown (.nat 11) [[(11, .fRes, false), (0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 9 .unknown (.nat 9) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother unknown, father national (e.g. mother u, father gb): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_munkn_fnati : Uncovered worldR1 oOpt 11 .unknown (.nat 11)
      ⟨.unknown, (.nat 11), 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .unknown (.nat 9)
      ⟨.unknown, (.nat 9), 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_gb_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother u, father jp: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_jp_munkn_fnati_exact :
    ExactGap worldR1 oOpt 16 .unknown (.nat 16) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 13 .unknown (.nat 13) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother unknown, father national (e.g. mother u, father jp): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_munkn_fnati : Uncovered worldR1 oOpt 16 .unknown (.nat 16)
      ⟨.unknown, (.nat 16), 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .unknown (.nat 13)
      ⟨.unknown, (.nat 13), 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_jp_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother u, father kw: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_kw_munkn_fnati_exact :
    ExactGap worldR1 oOpt 18 .unknown (.nat 18) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 15 .unknown (.nat 15) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother unknown, father national (e.g. mother u, father kw): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_munkn_fnati : Uncovered worldR1 oOpt 18 .unknown (.nat 18)
      ⟨.unknown, (.nat 18), 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .unknown (.nat 15)
      ⟨.unknown, (.nat 15), 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_kw_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother u, father np: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_np_munkn_fnati_exact :
    ExactGap worldR1 oOpt 24 .unknown (.nat 24) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 20 .unknown (.nat 20) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother unknown, father national (e.g. mother u, father np): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_munkn_fnati : Uncovered worldR1 oOpt 24 .unknown (.nat 24)
      ⟨.unknown, (.nat 24), 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .unknown (.nat 20)
      ⟨.unknown, (.nat 20), 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_np_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother u, father om: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_om_munkn_fnati_exact :
    ExactGap worldR1 oOpt 25 .unknown (.nat 25) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 21 .unknown (.nat 21) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother unknown, father national (e.g. mother u, father om): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_munkn_fnati : Uncovered worldR1 oOpt 25 .unknown (.nat 25)
      ⟨.unknown, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .unknown (.nat 21)
      ⟨.unknown, (.nat 21), 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_om_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother u, father qa: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_qa_munkn_fnati_exact :
    ExactGap worldR1 oOpt 27 .unknown (.nat 27) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 23 .unknown (.nat 23) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother unknown, father national (e.g. mother u, father qa): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_munkn_fnati : Uncovered worldR1 oOpt 27 .unknown (.nat 27)
      ⟨.unknown, (.nat 27), 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .unknown (.nat 23)
      ⟨.unknown, (.nat 23), 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_qa_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bh, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bh_munkn_fstat_exact :
    ExactGap worldR1 oOpt 2 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 2 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bh; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bh_munkn_fstat : Uncovered worldR1 oOpt 2 .unknown .stateless
      ⟨.unknown, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 2 .unknown .stateless
      ⟨.unknown, .stateless, 2, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bh_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_bh_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bs_munkn_fstat_exact :
    ExactGap worldR1 oOpt 4 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 4 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_fstat : Uncovered worldR1 oOpt 4 .unknown .stateless
      ⟨.unknown, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .unknown .stateless
      ⟨.unknown, .stateless, 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_bs_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in de, mother u, father s: exactly when a child is left without a nationality. The father does not live in de as its law asks (both readings). -/
theorem defect_de_munkn_fstat_exact :
    ExactGap worldR1 oOpt 7 .unknown .stateless [[(7, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 6 .unknown .stateless [[(6, .fRes, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in de; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_de_munkn_fstat : Uncovered worldR1 oOpt 7 .unknown .stateless
      ⟨.unknown, .stateless, 7, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 6 .unknown .stateless
      ⟨.unknown, .stateless, 6, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_de_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_de_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in gb, mother u, father s: exactly when a child is left without a nationality. First reading: the father does not live in gb as its law asks. Second reading: the father does not live in gb as its law asks; or fatherhood is not established. -/
theorem defect_gb_munkn_fstat_exact :
    ExactGap worldR1 oOpt 11 .unknown .stateless [[(11, .fRes, false)]] ∧
    ExactGap worldR2 oOpt 9 .unknown .stateless [[(9, .fRes, false)], [(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in gb; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_gb_munkn_fstat : Uncovered worldR1 oOpt 11 .unknown .stateless
      ⟨.unknown, .stateless, 11, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 9 .unknown .stateless
      ⟨.unknown, .stateless, 9, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_gb_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_gb_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in jp, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_jp_munkn_fstat_exact :
    ExactGap worldR1 oOpt 16 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 13 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in jp; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_jp_munkn_fstat : Uncovered worldR1 oOpt 16 .unknown .stateless
      ⟨.unknown, .stateless, 16, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 13 .unknown .stateless
      ⟨.unknown, .stateless, 13, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_jp_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_jp_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in kw, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_kw_munkn_fstat_exact :
    ExactGap worldR1 oOpt 18 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 15 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in kw; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_kw_munkn_fstat : Uncovered worldR1 oOpt 18 .unknown .stateless
      ⟨.unknown, .stateless, 18, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 15 .unknown .stateless
      ⟨.unknown, .stateless, 15, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_kw_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_kw_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in np, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_np_munkn_fstat_exact :
    ExactGap worldR1 oOpt 24 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 20 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in np; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_np_munkn_fstat : Uncovered worldR1 oOpt 24 .unknown .stateless
      ⟨.unknown, .stateless, 24, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 20 .unknown .stateless
      ⟨.unknown, .stateless, 20, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_np_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_np_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in om, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_om_munkn_fstat_exact :
    ExactGap worldR1 oOpt 25 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 21 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in om; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_om_munkn_fstat : Uncovered worldR1 oOpt 25 .unknown .stateless
      ⟨.unknown, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 21 .unknown .stateless
      ⟨.unknown, .stateless, 21, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_om_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_om_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in qa, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_qa_munkn_fstat_exact :
    ExactGap worldR1 oOpt 27 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 23 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in qa; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_qa_munkn_fstat : Uncovered worldR1 oOpt 27 .unknown .stateless
      ⟨.unknown, .stateless, 27, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 23 .unknown .stateless
      ⟨.unknown, .stateless, 23, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_qa_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_qa_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother u, father s: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_sz_munkn_fstat_exact :
    ExactGap worldR1 oOpt 29 .unknown .stateless [[]] ∧
    ExactGap worldR2 oOpt 25 .unknown .stateless [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother unknown, father stateless (e.g. mother u, father s): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_munkn_fstat : Uncovered worldR1 oOpt 29 .unknown .stateless
      ⟨.unknown, .stateless, 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .unknown .stateless
      ⟨.unknown, .stateless, 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_munkn_fstat_exact.1.uncovered (by decide +kernel), defect_sz_munkn_fstat_exact.2.uncovered (by decide +kernel)⟩

/-- Born in sz, mother u, father sz: exactly when a child is left without a nationality. Fatherhood is not established (both readings). -/
theorem defect_sz_munkn_fnati_exact :
    ExactGap worldR1 oOpt 29 .unknown (.nat 29) [[(0, .paternity, false)]] ∧
    ExactGap worldR2 oOpt 25 .unknown (.nat 25) [[(0, .paternity, false)]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in sz; mother unknown, father national (e.g. mother u, father sz): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_sz_munkn_fnati : Uncovered worldR1 oOpt 29 .unknown (.nat 29)
      ⟨.unknown, (.nat 29), 29, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 25 .unknown (.nat 25)
      ⟨.unknown, (.nat 25), 25, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_sz_munkn_fnati_exact.1.uncovered (by decide +kernel), defect_sz_munkn_fnati_exact.2.uncovered (by decide +kernel)⟩

/-- Born in bs, mother u, father u: exactly when a child is left without a nationality. Always (both readings). -/
theorem defect_bs_munkn_funkn_exact :
    ExactGap worldR1 oOpt 4 .unknown .unknown [[]] ∧
    ExactGap worldR2 oOpt 4 .unknown .unknown [[]] :=
  ⟨exactGap (by decide +kernel), exactGap (by decide +kernel)⟩

/-- Born in bs; mother unknown, father unknown (e.g. mother u, father u): no country of either reading's set grants nationality, counting safeguards and the options or registrations parents can make (1 such parent pairs in both readings). -/
theorem defect_bs_munkn_funkn : Uncovered worldR1 oOpt 4 .unknown .unknown
      ⟨.unknown, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩ ∧
    Uncovered worldR2 oOpt 4 .unknown .unknown
      ⟨.unknown, .unknown, 4, 0, 0, false, false, false, false, false, false, true⟩ :=
  ⟨defect_bs_munkn_funkn_exact.1.uncovered (by decide +kernel), defect_bs_munkn_funkn_exact.2.uncovered (by decide +kernel)⟩

/-! ## Controls: an exact set that is too small or too large is refused -/
example : chkExact worldR1 oOpt 2 (.nat 0) (.nat 0) [[(0, .mBornX, false), (0, .fBornX, false)]] = false := by decide +kernel
example : chkExact worldR1 oOpt 2 (.nat 0) (.nat 0) [[(0, .mBornX, false)]] = false := by decide +kernel
example : chkExact worldR2 oOpt 9 .stateless (.nat 9) [[(9, .mRes, false), (9, .fRes, false), (0, .paternity, false)]] = false := by decide +kernel

/-! ## Controls: the same births to a mother and a father who are both citizens of the country of birth, married, are covered -/
example : coveredB worldR1 oOpt ⟨(.nat 2), (.nat 2), 2, 2, 2, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 2), (.nat 2), 2, 2, 2, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- bh
example : coveredB worldR1 oOpt ⟨(.nat 4), (.nat 4), 4, 4, 4, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 4), (.nat 4), 4, 4, 4, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- bs
example : coveredB worldR1 oOpt ⟨(.nat 7), (.nat 7), 7, 7, 7, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 6), (.nat 6), 6, 6, 6, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- de
example : coveredB worldR1 oOpt ⟨(.nat 11), (.nat 11), 11, 11, 11, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 9), (.nat 9), 9, 9, 9, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- gb
example : coveredB worldR1 oOpt ⟨(.nat 16), (.nat 16), 16, 16, 16, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 13), (.nat 13), 13, 13, 13, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- jp
example : coveredB worldR1 oOpt ⟨(.nat 18), (.nat 18), 18, 18, 18, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 15), (.nat 15), 15, 15, 15, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- kw
example : coveredB worldR1 oOpt ⟨(.nat 24), (.nat 24), 24, 24, 24, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 20), (.nat 20), 20, 20, 20, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- np
example : coveredB worldR1 oOpt ⟨(.nat 25), (.nat 25), 25, 25, 25, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 21), (.nat 21), 21, 21, 21, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- om
example : coveredB worldR1 oOpt ⟨(.nat 27), (.nat 27), 27, 27, 27, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 23), (.nat 23), 23, 23, 23, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- qa
example : coveredB worldR1 oOpt ⟨(.nat 29), (.nat 29), 29, 29, 29, true, false, false, false, true, true, true⟩ = true ∧ coveredB worldR2 oOpt ⟨(.nat 25), (.nat 25), 25, 25, 25, true, false, false, false, true, true, true⟩ = true := by decide +kernel -- sz

end Natl
