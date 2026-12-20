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

theorem StreamProof.Jump.case_0080 : StreamQ.polarity true (∃ l i j r, ([104,84,103,101,3,102] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([104,84,103,101,3,102] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0080
theorem StreamProof.Jump.case_0081 : StreamQ.polarity true (∃ l i j r, ([105,85,1,104,101,102,2,3,103,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([105,85,1,104,101,102,2,3,103,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0081
theorem StreamProof.Jump.case_0082 : StreamQ.polarity true (∃ l i j r, ([107,87,1,2,3,349] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([107,87,1,2,3,349] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0082
theorem StreamProof.Jump.case_0083 : StreamQ.polarity true (∃ l i j r, ([109,89,107,108,108,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([109,89,107,108,108,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0083
theorem StreamProof.Jump.case_0084 : StreamQ.polarity true (∃ l i j r, ([115,94,114] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([115,94,114] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0084
theorem StreamProof.Jump.case_0085 : StreamQ.polarity true (∃ l i j r, ([117,97,1,116,2,116,116] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([117,97,1,116,2,116,116] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0085
theorem StreamProof.Jump.case_0086 : StreamQ.polarity true (∃ l i j r, ([119,4,1,3,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([119,4,1,3,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0086
theorem StreamProof.Jump.case_0087 : StreamQ.polarity true (∃ l i j r, ([12,153,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([12,153,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0087
theorem StreamProof.Jump.case_0088 : StreamQ.polarity true (∃ l i j r, ([120,98,3,121,2,119] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([120,98,3,121,2,119] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0088
theorem StreamProof.Jump.case_0089 : StreamQ.polarity false (∃ l i j r, ([122,100,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([122,100,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0089
theorem StreamProof.Jump.case_0090 : StreamQ.polarity false (∃ l i j r, ([123,101,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([123,101,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0090
theorem StreamProof.Jump.case_0091 : StreamQ.polarity true (∃ l i j r, ([125,103,1,2,123,124] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([125,103,1,2,123,124] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0091
theorem StreamProof.Jump.case_0092 : StreamQ.polarity false (∃ l i j r, ([128,106,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([128,106,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0092
theorem StreamProof.Jump.case_0093 : StreamQ.polarity true (∃ l i j r, ([138,111,4,1,2,3,1,2,238,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([138,111,4,1,2,3,1,2,238,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0093
theorem StreamProof.Jump.case_0094 : StreamQ.polarity true (∃ l i j r, ([14,16,4,93,106,107] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([14,16,4,93,106,107] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0094
theorem StreamProof.Jump.case_0095 : StreamQ.polarity true (∃ l i j r, ([141,123,3,117,2,1,129,1,44,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([141,123,3,117,2,1,129,1,44,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0095
theorem StreamProof.Jump.case_0096 : StreamQ.polarity false (∃ l i j r, ([142,124,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([142,124,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0096
theorem StreamProof.Jump.case_0097 : StreamQ.polarity false (∃ l i j r, ([143,119,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([143,119,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0097
theorem StreamProof.Jump.case_0098 : StreamQ.polarity true (∃ l i j r, ([144,120,1,143,2,2,143,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([144,120,1,143,2,2,143,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0098
theorem StreamProof.Jump.case_0099 : StreamQ.polarity false (∃ l i j r, ([145,125,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([145,125,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0099
theorem StreamProof.Jump.case_0100 : StreamQ.polarity true (∃ l i j r, ([146,126,1,145,121,2,2,148] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([146,126,1,145,121,2,2,148] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0100
theorem StreamProof.Jump.case_0101 : StreamQ.polarity false (∃ l i j r, ([147,127,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([147,127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0101
theorem StreamProof.Jump.case_0102 : StreamQ.polarity true (∃ l i j r, ([15,255,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([15,255,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0102
theorem StreamProof.Jump.case_0103 : StreamQ.polarity true (∃ l i j r, ([150,130,240,148] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([150,130,240,148] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0103
theorem StreamProof.Jump.case_0104 : StreamQ.polarity true (∃ l i j r, ([151,136,18,1961,1989] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([151,136,18,1961,1989] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0104
theorem StreamProof.Jump.case_0105 : StreamQ.polarity true (∃ l i j r, ([154,138,1,2,3,4,2,3,155] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([154,138,1,2,3,4,2,3,155] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0105
theorem StreamProof.Jump.case_0106 : StreamQ.polarity true (∃ l i j r, ([155,139,1,2,153,153,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([155,139,1,2,153,153,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0106
theorem StreamProof.Jump.case_0107 : StreamQ.polarity true (∃ l i j r, ([156,140,151] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([156,140,151] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0107
theorem StreamProof.Jump.case_0108 : StreamQ.polarity false (∃ l i j r, ([157,141,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([157,141,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0108
theorem StreamProof.Jump.case_0109 : StreamQ.polarity true (∃ l i j r, ([159,143,151] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([159,143,151] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0109
theorem StreamProof.Jump.case_0110 : StreamQ.polarity true (∃ l i j r, ([16,286,1,2,39] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([16,286,1,2,39] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0110
theorem StreamProof.Jump.case_0111 : StreamQ.polarity true (∃ l i j r, ([160,144,240] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([160,144,240] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0111
theorem StreamProof.Jump.case_0112 : StreamQ.polarity false (∃ l i j r, ([165,149,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([165,149,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0112
theorem StreamProof.Jump.case_0113 : StreamQ.polarity false (∃ l i j r, ([166,150,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([166,150,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0113
theorem StreamProof.Jump.case_0114 : StreamQ.polarity false (∃ l i j r, ([167,151,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([167,151,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0114
theorem StreamProof.Jump.case_0115 : StreamQ.polarity true (∃ l i j r, ([169,153,1,2,1,114,3,2,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([169,153,1,2,1,114,3,2,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0115
theorem StreamProof.Jump.case_0116 : StreamQ.polarity false (∃ l i j r, ([17,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([17,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0116
theorem StreamProof.Jump.case_0117 : StreamQ.polarity true (∃ l i j r, ([170,154,1,26,174,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([170,154,1,26,174,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0117
theorem StreamProof.Jump.case_0118 : StreamQ.polarity true (∃ l i j r, ([171,155,1,170,177,2,170,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([171,155,1,170,177,2,170,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0118
theorem StreamProof.Jump.case_0119 : StreamQ.polarity true (∃ l i j r, ([172,156,171,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([172,156,171,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0119
theorem StreamProof.Jump.case_0120 : StreamQ.polarity true (∃ l i j r, ([175,159,174,174] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([175,159,174,174] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0120
theorem StreamProof.Jump.case_0121 : StreamQ.polarity true (∃ l i j r, ([177,161,178] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([177,161,178] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0121
theorem StreamProof.Jump.case_0122 : StreamQ.polarity true (∃ l i j r, ([178,162,43,164] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([178,162,43,164] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0122
theorem StreamProof.Jump.case_0123 : StreamQ.polarity false (∃ l i j r, ([181,165,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([181,165,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0123
theorem StreamProof.Jump.case_0124 : StreamQ.polarity true (∃ l i j r, ([182,166,1,180,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([182,166,1,180,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0124
theorem StreamProof.Jump.case_0125 : StreamQ.polarity true (∃ l i j r, ([188,172,187,183,184,185] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([188,172,187,183,184,185] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0125
theorem StreamProof.Jump.case_0126 : StreamQ.polarity true (∃ l i j r, ([189,1,2,1,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([189,1,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0126
theorem StreamProof.Jump.case_0127 : StreamQ.polarity false (∃ l i j r, ([19,13,1,2,1,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([19,13,1,2,1,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0127
theorem StreamProof.Jump.case_0128 : StreamQ.polarity false (∃ l i j r, ([191,174,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([191,174,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0128
theorem StreamProof.Jump.case_0129 : StreamQ.polarity true (∃ l i j r, ([193,176,192] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([193,176,192] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0129
theorem StreamProof.Jump.case_0130 : StreamQ.polarity false (∃ l i j r, ([195,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([195,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0130
theorem StreamProof.Jump.case_0131 : StreamQ.polarity false (∃ l i j r, ([196,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([196,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0131
theorem StreamProof.Jump.case_0132 : StreamQ.polarity false (∃ l i j r, ([197,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([197,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0132
theorem StreamProof.Jump.case_0133 : StreamQ.polarity true (∃ l i j r, ([199,183,1,2,3,4,5,203] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([199,183,1,2,3,4,5,203] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0133
theorem StreamProof.Jump.case_0134 : StreamQ.polarity false (∃ l i j r, ([2,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0134
theorem StreamProof.Jump.case_0135 : StreamQ.polarity false (∃ l i j r, ([20,17,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([20,17,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0135
theorem StreamProof.Jump.case_0136 : StreamQ.polarity true (∃ l i j r, ([201,185,200,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([201,185,200,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0136
theorem StreamProof.Jump.case_0137 : StreamQ.polarity true (∃ l i j r, ([202,186,203] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([202,186,203] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0137
theorem StreamProof.Jump.case_0138 : StreamQ.polarity true (∃ l i j r, ([204,188,198,203] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([204,188,198,203] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0138
theorem StreamProof.Jump.case_0139 : StreamQ.polarity false (∃ l i j r, ([208,177,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([208,177,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0139
theorem StreamProof.Jump.case_0140 : StreamQ.polarity true (∃ l i j r, ([209,179,1,2,21,208,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([209,179,1,2,21,208,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0140
theorem StreamProof.Jump.case_0141 : StreamQ.polarity true (∃ l i j r, ([21,18,1,2,1,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([21,18,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0141
theorem StreamProof.Jump.case_0142 : StreamQ.polarity false (∃ l i j r, ([210,180,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([210,180,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0142
theorem StreamProof.Jump.case_0143 : StreamQ.polarity true (∃ l i j r, ([212,181,1,208,211,2,1,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([212,181,1,208,211,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0143
theorem StreamProof.Jump.case_0144 : StreamQ.polarity true (∃ l i j r, ([214,1,2,3,4,1,21,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([214,1,2,3,4,1,21,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0144
theorem StreamProof.Jump.case_0145 : StreamQ.polarity true (∃ l i j r, ([215,301,1,2,2,2,1,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([215,301,1,2,2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0145
theorem StreamProof.Jump.case_0146 : StreamQ.polarity false (∃ l i j r, ([216,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([216,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0146
theorem StreamProof.Jump.case_0147 : StreamQ.polarity true (∃ l i j r, ([22,19,1,2,223,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([22,19,1,2,223,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0147
theorem StreamProof.Jump.case_0148 : StreamQ.polarity true (∃ l i j r, ([220,302,304,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([220,302,304,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0148
theorem StreamProof.Jump.case_0149 : StreamQ.polarity false (∃ l i j r, ([221,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([221,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0149
theorem StreamProof.Jump.case_0150 : StreamQ.polarity true (∃ l i j r, ([222,1,2,3,31,1,240,71,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([222,1,2,3,31,1,240,71,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0150
theorem StreamProof.Jump.case_0151 : StreamQ.polarity false (∃ l i j r, ([224,191,10,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([224,191,10,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0151
theorem StreamProof.Jump.case_0152 : StreamQ.polarity false (∃ l i j r, ([228,195,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([228,195,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0152
theorem StreamProof.Jump.case_0153 : StreamQ.polarity false (∃ l i j r, ([234,201,17] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([234,201,17] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0153
theorem StreamProof.Jump.case_0154 : StreamQ.polarity true (∃ l i j r, ([235,1,16,4,238,2,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([235,1,16,4,238,2,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0154
theorem StreamProof.Jump.case_0155 : StreamQ.polarity true (∃ l i j r, ([236,16,6,16,9] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([236,16,6,16,9] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0155
theorem StreamProof.Jump.case_0156 : StreamQ.polarity true (∃ l i j r, ([24,21,11,227,228,13,55,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([24,21,11,227,228,13,55,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0156
theorem StreamProof.Jump.case_0157 : StreamQ.polarity false (∃ l i j r, ([240,207,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([240,207,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0157
theorem StreamProof.Jump.case_0158 : StreamQ.polarity false (∃ l i j r, ([244,17,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([244,17,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0158
theorem StreamProof.Jump.case_0159 : StreamQ.polarity true (∃ l i j r, ([245,213,247] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([245,213,247] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0159

theorem StreamProof.Jump.case_0160 : StreamQ.polarity true (∃ l i j r, ([246,215,17,3,17,7,18,1,17] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([246,215,17,3,17,7,18,1,17] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0160
theorem StreamProof.Jump.case_0161 : StreamQ.polarity true (∃ l i j r, ([248,217,2,18,4,17,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([248,217,2,18,4,17,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0161
theorem StreamProof.Jump.case_0162 : StreamQ.polarity true (∃ l i j r, ([249,218,2,212,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([249,218,2,212,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0162
theorem StreamProof.Jump.case_0163 : StreamQ.polarity false (∃ l i j r, ([25,22,20,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([25,22,20,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0163
theorem StreamProof.Jump.case_0164 : StreamQ.polarity true (∃ l i j r, ([253,223,255] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([253,223,255] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0164
theorem StreamProof.Jump.case_0165 : StreamQ.polarity true (∃ l i j r, ([254,224,255] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([254,224,255] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0165
theorem StreamProof.Jump.case_0166 : StreamQ.polarity false (∃ l i j r, ([255,253,254] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([255,253,254] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0166
theorem StreamProof.Jump.case_0167 : StreamQ.polarity false (∃ l i j r, ([257,225,64] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([257,225,64] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0167
theorem StreamProof.Jump.case_0168 : StreamQ.polarity false (∃ l i j r, ([26,14,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,14,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0168
theorem StreamProof.Jump.case_0169 : StreamQ.polarity true (∃ l i j r, ([260,228,1,2,259,3,258] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([260,228,1,2,259,3,258] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0169
theorem StreamProof.Jump.case_0170 : StreamQ.polarity true (∃ l i j r, ([266,233,340] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([266,233,340] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0170
theorem StreamProof.Jump.case_0171 : StreamQ.polarity true (∃ l i j r, ([268,235,340] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([268,235,340] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0171
theorem StreamProof.Jump.case_0172 : StreamQ.polarity true (∃ l i j r, ([27,15,26] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([27,15,26] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0172
theorem StreamProof.Jump.case_0173 : StreamQ.polarity true (∃ l i j r, ([275,40,263,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([275,40,263,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0173
theorem StreamProof.Jump.case_0174 : StreamQ.polarity false (∃ l i j r, ([276,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([276,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0174
theorem StreamProof.Jump.case_0175 : StreamQ.polarity true (∃ l i j r, ([277,241,263,263] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([277,241,263,263] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0175
theorem StreamProof.Jump.case_0176 : StreamQ.polarity true (∃ l i j r, ([280,244,299] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([280,244,299] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0176
theorem StreamProof.Jump.case_0177 : StreamQ.polarity false (∃ l i j r, ([281,245,64] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([281,245,64] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0177
theorem StreamProof.Jump.case_0178 : StreamQ.polarity true (∃ l i j r, ([282,1,2,3,4,127,133,138,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([282,1,2,3,4,127,133,138,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0178
theorem StreamProof.Jump.case_0179 : StreamQ.polarity false (∃ l i j r, ([283,112,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([283,112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0179
theorem StreamProof.Jump.case_0180 : StreamQ.polarity false (∃ l i j r, ([284,113,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([284,113,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0180
theorem StreamProof.Jump.case_0181 : StreamQ.polarity true (∃ l i j r, ([289,1,294,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([289,1,294,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0181
theorem StreamProof.Jump.case_0182 : StreamQ.polarity false (∃ l i j r, ([290,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([290,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0182
theorem StreamProof.Jump.case_0183 : StreamQ.polarity true (∃ l i j r, ([291,1,2,24,26,3,2,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([291,1,2,24,26,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0183
theorem StreamProof.Jump.case_0184 : StreamQ.polarity false (∃ l i j r, ([297,254,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([297,254,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0184
theorem StreamProof.Jump.case_0185 : StreamQ.polarity true (∃ l i j r, ([298,1,2,336] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([298,1,2,336] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0185
theorem StreamProof.Jump.case_0186 : StreamQ.polarity false (∃ l i j r, ([300,1,2,3,4,5,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([300,1,2,3,4,5,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0186
theorem StreamProof.Jump.case_0187 : StreamQ.polarity true (∃ l i j r, ([301,258,350] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([301,258,350] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0187
theorem StreamProof.Jump.case_0188 : StreamQ.polarity false (∃ l i j r, ([302,259,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([302,259,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0188
theorem StreamProof.Jump.case_0189 : StreamQ.polarity true (∃ l i j r, ([305,263,350,300,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([305,263,350,300,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0189
theorem StreamProof.Jump.case_0190 : StreamQ.polarity true (∃ l i j r, ([307,265,304] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([307,265,304] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0190
theorem StreamProof.Jump.case_0191 : StreamQ.polarity false (∃ l i j r, ([312,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([312,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0191
theorem StreamProof.Jump.case_0192 : StreamQ.polarity true (∃ l i j r, ([313,272,1,1,31] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([313,272,1,1,31] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0192
theorem StreamProof.Jump.case_0193 : StreamQ.polarity true (∃ l i j r, ([315,273,322,322,311] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([315,273,322,322,311] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0193
theorem StreamProof.Jump.case_0194 : StreamQ.polarity true (∃ l i j r, ([316,271,322,322] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([316,271,322,322] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0194
theorem StreamProof.Jump.case_0195 : StreamQ.polarity true (∃ l i j r, ([317,274,322,322] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([317,274,322,322] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0195
theorem StreamProof.Jump.case_0196 : StreamQ.polarity true (∃ l i j r, ([318,275,319] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([318,275,319] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0196
theorem StreamProof.Jump.case_0197 : StreamQ.polarity true (∃ l i j r, ([319,276,1,318,287,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([319,276,1,318,287,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0197
theorem StreamProof.Jump.case_0198 : StreamQ.polarity false (∃ l i j r, ([325,280,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([325,280,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0198
theorem StreamProof.Jump.case_0199 : StreamQ.polarity true (∃ l i j r, ([326,27,27,40,40,43,45,11,11] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([326,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0199
theorem StreamProof.Jump.case_0200 : StreamQ.polarity true (∃ l i j r, ([327,27,27,40,40,43,45,11,11] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([327,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0200
theorem StreamProof.Jump.case_0201 : StreamQ.polarity true (∃ l i j r, ([332,27,27,40,40,43,45,11,11] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([332,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0201
theorem StreamProof.Jump.case_0202 : StreamQ.polarity true (∃ l i j r, ([334,27,27,40,40,43,45,11,11] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([334,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0202
theorem StreamProof.Jump.case_0203 : StreamQ.polarity true (∃ l i j r, ([338,285,1,5,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([338,285,1,5,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0203
theorem StreamProof.Jump.case_0204 : StreamQ.polarity true (∃ l i j r, ([343,291,8,1965] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([343,291,8,1965] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0204
theorem StreamProof.Jump.case_0205 : StreamQ.polarity true (∃ l i j r, ([346,296,1,2,15,1958,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([346,296,1,2,15,1958,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0205
theorem StreamProof.Jump.case_0206 : StreamQ.polarity true (∃ l i j r, ([348,298,346,347,258,259,346,347] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([348,298,346,347,258,259,346,347] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0206
theorem StreamProof.Jump.case_0207 : StreamQ.polarity true (∃ l i j r, ([351,307,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([351,307,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0207
theorem StreamProof.Jump.case_0208 : StreamQ.polarity true (∃ l i j r, ([352,308,1,2,5,3,3,4,40] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([352,308,1,2,5,3,3,4,40] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0208
theorem StreamProof.Jump.case_0209 : StreamQ.polarity true (∃ l i j r, ([353,48,7,311,312,2,352,354] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([353,48,7,311,312,2,352,354] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0209
theorem StreamProof.Jump.case_0210 : StreamQ.polarity true (∃ l i j r, ([36,30,34,35] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([36,30,34,35] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0210
theorem StreamProof.Jump.case_0211 : StreamQ.polarity true (∃ l i j r, ([38,32,1,2,39,44,3,39,44,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([38,32,1,2,39,44,3,39,44,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0211
theorem StreamProof.Jump.case_0212 : StreamQ.polarity false (∃ l i j r, ([39,33,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([39,33,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0212
theorem StreamProof.Jump.case_0213 : StreamQ.polarity true (∃ l i j r, ([4,1,3,6,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([4,1,3,6,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0213
theorem StreamProof.Jump.case_0214 : StreamQ.polarity true (∃ l i j r, ([40,34,1,39,2,1,39,39,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([40,34,1,39,2,1,39,39,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0214
theorem StreamProof.Jump.case_0215 : StreamQ.polarity true (∃ l i j r, ([41,35,39] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([41,35,39] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0215
theorem StreamProof.Jump.case_0216 : StreamQ.polarity true (∃ l i j r, ([42,36,43,2,39] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([42,36,43,2,39] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0216
theorem StreamProof.Jump.case_0217 : StreamQ.polarity false (∃ l i j r, ([45,39,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([45,39,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0217
theorem StreamProof.Jump.case_0218 : StreamQ.polarity true (∃ l i j r, ([46,40,45] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([46,40,45] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0218
theorem StreamProof.Jump.case_0219 : StreamQ.polarity true (∃ l i j r, ([49,43,54] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([49,43,54] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0219
theorem StreamProof.Jump.case_0220 : StreamQ.polarity false (∃ l i j r, ([5,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0220
theorem StreamProof.Jump.case_0221 : StreamQ.polarity true (∃ l i j r, ([50,44,1,2,39,2,54] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([50,44,1,2,39,2,54] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0221
theorem StreamProof.Jump.case_0222 : StreamQ.polarity false (∃ l i j r, ([52,46,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([52,46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0222
theorem StreamProof.Jump.case_0223 : StreamQ.polarity false (∃ l i j r, ([53,47,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([53,47,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0223
theorem StreamProof.Jump.case_0224 : StreamQ.polarity true (∃ l i j r, ([55,294,54] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([55,294,54] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0224
theorem StreamProof.Jump.case_0225 : StreamQ.polarity false (∃ l i j r, ([58,51,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([58,51,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0225
theorem StreamProof.Jump.case_0226 : StreamQ.polarity false (∃ l i j r, ([59,52,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([59,52,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0226
theorem StreamProof.Jump.case_0227 : StreamQ.polarity true (∃ l i j r, ([60,53,59,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([60,53,59,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0227
theorem StreamProof.Jump.case_0228 : StreamQ.polarity true (∃ l i j r, ([61,54,56] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([61,54,56] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0228
theorem StreamProof.Jump.case_0229 : StreamQ.polarity true (∃ l i j r, ([62,55,51,54] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([62,55,51,54] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0229
theorem StreamProof.Jump.case_0230 : StreamQ.polarity false (∃ l i j r, ([63,56,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([63,56,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0230
theorem StreamProof.Jump.case_0231 : StreamQ.polarity false (∃ l i j r, ([67,61,29,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([67,61,29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0231
theorem StreamProof.Jump.case_0232 : StreamQ.polarity false (∃ l i j r, ([69,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([69,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0232
theorem StreamProof.Jump.case_0233 : StreamQ.polarity true (∃ l i j r, ([70,258,259,260] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([70,258,259,260] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0233
theorem StreamProof.Jump.case_0234 : StreamQ.polarity true (∃ l i j r, ([71,36,240] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([71,36,240] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0234
theorem StreamProof.Jump.case_0235 : StreamQ.polarity true (∃ l i j r, ([72,64,1,33] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([72,64,1,33] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0235
theorem StreamProof.Jump.case_0236 : StreamQ.polarity true (∃ l i j r, ([74,66,76] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([74,66,76] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0236
theorem StreamProof.Jump.case_0237 : StreamQ.polarity true (∃ l i j r, ([75,60,67] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([75,60,67] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0237
theorem StreamProof.Jump.case_0238 : StreamQ.polarity true (∃ l i j r, ([76,4,5,74] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([76,4,5,74] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0238
theorem StreamProof.Jump.case_0239 : StreamQ.polarity true (∃ l i j r, ([77,62,1,2,1,3,20,2,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([77,62,1,2,1,3,20,2,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0239

theorem StreamProof.Jump.case_0240 : StreamQ.polarity true (∃ l i j r, ([79,63,3,4,1,2,1,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([79,63,3,4,1,2,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0240
theorem StreamProof.Jump.case_0241 : StreamQ.polarity false (∃ l i j r, ([8,3,2,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,3,2,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0241
theorem StreamProof.Jump.case_0242 : StreamQ.polarity true (∃ l i j r, ([81,65,1,2,1,3,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([81,65,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0242
theorem StreamProof.Jump.case_0243 : StreamQ.polarity true (∃ l i j r, ([85,31,1,2,1,86] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([85,31,1,2,1,86] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0243
theorem StreamProof.Jump.case_0244 : StreamQ.polarity false (∃ l i j r, ([88,30,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([88,30,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0244
theorem StreamProof.Jump.case_0245 : StreamQ.polarity true (∃ l i j r, ([89,32,82,87] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([89,32,82,87] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0245
theorem StreamProof.Jump.case_0246 : StreamQ.polarity true (∃ l i j r, ([91,71,1,90,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([91,71,1,90,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0246
theorem StreamProof.Jump.case_0247 : StreamQ.polarity true (∃ l i j r, ([92,72,91,1,1,1958] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([92,72,91,1,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0247
theorem StreamProof.Jump.case_0248 : StreamQ.polarity true (∃ l i j r, ([96,76,1,2,1,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([96,76,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0248
theorem StreamProof.Jump.case_0249 : StreamQ.polarity false (∃ l i j r, ([12,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([12,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0249
theorem StreamProof.Jump.case_0250 : StreamQ.polarity false (∃ l i j r, ([13,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([13,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0250
theorem StreamProof.Jump.case_0251 : StreamQ.polarity false (∃ l i j r, ([14,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0251
theorem StreamProof.Jump.case_0252 : StreamQ.polarity false (∃ l i j r, ([15,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([15,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0252
theorem StreamProof.Jump.case_0253 : StreamQ.polarity false (∃ l i j r, ([16,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([16,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0253
theorem StreamProof.Jump.case_0254 : StreamQ.polarity false (∃ l i j r, ([18,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([18,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0254
theorem StreamProof.Jump.case_0255 : StreamQ.polarity false (∃ l i j r, ([19,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([19,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0255
theorem StreamProof.Jump.case_0256 : StreamQ.polarity false (∃ l i j r, ([2,1,2,3,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([2,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0256
theorem StreamProof.Jump.case_0257 : StreamQ.polarity false (∃ l i j r, ([20,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([20,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0257
theorem StreamProof.Jump.case_0258 : StreamQ.polarity false (∃ l i j r, ([21,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([21,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0258
theorem StreamProof.Jump.case_0259 : StreamQ.polarity false (∃ l i j r, ([22,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([22,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0259
theorem StreamProof.Jump.case_0260 : StreamQ.polarity false (∃ l i j r, ([23,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([23,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0260
theorem StreamProof.Jump.case_0261 : StreamQ.polarity false (∃ l i j r, ([24,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([24,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0261
theorem StreamProof.Jump.case_0262 : StreamQ.polarity false (∃ l i j r, ([25,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([25,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0262
theorem StreamProof.Jump.case_0263 : StreamQ.polarity false (∃ l i j r, ([26,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0263
theorem StreamProof.Jump.case_0264 : StreamQ.polarity false (∃ l i j r, ([27,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([27,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0264
theorem StreamProof.Jump.case_0265 : StreamQ.polarity false (∃ l i j r, ([28,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([28,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0265
theorem StreamProof.Jump.case_0266 : StreamQ.polarity false (∃ l i j r, ([29,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0266
theorem StreamProof.Jump.case_0267 : StreamQ.polarity false (∃ l i j r, ([3,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0267
theorem StreamProof.Jump.case_0268 : StreamQ.polarity false (∃ l i j r, ([30,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([30,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0268
theorem StreamProof.Jump.case_0269 : StreamQ.polarity false (∃ l i j r, ([31,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([31,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0269
theorem StreamProof.Jump.case_0270 : StreamQ.polarity false (∃ l i j r, ([32,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([32,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0270
theorem StreamProof.Jump.case_0271 : StreamQ.polarity false (∃ l i j r, ([33,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([33,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0271
theorem StreamProof.Jump.case_0272 : StreamQ.polarity false (∃ l i j r, ([35,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([35,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0272
theorem StreamProof.Jump.case_0273 : StreamQ.polarity false (∃ l i j r, ([36,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([36,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0273
theorem StreamProof.Jump.case_0274 : StreamQ.polarity false (∃ l i j r, ([37,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([37,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0274
theorem StreamProof.Jump.case_0275 : StreamQ.polarity false (∃ l i j r, ([39,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([39,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0275
theorem StreamProof.Jump.case_0276 : StreamQ.polarity false (∃ l i j r, ([4,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([4,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0276
theorem StreamProof.Jump.case_0277 : StreamQ.polarity false (∃ l i j r, ([42,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([42,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0277
theorem StreamProof.Jump.case_0278 : StreamQ.polarity false (∃ l i j r, ([43,1,2,3,4,5,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([43,1,2,3,4,5,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0278
theorem StreamProof.Jump.case_0279 : StreamQ.polarity true (∃ l i j r, ([44,1,2,51,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([44,1,2,51,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0279
theorem StreamProof.Jump.case_0280 : StreamQ.polarity false (∃ l i j r, ([45,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([45,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0280
theorem StreamProof.Jump.case_0281 : StreamQ.polarity false (∃ l i j r, ([47,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([47,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0281
theorem StreamProof.Jump.case_0282 : StreamQ.polarity false (∃ l i j r, ([48,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([48,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0282
theorem StreamProof.Jump.case_0283 : StreamQ.polarity false (∃ l i j r, ([49,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([49,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0283
theorem StreamProof.Jump.case_0284 : StreamQ.polarity false (∃ l i j r, ([5,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([5,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0284
theorem StreamProof.Jump.case_0285 : StreamQ.polarity false (∃ l i j r, ([50,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([50,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0285
theorem StreamProof.Jump.case_0286 : StreamQ.polarity false (∃ l i j r, ([51,1,2,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([51,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0286
theorem StreamProof.Jump.case_0287 : StreamQ.polarity false (∃ l i j r, ([52,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([52,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0287
theorem StreamProof.Jump.case_0288 : StreamQ.polarity false (∃ l i j r, ([53,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([53,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0288
theorem StreamProof.Jump.case_0289 : StreamQ.polarity false (∃ l i j r, ([54,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([54,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0289
theorem StreamProof.Jump.case_0290 : StreamQ.polarity false (∃ l i j r, ([58,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([58,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0290
theorem StreamProof.Jump.case_0291 : StreamQ.polarity false (∃ l i j r, ([59,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([59,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0291
theorem StreamProof.Jump.case_0292 : StreamQ.polarity false (∃ l i j r, ([6,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([6,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0292
theorem StreamProof.Jump.case_0293 : StreamQ.polarity false (∃ l i j r, ([61,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([61,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0293
theorem StreamProof.Jump.case_0294 : StreamQ.polarity true (∃ l i j r, ([62,1,2,3,3,51] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([62,1,2,3,3,51] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0294
theorem StreamProof.Jump.case_0295 : StreamQ.polarity true (∃ l i j r, ([63,1,2,3,17,56,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([63,1,2,3,17,56,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0295
theorem StreamProof.Jump.case_0296 : StreamQ.polarity false (∃ l i j r, ([64,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([64,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0296
theorem StreamProof.Jump.case_0297 : StreamQ.polarity false (∃ l i j r, ([65,1,2,3,4,5,6,7,8,9] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([65,1,2,3,4,5,6,7,8,9] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0297
theorem StreamProof.Jump.case_0298 : StreamQ.polarity false (∃ l i j r, ([66,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([66,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0298
theorem StreamProof.Jump.case_0299 : StreamQ.polarity false (∃ l i j r, ([67,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([67,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0299
theorem StreamProof.Jump.case_0300 : StreamQ.polarity false (∃ l i j r, ([68,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([68,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0300
theorem StreamProof.Jump.case_0301 : StreamQ.polarity false (∃ l i j r, ([69,1,2,3,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([69,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0301
theorem StreamProof.Jump.case_0302 : StreamQ.polarity false (∃ l i j r, ([7,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([7,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0302
theorem StreamProof.Jump.case_0303 : StreamQ.polarity false (∃ l i j r, ([70,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([70,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0303
theorem StreamProof.Jump.case_0304 : StreamQ.polarity false (∃ l i j r, ([71,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([71,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0304
theorem StreamProof.Jump.case_0305 : StreamQ.polarity false (∃ l i j r, ([72,1,2,3,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([72,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0305
theorem StreamProof.Jump.case_0306 : StreamQ.polarity false (∃ l i j r, ([75,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([75,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0306
theorem StreamProof.Jump.case_0307 : StreamQ.polarity false (∃ l i j r, ([76,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([76,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0307
theorem StreamProof.Jump.case_0308 : StreamQ.polarity false (∃ l i j r, ([77,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([77,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0308
theorem StreamProof.Jump.case_0309 : StreamQ.polarity false (∃ l i j r, ([8,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0309
theorem StreamProof.Jump.case_0310 : StreamQ.polarity false (∃ l i j r, ([80,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([80,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0310
theorem StreamProof.Jump.case_0311 : StreamQ.polarity false (∃ l i j r, ([83,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([83,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0311
theorem StreamProof.Jump.case_0312 : StreamQ.polarity false (∃ l i j r, ([84,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([84,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0312
theorem StreamProof.Jump.case_0313 : StreamQ.polarity false (∃ l i j r, ([85,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([85,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0313
theorem StreamProof.Jump.case_0314 : StreamQ.polarity false (∃ l i j r, ([86,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([86,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0314
theorem StreamProof.Jump.case_0315 : StreamQ.polarity false (∃ l i j r, ([9,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([9,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0315
theorem StreamProof.Jump.case_0316 : StreamQ.polarity false (∃ l i j r, ([90,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([90,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0316
theorem StreamProof.Jump.case_0317 : StreamQ.polarity false (∃ l i j r, ([91,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([91,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0317
theorem StreamProof.Jump.case_0318 : StreamQ.polarity false (∃ l i j r, ([92,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([92,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0318
theorem StreamProof.Jump.case_0319 : StreamQ.polarity true (∃ l i j r, ([93,7,2,5,43] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([93,7,2,5,43] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0319

theorem StreamProof.Jump.case_0320 : StreamQ.polarity true (∃ l i j r, ([94,1,1,2026,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([94,1,1,2026,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0320
theorem StreamProof.Jump.case_0321 : StreamQ.polarity false (∃ l i j r, ([96,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([96,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0321
theorem StreamProof.Jump.case_0322 : StreamQ.polarity true (∃ l i j r, ([100,1,2,1,14,180,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([100,1,2,1,14,180,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0322
theorem StreamProof.Jump.case_0323 : StreamQ.polarity false (∃ l i j r, ([101,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([101,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0323
theorem StreamProof.Jump.case_0324 : StreamQ.polarity false (∃ l i j r, ([102,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([102,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0324
theorem StreamProof.Jump.case_0325 : StreamQ.polarity true (∃ l i j r, ([103,1,2,1,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([103,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0325
theorem StreamProof.Jump.case_0326 : StreamQ.polarity true (∃ l i j r, ([105,1,18,2,30,80] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([105,1,18,2,30,80] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0326
theorem StreamProof.Jump.case_0327 : StreamQ.polarity true (∃ l i j r, ([106,1,12,2,1,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([106,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0327
theorem StreamProof.Jump.case_0328 : StreamQ.polarity true (∃ l i j r, ([108,1,2,109,90,3,190,90,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([108,1,2,109,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0328
theorem StreamProof.Jump.case_0329 : StreamQ.polarity true (∃ l i j r, ([109,1,2,30] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([109,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0329
theorem StreamProof.Jump.case_0330 : StreamQ.polarity true (∃ l i j r, ([110,1,14,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([110,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0330
theorem StreamProof.Jump.case_0331 : StreamQ.polarity false (∃ l i j r, ([111,1,2,3,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([111,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0331
theorem StreamProof.Jump.case_0332 : StreamQ.polarity false (∃ l i j r, ([112,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0332
theorem StreamProof.Jump.case_0333 : StreamQ.polarity false (∃ l i j r, ([114,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([114,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0333
theorem StreamProof.Jump.case_0334 : StreamQ.polarity false (∃ l i j r, ([116,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([116,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0334
theorem StreamProof.Jump.case_0335 : StreamQ.polarity false (∃ l i j r, ([118,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([118,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0335
theorem StreamProof.Jump.case_0336 : StreamQ.polarity false (∃ l i j r, ([12,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([12,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0336
theorem StreamProof.Jump.case_0337 : StreamQ.polarity false (∃ l i j r, ([121,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([121,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0337
theorem StreamProof.Jump.case_0338 : StreamQ.polarity true (∃ l i j r, ([122,1,2,20,30,3,1,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([122,1,2,20,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0338
theorem StreamProof.Jump.case_0339 : StreamQ.polarity false (∃ l i j r, ([127,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0339
theorem StreamProof.Jump.case_0340 : StreamQ.polarity true (∃ l i j r, ([128,1,2,3,3,30] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([128,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0340
theorem StreamProof.Jump.case_0341 : StreamQ.polarity false (∃ l i j r, ([130,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([130,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0341
theorem StreamProof.Jump.case_0342 : StreamQ.polarity false (∃ l i j r, ([131,1,2,3,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([131,1,2,3,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0342
theorem StreamProof.Jump.case_0343 : StreamQ.polarity false (∃ l i j r, ([132,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([132,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0343
theorem StreamProof.Jump.case_0344 : StreamQ.polarity false (∃ l i j r, ([133,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([133,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0344
theorem StreamProof.Jump.case_0345 : StreamQ.polarity false (∃ l i j r, ([136,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([136,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0345
theorem StreamProof.Jump.case_0346 : StreamQ.polarity false (∃ l i j r, ([140,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([140,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0346
theorem StreamProof.Jump.case_0347 : StreamQ.polarity false (∃ l i j r, ([141,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([141,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0347
theorem StreamProof.Jump.case_0348 : StreamQ.polarity true (∃ l i j r, ([143,1,2,1,1,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([143,1,2,1,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0348
theorem StreamProof.Jump.case_0349 : StreamQ.polarity true (∃ l i j r, ([144,1,2,142,143] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([144,1,2,142,143] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0349
theorem StreamProof.Jump.case_0350 : StreamQ.polarity false (∃ l i j r, ([145,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([145,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0350
theorem StreamProof.Jump.case_0351 : StreamQ.polarity true (∃ l i j r, ([147,1,44,2,4,146,2,44,2,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([147,1,44,2,4,146,2,44,2,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0351
theorem StreamProof.Jump.case_0352 : StreamQ.polarity false (∃ l i j r, ([15,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([15,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0352
theorem StreamProof.Jump.case_0353 : StreamQ.polarity false (∃ l i j r, ([151,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([151,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0353
theorem StreamProof.Jump.case_0354 : StreamQ.polarity false (∃ l i j r, ([152,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([152,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0354
theorem StreamProof.Jump.case_0355 : StreamQ.polarity false (∃ l i j r, ([154,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([154,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0355
theorem StreamProof.Jump.case_0356 : StreamQ.polarity true (∃ l i j r, ([158,1,47,1,2,1,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([158,1,47,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0356
theorem StreamProof.Jump.case_0357 : StreamQ.polarity true (∃ l i j r, ([159,1,2,90,3,139] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([159,1,2,90,3,139] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0357
theorem StreamProof.Jump.case_0358 : StreamQ.polarity false (∃ l i j r, ([16,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([16,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0358
theorem StreamProof.Jump.case_0359 : StreamQ.polarity false (∃ l i j r, ([162,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([162,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0359
theorem StreamProof.Jump.case_0360 : StreamQ.polarity true (∃ l i j r, ([163,76,221,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([163,76,221,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0360
theorem StreamProof.Jump.case_0361 : StreamQ.polarity false (∃ l i j r, ([165,1,2,3,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([165,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0361
theorem StreamProof.Jump.case_0362 : StreamQ.polarity false (∃ l i j r, ([168,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([168,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0362
theorem StreamProof.Jump.case_0363 : StreamQ.polarity true (∃ l i j r, ([169,1,167,6,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([169,1,167,6,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0363
theorem StreamProof.Jump.case_0364 : StreamQ.polarity false (∃ l i j r, ([170,167,168,169] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([170,167,168,169] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0364
theorem StreamProof.Jump.case_0365 : StreamQ.polarity false (∃ l i j r, ([172,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([172,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0365
theorem StreamProof.Jump.case_0366 : StreamQ.polarity false (∃ l i j r, ([174,1,2,3,4,5,6,7,8,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([174,1,2,3,4,5,6,7,8,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0366
theorem StreamProof.Jump.case_0367 : StreamQ.polarity true (∃ l i j r, ([175,1,174,4,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([175,1,174,4,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0367
theorem StreamProof.Jump.case_0368 : StreamQ.polarity true (∃ l i j r, ([176,1,12,70,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([176,1,12,70,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0368
theorem StreamProof.Jump.case_0369 : StreamQ.polarity false (∃ l i j r, ([177,1,2,3,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([177,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0369
theorem StreamProof.Jump.case_0370 : StreamQ.polarity true (∃ l i j r, ([179,1,2,3,5,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([179,1,2,3,5,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0370
theorem StreamProof.Jump.case_0371 : StreamQ.polarity false (∃ l i j r, ([181,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([181,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0371
theorem StreamProof.Jump.case_0372 : StreamQ.polarity false (∃ l i j r, ([182,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([182,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0372
theorem StreamProof.Jump.case_0373 : StreamQ.polarity false (∃ l i j r, ([184,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([184,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0373
theorem StreamProof.Jump.case_0374 : StreamQ.polarity false (∃ l i j r, ([185,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([185,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0374
theorem StreamProof.Jump.case_0375 : StreamQ.polarity false (∃ l i j r, ([186,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([186,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0375
theorem StreamProof.Jump.case_0376 : StreamQ.polarity false (∃ l i j r, ([187,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([187,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0376
theorem StreamProof.Jump.case_0377 : StreamQ.polarity false (∃ l i j r, ([190,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([190,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0377
theorem StreamProof.Jump.case_0378 : StreamQ.polarity true (∃ l i j r, ([193,1,2,3,4,5,60,6,59,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([193,1,2,3,4,5,60,6,59,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0378
theorem StreamProof.Jump.case_0379 : StreamQ.polarity false (∃ l i j r, ([194,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([194,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0379
theorem StreamProof.Jump.case_0380 : StreamQ.polarity true (∃ l i j r, ([195,1,2,3,1,4,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([195,1,2,3,1,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0380
theorem StreamProof.Jump.case_0381 : StreamQ.polarity false (∃ l i j r, ([197,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([197,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0381
theorem StreamProof.Jump.case_0382 : StreamQ.polarity false (∃ l i j r, ([199,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([199,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0382
theorem StreamProof.Jump.case_0383 : StreamQ.polarity false (∃ l i j r, ([200,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([200,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0383
theorem StreamProof.Jump.case_0384 : StreamQ.polarity true (∃ l i j r, ([201,1,2,3,2,4,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([201,1,2,3,2,4,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0384
theorem StreamProof.Jump.case_0385 : StreamQ.polarity false (∃ l i j r, ([202,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([202,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0385
theorem StreamProof.Jump.case_0386 : StreamQ.polarity false (∃ l i j r, ([203,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([203,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0386
theorem StreamProof.Jump.case_0387 : StreamQ.polarity false (∃ l i j r, ([205,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([205,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0387
theorem StreamProof.Jump.case_0388 : StreamQ.polarity true (∃ l i j r, ([207,1,2,3,4,2,5,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([207,1,2,3,4,2,5,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0388
theorem StreamProof.Jump.case_0389 : StreamQ.polarity false (∃ l i j r, ([209,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([209,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0389
theorem StreamProof.Jump.case_0390 : StreamQ.polarity false (∃ l i j r, ([21,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([21,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0390
theorem StreamProof.Jump.case_0391 : StreamQ.polarity true (∃ l i j r, ([217,1,2,1,3,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([217,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0391
theorem StreamProof.Jump.case_0392 : StreamQ.polarity false (∃ l i j r, ([221,1,1,1,1,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([221,1,1,1,1,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0392
theorem StreamProof.Jump.case_0393 : StreamQ.polarity false (∃ l i j r, ([224,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([224,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0393
theorem StreamProof.Jump.case_0394 : StreamQ.polarity false (∃ l i j r, ([231,1,2,3,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([231,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0394
theorem StreamProof.Jump.case_0395 : StreamQ.polarity true (∃ l i j r, ([242,7,243,6] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([242,7,243,6] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0395
theorem StreamProof.Jump.case_0396 : StreamQ.polarity false (∃ l i j r, ([26,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([26,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0396
theorem StreamProof.Jump.case_0397 : StreamQ.polarity false (∃ l i j r, ([27,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([27,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0397
theorem StreamProof.Jump.case_0398 : StreamQ.polarity true (∃ l i j r, ([28,1,12,35,18,2,3,18] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([28,1,12,35,18,2,3,18] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0398
theorem StreamProof.Jump.case_0399 : StreamQ.polarity false (∃ l i j r, ([29,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([29,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0399

theorem StreamProof.Jump.case_0400 : StreamQ.polarity false (∃ l i j r, ([3,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0400
theorem StreamProof.Jump.case_0401 : StreamQ.polarity false (∃ l i j r, ([31,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0401
theorem StreamProof.Jump.case_0402 : StreamQ.polarity false (∃ l i j r, ([32,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0402
theorem StreamProof.Jump.case_0403 : StreamQ.polarity false (∃ l i j r, ([33,1,2,3,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0403
theorem StreamProof.Jump.case_0404 : StreamQ.polarity true (∃ l i j r, ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0404
theorem StreamProof.Jump.case_0405 : StreamQ.polarity false (∃ l i j r, ([36,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0405
theorem StreamProof.Jump.case_0406 : StreamQ.polarity false (∃ l i j r, ([39,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0406
theorem StreamProof.Jump.case_0407 : StreamQ.polarity false (∃ l i j r, ([40,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0407
theorem StreamProof.Jump.case_0408 : StreamQ.polarity false (∃ l i j r, ([41,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0408
theorem StreamProof.Jump.case_0409 : StreamQ.polarity true (∃ l i j r, ([42,1,2,3,4,5,6,76,1,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0409
theorem StreamProof.Jump.case_0410 : StreamQ.polarity true (∃ l i j r, ([43,44,104,156] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0410
theorem StreamProof.Jump.case_0411 : StreamQ.polarity true (∃ l i j r, ([45,1,74,75,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0411
theorem StreamProof.Jump.case_0412 : StreamQ.polarity true (∃ l i j r, ([46,1,350,400,18,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0412
theorem StreamProof.Jump.case_0413 : StreamQ.polarity true (∃ l i j r, ([47,1,12,2,1,3,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0413
theorem StreamProof.Jump.case_0414 : StreamQ.polarity true (∃ l i j r, ([49,1,2,50,90,3,190,90,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0414
theorem StreamProof.Jump.case_0415 : StreamQ.polarity true (∃ l i j r, ([50,1,2,30] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0415
theorem StreamProof.Jump.case_0416 : StreamQ.polarity true (∃ l i j r, ([51,1,14,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0416
theorem StreamProof.Jump.case_0417 : StreamQ.polarity false (∃ l i j r, ([52,1,2,3,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0417
theorem StreamProof.Jump.case_0418 : StreamQ.polarity false (∃ l i j r, ([55,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0418
theorem StreamProof.Jump.case_0419 : StreamQ.polarity false (∃ l i j r, ([57,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0419
theorem StreamProof.Jump.case_0420 : StreamQ.polarity true (∃ l i j r, ([6,1,2,3,4,2,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0420
theorem StreamProof.Jump.case_0421 : StreamQ.polarity true (∃ l i j r, ([60,1,2,61,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0421
theorem StreamProof.Jump.case_0422 : StreamQ.polarity true (∃ l i j r, ([61,1,3,2,30,3,2,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0422
theorem StreamProof.Jump.case_0423 : StreamQ.polarity false (∃ l i j r, ([62,1,2,3,4,5,6,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0423
theorem StreamProof.Jump.case_0424 : StreamQ.polarity false (∃ l i j r, ([63,1,2,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0424
theorem StreamProof.Jump.case_0425 : StreamQ.polarity true (∃ l i j r, ([64,1,2,3,4,5,3,6,7] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0425
theorem StreamProof.Jump.case_0426 : StreamQ.polarity true (∃ l i j r, ([65,1,2,1,2,76] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0426
theorem StreamProof.Jump.case_0427 : StreamQ.polarity false (∃ l i j r, ([66,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0427
theorem StreamProof.Jump.case_0428 : StreamQ.polarity true (∃ l i j r, ([68,4,76,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0428
theorem StreamProof.Jump.case_0429 : StreamQ.polarity true (∃ l i j r, ([7,1,2,3,36] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0429
theorem StreamProof.Jump.case_0430 : StreamQ.polarity true (∃ l i j r, ([70,1,2,75] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0430
theorem StreamProof.Jump.case_0431 : StreamQ.polarity false (∃ l i j r, ([72,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0431
theorem StreamProof.Jump.case_0432 : StreamQ.polarity true (∃ l i j r, ([73,1,2,214,3,76,3,2,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0432
theorem StreamProof.Jump.case_0433 : StreamQ.polarity true (∃ l i j r, ([75,1,74,76,2,65] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0433
theorem StreamProof.Jump.case_0434 : StreamQ.polarity false (∃ l i j r, ([78,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0434
theorem StreamProof.Jump.case_0435 : StreamQ.polarity true (∃ l i j r, ([8,1,2,3,2,36,1,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0435
theorem StreamProof.Jump.case_0436 : StreamQ.polarity true (∃ l i j r, ([80,1,2,30,3,1,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0436
theorem StreamProof.Jump.case_0437 : StreamQ.polarity true (∃ l i j r, ([84,1,2,24155,6,2002] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([84,1,2,24155,6,2002] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0437
theorem StreamProof.Jump.case_0438 : StreamQ.polarity false (∃ l i j r, ([85,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0438
theorem StreamProof.Jump.case_0439 : StreamQ.polarity true (∃ l i j r, ([86,1,2,3,3,30] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0439
theorem StreamProof.Jump.case_0440 : StreamQ.polarity false (∃ l i j r, ([88,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0440
theorem StreamProof.Jump.case_0441 : StreamQ.polarity false (∃ l i j r, ([89,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0441
theorem StreamProof.Jump.case_0442 : StreamQ.polarity true (∃ l i j r, ([9,1,2,3,4,3,5,3] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0442
theorem StreamProof.Jump.case_0443 : StreamQ.polarity true (∃ l i j r, ([90,1,2,3,2,4] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0443
theorem StreamProof.Jump.case_0444 : StreamQ.polarity false (∃ l i j r, ([91,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0444
theorem StreamProof.Jump.case_0445 : StreamQ.polarity false (∃ l i j r, ([93,1,2,1] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0445
theorem StreamProof.Jump.case_0446 : StreamQ.polarity false (∃ l i j r, ([96,1,2] : List Int) = l ++ i :: j :: r ∧ ∃ z, i < z ∧ z < j) :=
  StreamQ.certify (Juris.jump_spec ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Jump.case_0446
