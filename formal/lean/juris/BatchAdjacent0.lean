import Queue

theorem StreamProof.Adjacent.case_0000 : StreamQ.polarity true (∃ l i j r, ([11,11,10] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([11,11,10] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0000
theorem StreamProof.Adjacent.case_0001 : StreamQ.polarity true (∃ l i j r, ([13,13,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([13,13,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0001
theorem StreamProof.Adjacent.case_0002 : StreamQ.polarity true (∃ l i j r, ([3,3,1,2,3,4,5,6,7,8] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([3,3,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0002
theorem StreamProof.Adjacent.case_0003 : StreamQ.polarity true (∃ l i j r, ([8,8,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([8,8,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0003
theorem StreamProof.Adjacent.case_0004 : StreamQ.polarity true (∃ l i j r, ([8,8,7] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([8,8,7] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0004
theorem StreamProof.Adjacent.case_0005 : StreamQ.polarity true (∃ l i j r, ([17,17,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([17,17,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0005
theorem StreamProof.Adjacent.case_0006 : StreamQ.polarity true (∃ l i j r, ([18,18,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([18,18,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0006
theorem StreamProof.Adjacent.case_0007 : StreamQ.polarity true (∃ l i j r, ([19,19,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([19,19,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0007
theorem StreamProof.Adjacent.case_0008 : StreamQ.polarity true (∃ l i j r, ([2,2,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([2,2,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0008
theorem StreamProof.Adjacent.case_0009 : StreamQ.polarity true (∃ l i j r, ([3,3,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([3,3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0009
theorem StreamProof.Adjacent.case_0010 : StreamQ.polarity true (∃ l i j r, ([5,5,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([5,5,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0010
theorem StreamProof.Adjacent.case_0011 : StreamQ.polarity true (∃ l i j r, ([3,3,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([3,3,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0011
theorem StreamProof.Adjacent.case_0012 : StreamQ.polarity true (∃ l i j r, ([11,11,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([11,11,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0012
theorem StreamProof.Adjacent.case_0013 : StreamQ.polarity true (∃ l i j r, ([5,5,1,2,3,4,5,6,7] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([5,5,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0013
theorem StreamProof.Adjacent.case_0014 : StreamQ.polarity true (∃ l i j r, ([4,4,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([4,4,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0014
theorem StreamProof.Adjacent.case_0015 : StreamQ.polarity false (∃ l i j r, ([1,1,1987] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([1,1,1987] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0015
theorem StreamProof.Adjacent.case_0016 : StreamQ.polarity true (∃ l i j r, ([14,14,3,4,15] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([14,14,3,4,15] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0016
theorem StreamProof.Adjacent.case_0017 : StreamQ.polarity true (∃ l i j r, ([16,16,3,25,1986] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([16,16,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0017
theorem StreamProof.Adjacent.case_0018 : StreamQ.polarity true (∃ l i j r, ([19,19,3,25,1986] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([19,19,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0018
theorem StreamProof.Adjacent.case_0019 : StreamQ.polarity false (∃ l i j r, ([2,2,30,1992,1992] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([2,2,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0019
theorem StreamProof.Adjacent.case_0020 : StreamQ.polarity true (∃ l i j r, ([23,23,2,11] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([23,23,2,11] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0020
theorem StreamProof.Adjacent.case_0021 : StreamQ.polarity false (∃ l i j r, ([25,25,1991] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([25,25,1991] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0021
theorem StreamProof.Adjacent.case_0022 : StreamQ.polarity true (∃ l i j r, ([26,26,3,25,1986] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([26,26,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0022
theorem StreamProof.Adjacent.case_0023 : StreamQ.polarity true (∃ l i j r, ([5,5,7,1986,30,1992,1992] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([5,5,7,1986,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0023
theorem StreamProof.Adjacent.case_0024 : StreamQ.polarity true (∃ l i j r, ([7,7,2,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([7,7,2,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0024
theorem StreamProof.Adjacent.case_0025 : StreamQ.polarity true (∃ l i j r, ([12,12,1,2,3,17,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([12,12,1,2,3,17,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0025
theorem StreamProof.Adjacent.case_0026 : StreamQ.polarity true (∃ l i j r, ([14,14,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([14,14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0026
theorem StreamProof.Adjacent.case_0027 : StreamQ.polarity true (∃ l i j r, ([3,3,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([3,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0027
theorem StreamProof.Adjacent.case_0028 : StreamQ.polarity true (∃ l i j r, ([1,1,1,2,3,17,1973,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([1,1,1,2,3,17,1973,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0028
theorem StreamProof.Adjacent.case_0029 : StreamQ.polarity true (∃ l i j r, ([2,2,3,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([2,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0029
theorem StreamProof.Adjacent.case_0030 : StreamQ.polarity true (∃ l i j r, ([16,16,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([16,16,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0030
theorem StreamProof.Adjacent.case_0031 : StreamQ.polarity true (∃ l i j r, ([23,23,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([23,23,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0031
theorem StreamProof.Adjacent.case_0032 : StreamQ.polarity true (∃ l i j r, ([26,26,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([26,26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0032
theorem StreamProof.Adjacent.case_0033 : StreamQ.polarity true (∃ l i j r, ([5,5,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0033
theorem StreamProof.Adjacent.case_0034 : StreamQ.polarity true (∃ l i j r, ([10,10,2,26,4,25] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([10,10,2,26,4,25] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0034
theorem StreamProof.Adjacent.case_0035 : StreamQ.polarity true (∃ l i j r, ([15,15,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([15,15,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0035
theorem StreamProof.Adjacent.case_0036 : StreamQ.polarity false (∃ l i j r, ([2,2,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([2,2,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0036
theorem StreamProof.Adjacent.case_0037 : StreamQ.polarity true (∃ l i j r, ([4,4,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([4,4,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0037
theorem StreamProof.Adjacent.case_0038 : StreamQ.polarity true (∃ l i j r, ([7,7,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([7,7,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0038
theorem StreamProof.Adjacent.case_0039 : StreamQ.polarity true (∃ l i j r, ([8,8,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([8,8,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0039
theorem StreamProof.Adjacent.case_0040 : StreamQ.polarity true (∃ l i j r, ([104,1,1958] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([104,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0040
theorem StreamProof.Adjacent.case_0041 : StreamQ.polarity true (∃ l i j r, ([105,1,1958,30,25,1957,1,1958] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([105,1,1958,30,25,1957,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0041
theorem StreamProof.Adjacent.case_0042 : StreamQ.polarity true (∃ l i j r, ([106,1,1958] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([106,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0042
theorem StreamProof.Adjacent.case_0043 : StreamQ.polarity true (∃ l i j r, ([11,7,8,10] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([11,7,8,10] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0043
theorem StreamProof.Adjacent.case_0044 : StreamQ.polarity true (∃ l i j r, ([134,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([134,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0044
theorem StreamProof.Adjacent.case_0045 : StreamQ.polarity true (∃ l i j r, ([144,12,83] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([144,12,83] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0045
theorem StreamProof.Adjacent.case_0046 : StreamQ.polarity true (∃ l i j r, ([17,1,18,23,48,2,1,3,1,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([17,1,18,23,48,2,1,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0046
theorem StreamProof.Adjacent.case_0047 : StreamQ.polarity true (∃ l i j r, ([172,1,2,3,4,314] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([172,1,2,3,4,314] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0047
theorem StreamProof.Adjacent.case_0048 : StreamQ.polarity true (∃ l i j r, ([174,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([174,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0048
theorem StreamProof.Adjacent.case_0049 : StreamQ.polarity true (∃ l i j r, ([176,1,2,3,322,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([176,1,2,3,322,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0049
theorem StreamProof.Adjacent.case_0050 : StreamQ.polarity true (∃ l i j r, ([194,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([194,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0050
theorem StreamProof.Adjacent.case_0051 : StreamQ.polarity true (∃ l i j r, ([198,2,22,1972] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([198,2,22,1972] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0051
theorem StreamProof.Adjacent.case_0052 : StreamQ.polarity true (∃ l i j r, ([20,19,17] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([20,19,17] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0052
theorem StreamProof.Adjacent.case_0053 : StreamQ.polarity true (∃ l i j r, ([206,48,2,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([206,48,2,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0053
theorem StreamProof.Adjacent.case_0054 : StreamQ.polarity true (∃ l i j r, ([21,17,17] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([21,17,17] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0054
theorem StreamProof.Adjacent.case_0055 : StreamQ.polarity true (∃ l i j r, ([22,1,18,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([22,1,18,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0055
theorem StreamProof.Adjacent.case_0056 : StreamQ.polarity true (∃ l i j r, ([24,1,2,3,12,13,12,13,13,12] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([24,1,2,3,12,13,12,13,13,12] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0056
theorem StreamProof.Adjacent.case_0057 : StreamQ.polarity true (∃ l i j r, ([25,1,16,1,2,2,1,17,23,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([25,1,16,1,2,2,1,17,23,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0057
theorem StreamProof.Adjacent.case_0058 : StreamQ.polarity true (∃ l i j r, ([26,1,24,25,2,24] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([26,1,24,25,2,24] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0058
theorem StreamProof.Adjacent.case_0059 : StreamQ.polarity false (∃ l i j r, ([29,103,104] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([29,103,104] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0059
theorem StreamProof.Adjacent.case_0060 : StreamQ.polarity false (∃ l i j r, ([38,258,259] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([38,258,259] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0060
theorem StreamProof.Adjacent.case_0061 : StreamQ.polarity true (∃ l i j r, ([39,33,36,37] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([39,33,36,37] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0061
theorem StreamProof.Adjacent.case_0062 : StreamQ.polarity true (∃ l i j r, ([4,1,2,134] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([4,1,2,134] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0062
theorem StreamProof.Adjacent.case_0063 : StreamQ.polarity true (∃ l i j r, ([46,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0063
theorem StreamProof.Adjacent.case_0064 : StreamQ.polarity true (∃ l i j r, ([52,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([52,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0064
theorem StreamProof.Adjacent.case_0065 : StreamQ.polarity true (∃ l i j r, ([57,1,8,2,58,62,63] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([57,1,8,2,58,62,63] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0065
theorem StreamProof.Adjacent.case_0066 : StreamQ.polarity true (∃ l i j r, ([58,43,44] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([58,43,44] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0066
theorem StreamProof.Adjacent.case_0067 : StreamQ.polarity true (∃ l i j r, ([60,10,68,69] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([60,10,68,69] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0067
theorem StreamProof.Adjacent.case_0068 : StreamQ.polarity true (∃ l i j r, ([62,1,60,59,2,7,3,89,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([62,1,60,59,2,7,3,89,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0068
theorem StreamProof.Adjacent.case_0069 : StreamQ.polarity true (∃ l i j r, ([75,7,8] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([75,7,8] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0069
theorem StreamProof.Adjacent.case_0070 : StreamQ.polarity true (∃ l i j r, ([76,1,1958] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([76,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0070
theorem StreamProof.Adjacent.case_0071 : StreamQ.polarity true (∃ l i j r, ([78,77,77] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([78,77,77] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0071
theorem StreamProof.Adjacent.case_0072 : StreamQ.polarity true (∃ l i j r, ([8,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([8,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0072
theorem StreamProof.Adjacent.case_0073 : StreamQ.polarity true (∃ l i j r, ([82,79,258,259] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([82,79,258,259] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0073
theorem StreamProof.Adjacent.case_0074 : StreamQ.polarity true (∃ l i j r, ([83,1,2,1,164,157,1,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([83,1,2,1,164,157,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0074
theorem StreamProof.Adjacent.case_0075 : StreamQ.polarity true (∃ l i j r, ([89,1,2,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([89,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0075
theorem StreamProof.Adjacent.case_0076 : StreamQ.polarity true (∃ l i j r, ([9,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([9,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0076
theorem StreamProof.Adjacent.case_0077 : StreamQ.polarity false (∃ l i j r, ([1,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([1,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0077
theorem StreamProof.Adjacent.case_0078 : StreamQ.polarity true (∃ l i j r, ([100,80,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([100,80,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0078
theorem StreamProof.Adjacent.case_0079 : StreamQ.polarity true (∃ l i j r, ([101,81,1,2,3,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([101,81,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0079
