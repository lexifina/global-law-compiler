import Queue

theorem StreamProof.Jump.case_0000 : StreamQ.polarity false (∃ l i j r, ([11,11,10] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([11,11,10] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0000
theorem StreamProof.Jump.case_0001 : StreamQ.polarity false (∃ l i j r, ([13,13,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([13,13,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0001
theorem StreamProof.Jump.case_0002 : StreamQ.polarity false (∃ l i j r, ([3,3,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,3,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0002
theorem StreamProof.Jump.case_0003 : StreamQ.polarity false (∃ l i j r, ([8,8,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,8,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0003
theorem StreamProof.Jump.case_0004 : StreamQ.polarity false (∃ l i j r, ([8,8,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,8,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0004
theorem StreamProof.Jump.case_0005 : StreamQ.polarity false (∃ l i j r, ([17,17,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([17,17,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0005
theorem StreamProof.Jump.case_0006 : StreamQ.polarity false (∃ l i j r, ([18,18,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([18,18,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0006
theorem StreamProof.Jump.case_0007 : StreamQ.polarity false (∃ l i j r, ([19,19,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([19,19,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0007
theorem StreamProof.Jump.case_0008 : StreamQ.polarity false (∃ l i j r, ([2,2,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,2,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0008
theorem StreamProof.Jump.case_0009 : StreamQ.polarity false (∃ l i j r, ([3,3,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0009
theorem StreamProof.Jump.case_0010 : StreamQ.polarity false (∃ l i j r, ([5,5,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,5,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0010
theorem StreamProof.Jump.case_0011 : StreamQ.polarity false (∃ l i j r, ([3,3,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,3,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0011
theorem StreamProof.Jump.case_0012 : StreamQ.polarity false (∃ l i j r, ([11,11,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([11,11,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0012
theorem StreamProof.Jump.case_0013 : StreamQ.polarity false (∃ l i j r, ([5,5,1,2,3,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,5,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0013
theorem StreamProof.Jump.case_0014 : StreamQ.polarity false (∃ l i j r, ([4,4,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([4,4,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0014
theorem StreamProof.Jump.case_0015 : StreamQ.polarity true (∃ l i j r, ([1,1,1987] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([1,1,1987] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0015
theorem StreamProof.Jump.case_0016 : StreamQ.polarity true (∃ l i j r, ([14,14,3,4,15] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([14,14,3,4,15] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0016
theorem StreamProof.Jump.case_0017 : StreamQ.polarity true (∃ l i j r, ([16,16,3,25,1986] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([16,16,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0017
theorem StreamProof.Jump.case_0018 : StreamQ.polarity true (∃ l i j r, ([19,19,3,25,1986] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([19,19,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0018
theorem StreamProof.Jump.case_0019 : StreamQ.polarity true (∃ l i j r, ([2,2,30,1992,1992] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,2,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0019
theorem StreamProof.Jump.case_0020 : StreamQ.polarity true (∃ l i j r, ([23,23,2,11] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([23,23,2,11] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0020
theorem StreamProof.Jump.case_0021 : StreamQ.polarity true (∃ l i j r, ([25,25,1991] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([25,25,1991] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0021
theorem StreamProof.Jump.case_0022 : StreamQ.polarity true (∃ l i j r, ([26,26,3,25,1986] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,26,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0022
theorem StreamProof.Jump.case_0023 : StreamQ.polarity true (∃ l i j r, ([5,5,7,1986,30,1992,1992] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,5,7,1986,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0023
theorem StreamProof.Jump.case_0024 : StreamQ.polarity true (∃ l i j r, ([7,7,2,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([7,7,2,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0024
theorem StreamProof.Jump.case_0025 : StreamQ.polarity true (∃ l i j r, ([12,12,1,2,3,17,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([12,12,1,2,3,17,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0025
theorem StreamProof.Jump.case_0026 : StreamQ.polarity false (∃ l i j r, ([14,14,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([14,14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0026
theorem StreamProof.Jump.case_0027 : StreamQ.polarity false (∃ l i j r, ([3,3,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0027
theorem StreamProof.Jump.case_0028 : StreamQ.polarity true (∃ l i j r, ([1,1,1,2,3,17,1973,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([1,1,1,2,3,17,1973,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0028
theorem StreamProof.Jump.case_0029 : StreamQ.polarity false (∃ l i j r, ([2,2,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0029
theorem StreamProof.Jump.case_0030 : StreamQ.polarity false (∃ l i j r, ([16,16,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([16,16,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0030
theorem StreamProof.Jump.case_0031 : StreamQ.polarity false (∃ l i j r, ([23,23,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([23,23,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0031
theorem StreamProof.Jump.case_0032 : StreamQ.polarity false (∃ l i j r, ([26,26,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0032
theorem StreamProof.Jump.case_0033 : StreamQ.polarity false (∃ l i j r, ([5,5,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0033
theorem StreamProof.Jump.case_0034 : StreamQ.polarity true (∃ l i j r, ([10,10,2,26,4,25] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([10,10,2,26,4,25] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0034
theorem StreamProof.Jump.case_0035 : StreamQ.polarity false (∃ l i j r, ([15,15,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([15,15,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0035
theorem StreamProof.Jump.case_0036 : StreamQ.polarity true (∃ l i j r, ([2,2,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,2,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0036
theorem StreamProof.Jump.case_0037 : StreamQ.polarity false (∃ l i j r, ([4,4,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([4,4,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0037
theorem StreamProof.Jump.case_0038 : StreamQ.polarity false (∃ l i j r, ([7,7,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([7,7,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0038
theorem StreamProof.Jump.case_0039 : StreamQ.polarity false (∃ l i j r, ([8,8,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,8,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0039
theorem StreamProof.Jump.case_0040 : StreamQ.polarity true (∃ l i j r, ([104,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([104,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0040
theorem StreamProof.Jump.case_0041 : StreamQ.polarity true (∃ l i j r, ([105,1,1958,30,25,1957,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([105,1,1958,30,25,1957,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0041
theorem StreamProof.Jump.case_0042 : StreamQ.polarity true (∃ l i j r, ([106,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([106,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0042
theorem StreamProof.Jump.case_0043 : StreamQ.polarity true (∃ l i j r, ([11,7,8,10] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([11,7,8,10] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0043
theorem StreamProof.Jump.case_0044 : StreamQ.polarity false (∃ l i j r, ([134,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([134,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0044
theorem StreamProof.Jump.case_0045 : StreamQ.polarity true (∃ l i j r, ([144,12,83] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([144,12,83] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0045
theorem StreamProof.Jump.case_0046 : StreamQ.polarity true (∃ l i j r, ([17,1,18,23,48,2,1,3,1,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([17,1,18,23,48,2,1,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0046
theorem StreamProof.Jump.case_0047 : StreamQ.polarity true (∃ l i j r, ([172,1,2,3,4,314] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([172,1,2,3,4,314] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0047
theorem StreamProof.Jump.case_0048 : StreamQ.polarity false (∃ l i j r, ([174,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([174,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0048
theorem StreamProof.Jump.case_0049 : StreamQ.polarity true (∃ l i j r, ([176,1,2,3,322,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([176,1,2,3,322,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0049
theorem StreamProof.Jump.case_0050 : StreamQ.polarity false (∃ l i j r, ([194,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([194,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0050
theorem StreamProof.Jump.case_0051 : StreamQ.polarity true (∃ l i j r, ([198,2,22,1972] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([198,2,22,1972] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0051
theorem StreamProof.Jump.case_0052 : StreamQ.polarity false (∃ l i j r, ([20,19,17] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([20,19,17] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0052
theorem StreamProof.Jump.case_0053 : StreamQ.polarity true (∃ l i j r, ([206,48,2,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([206,48,2,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0053
theorem StreamProof.Jump.case_0054 : StreamQ.polarity false (∃ l i j r, ([21,17,17] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([21,17,17] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0054
theorem StreamProof.Jump.case_0055 : StreamQ.polarity true (∃ l i j r, ([22,1,18,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([22,1,18,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0055
theorem StreamProof.Jump.case_0056 : StreamQ.polarity true (∃ l i j r, ([24,1,2,3,12,13,12,13,13,12] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([24,1,2,3,12,13,12,13,13,12] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0056
theorem StreamProof.Jump.case_0057 : StreamQ.polarity true (∃ l i j r, ([25,1,16,1,2,2,1,17,23,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([25,1,16,1,2,2,1,17,23,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0057
theorem StreamProof.Jump.case_0058 : StreamQ.polarity true (∃ l i j r, ([26,1,24,25,2,24] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,1,24,25,2,24] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0058
theorem StreamProof.Jump.case_0059 : StreamQ.polarity true (∃ l i j r, ([29,103,104] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([29,103,104] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0059
theorem StreamProof.Jump.case_0060 : StreamQ.polarity true (∃ l i j r, ([38,258,259] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([38,258,259] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0060
theorem StreamProof.Jump.case_0061 : StreamQ.polarity true (∃ l i j r, ([39,33,36,37] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([39,33,36,37] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0061
theorem StreamProof.Jump.case_0062 : StreamQ.polarity true (∃ l i j r, ([4,1,2,134] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([4,1,2,134] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0062
theorem StreamProof.Jump.case_0063 : StreamQ.polarity false (∃ l i j r, ([46,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0063
theorem StreamProof.Jump.case_0064 : StreamQ.polarity false (∃ l i j r, ([52,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([52,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0064
theorem StreamProof.Jump.case_0065 : StreamQ.polarity true (∃ l i j r, ([57,1,8,2,58,62,63] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([57,1,8,2,58,62,63] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0065
theorem StreamProof.Jump.case_0066 : StreamQ.polarity false (∃ l i j r, ([58,43,44] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([58,43,44] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0066
theorem StreamProof.Jump.case_0067 : StreamQ.polarity true (∃ l i j r, ([60,10,68,69] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([60,10,68,69] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0067
theorem StreamProof.Jump.case_0068 : StreamQ.polarity true (∃ l i j r, ([62,1,60,59,2,7,3,89,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([62,1,60,59,2,7,3,89,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0068
theorem StreamProof.Jump.case_0069 : StreamQ.polarity false (∃ l i j r, ([75,7,8] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([75,7,8] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0069
theorem StreamProof.Jump.case_0070 : StreamQ.polarity true (∃ l i j r, ([76,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([76,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0070
theorem StreamProof.Jump.case_0071 : StreamQ.polarity false (∃ l i j r, ([78,77,77] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([78,77,77] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0071
theorem StreamProof.Jump.case_0072 : StreamQ.polarity false (∃ l i j r, ([8,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0072
theorem StreamProof.Jump.case_0073 : StreamQ.polarity true (∃ l i j r, ([82,79,258,259] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([82,79,258,259] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0073
theorem StreamProof.Jump.case_0074 : StreamQ.polarity true (∃ l i j r, ([83,1,2,1,164,157,1,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([83,1,2,1,164,157,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0074
theorem StreamProof.Jump.case_0075 : StreamQ.polarity false (∃ l i j r, ([89,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([89,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0075
theorem StreamProof.Jump.case_0076 : StreamQ.polarity false (∃ l i j r, ([9,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([9,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0076
theorem StreamProof.Jump.case_0077 : StreamQ.polarity false (∃ l i j r, ([1,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([1,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0077
theorem StreamProof.Jump.case_0078 : StreamQ.polarity false (∃ l i j r, ([100,80,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([100,80,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0078
theorem StreamProof.Jump.case_0079 : StreamQ.polarity false (∃ l i j r, ([101,81,1,2,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([101,81,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0079
