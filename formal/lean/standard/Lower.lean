import Balance
namespace Council
open Calibrate

-- Generated using both pinned readings. See Design.md for the arithmetic question only.
def people : List Int := [80704691, 66076909, 64105654, 61152798, 46507760, 38018000, 19942642, 17082000, 11203992, 10992783, 10427301, 10398697, 9877365, 9644864, 8511000, 7245677, 5621607, 5451270, 5400598, 4604029, 4246809, 2943472, 2061085, 2001468, 1315819, 858000, 549680, 425384]
def tests : List Cut := [(314570239, 62), (329791380, 65)]
def ticks : List Int := [15906434, 13023381, 12634858, 12052867, 9166414, 7493131, 3930581, 3366764, 2208243, 2166615, 2055162, 2049524, 1946773, 1900948, 1677469, 1428082, 1107986, 1074414, 1064428, 907428, 837022, 580142, 406229, 394477, 259341, 169107, 108339, 83841]
def table : List Row :=
  [⟨(314570239, 62), [true, true, false, true, true, false, false, true, true, false, true, false, false, true, false, false, false, false, false, true, true, false, true, false, false, true, false, false], 89762⟩,
   ⟨(329791380, 65), [true, false, true, true, true, false, false, true, true, true, false, false, true, false, true, true, true, false, false, false, false, false, true, true, true, true, true, false], 59122⟩,
   ⟨(329791380, 65), [true, true, true, true, false, false, false, false, false, false, false, true, true, false, true, true, true, false, true, true, false, true, false, false, true, true, true, true], 702007⟩,
   ⟨(329791380, 65), [true, false, false, true, true, true, true, true, false, true, false, true, true, false, true, true, false, true, true, false, true, true, false, false, true, false, false, false], 2762471⟩,
   ⟨(329791380, 65), [false, true, true, true, false, true, true, false, true, true, true, true, true, false, true, false, true, true, true, false, false, false, true, false, false, false, true, false], 566496⟩,
   ⟨(329791380, 65), [false, true, true, true, true, false, true, true, true, false, true, true, true, false, false, false, false, false, true, false, true, true, false, false, false, false, false, true], 705095⟩,
   ⟨(329791380, 65), [true, false, true, true, true, false, false, false, true, true, true, false, true, false, true, true, true, true, false, false, true, false, false, true, true, false, false, true], 684807⟩,
   ⟨(329791380, 65), [true, false, true, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, false, true, true, true, true, false, true, true], 1537432⟩,
   ⟨(329791380, 65), [false, true, true, true, true, true, true, false, false, false, false, true, false, false, false, true, false, true, false, true, false, true, true, false, false, true, false, true], 1585639⟩,
   ⟨(329791380, 65), [true, false, true, true, true, false, false, true, false, true, true, false, true, false, false, true, true, true, true, false, true, false, false, false, false, false, true, true], 489979⟩,
   ⟨(314570239, 62), [true, false, true, true, true, false, false, true, true, false, true, false, true, false, false, false, true, false, true, false, false, false, true, false, false, false, false, true], 57453⟩,
   ⟨(314570239, 62), [true, true, true, false, true, false, false, false, true, false, false, false, true, false, true, true, true, true, false, true, false, false, true, false, true, true, false, true], 2058073⟩,
   ⟨(329791380, 65), [true, true, false, true, true, false, false, true, true, false, true, false, true, false, true, false, false, true, true, false, true, false, false, false, true, true, true, true], 1118611⟩,
   ⟨(314570239, 62), [false, true, true, true, true, false, false, false, true, true, true, false, true, false, true, true, false, true, false, true, false, true, true, true, false, true, true, false], 392498⟩,
   ⟨(314570239, 62), [true, true, false, true, false, false, true, false, true, true, true, true, true, false, true, true, false, true, false, true, false, true, true, true, false, false, true, true], 181861⟩,
   ⟨(314570239, 62), [true, true, false, true, false, true, false, false, true, true, true, true, false, false, true, true, false, false, false, true, false, true, false, false, true, false, true, true], 1136124⟩,
   ⟨(314570239, 62), [true, true, false, true, false, false, true, true, true, true, false, true, true, true, false, false, true, true, false, false, true, false, false, false, true, true, false, false], 84027⟩,
   ⟨(314570239, 62), [false, true, true, true, true, false, true, false, false, false, false, true, true, false, true, true, true, false, true, false, false, true, true, true, true, true, true, false], 1024255⟩,
   ⟨(314570239, 62), [true, true, true, true, false, false, false, false, false, true, false, false, false, true, true, false, false, false, true, true, false, false, true, false, true, false, false, false], 90540⟩,
   ⟨(314570239, 62), [true, true, true, false, true, false, false, false, false, false, true, true, false, false, false, true, true, true, false, true, true, true, true, true, true, true, false, false], 1425784⟩,
   ⟨(314570239, 62), [true, true, true, false, false, true, false, false, true, true, true, false, true, false, false, true, false, true, false, true, false, true, true, false, false, true, false, false], 511751⟩,
   ⟨(314570239, 62), [false, false, true, true, true, true, true, true, true, false, true, true, true, false, false, false, true, true, true, true, false, true, false, false, false, true, true, true], 1006956⟩,
   ⟨(329791380, 65), [true, false, true, true, true, false, true, false, true, false, false, true, true, true, false, false, false, false, true, true, true, false, false, true, false, false, false, false], 322346⟩,
   ⟨(329791380, 65), [true, false, true, true, true, false, false, false, true, true, false, false, true, true, true, true, false, true, false, true, true, true, false, false, true, true, false, true], 824827⟩,
   ⟨(329791380, 65), [true, false, true, false, true, true, true, true, false, false, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, false, false, false], 2184463⟩,
   ⟨(329791380, 65), [false, true, true, true, true, true, false, true, false, false, false, false, false, false, false, true, true, false, true, true, true, true, true, true, true, true, true, false], 265175⟩,
   ⟨(329791380, 65), [true, true, true, false, true, false, false, true, false, false, false, true, true, true, false, true, false, false, false, true, true, true, true, true, true, false, true, true], 103781⟩,
   ⟨(329791380, 65), [false, true, true, true, false, true, true, true, true, true, true, false, false, true, false, true, false, false, true, true, false, false, true, false, false, true, true, true], 887886⟩]

theorem noCoarser : ∀ d : Nat, d ≤ 5 → ∀ x, ¬ Fits people tests (10^d) x := by
  apply excludesCoarser
  exact excludes table 1078089 (by decide +kernel)

end Council
#print axioms Council.noCoarser
