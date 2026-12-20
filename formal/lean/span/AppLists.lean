import Queue

theorem StreamProof.Lists.case_0000 : StreamQ.polarity true (¬ ∀ z, z ∈ ([11,11,10] : List Int) ↔ z ∈ ([11,11,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([11,11,10] : List Int) ([11,11,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0000
theorem StreamProof.Lists.case_0001 : StreamQ.polarity false (¬ ∀ z, z ∈ ([13,13,1,2,3,4,5,6,7,8] : List Int) ↔ z ∈ ([13,13,1,2,3,4,5,6,7,8] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([13,13,1,2,3,4,5,6,7,8] : List Int) ([13,13,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0001
theorem StreamProof.Lists.case_0002 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,3,1,2,3,4,5,6,7,8] : List Int) ↔ z ∈ ([3,3,1,2,3,4,5,6,7,8] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,3,1,2,3,4,5,6,7,8] : List Int) ([3,3,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0002
theorem StreamProof.Lists.case_0003 : StreamQ.polarity true (¬ ∀ z, z ∈ ([8,8,2] : List Int) ↔ z ∈ ([8,8,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,8,2] : List Int) ([8,8,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0003
theorem StreamProof.Lists.case_0004 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,8,7] : List Int) ↔ z ∈ ([8,8,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,8,7] : List Int) ([8,8,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0004
theorem StreamProof.Lists.case_0005 : StreamQ.polarity false (¬ ∀ z, z ∈ ([17,17,1,2,3,4] : List Int) ↔ z ∈ ([17,17,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([17,17,1,2,3,4] : List Int) ([17,17,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0005
theorem StreamProof.Lists.case_0006 : StreamQ.polarity false (¬ ∀ z, z ∈ ([18,18,1,2] : List Int) ↔ z ∈ ([18,18,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([18,18,1,2] : List Int) ([18,18,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0006
theorem StreamProof.Lists.case_0007 : StreamQ.polarity false (¬ ∀ z, z ∈ ([19,19,1,2] : List Int) ↔ z ∈ ([19,19,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([19,19,1,2] : List Int) ([19,19,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0007
theorem StreamProof.Lists.case_0008 : StreamQ.polarity false (¬ ∀ z, z ∈ ([2,2,1,2,3,4,5] : List Int) ↔ z ∈ ([2,2,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,2,1,2,3,4,5] : List Int) ([2,2,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0008
theorem StreamProof.Lists.case_0009 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,3,1,2,3] : List Int) ↔ z ∈ ([3,3,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,3,1,2,3] : List Int) ([3,3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0009
theorem StreamProof.Lists.case_0010 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,5,1,2,3,4,5] : List Int) ↔ z ∈ ([5,5,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,5,1,2,3,4,5] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0010
theorem StreamProof.Lists.case_0011 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,3,1,2,3,4] : List Int) ↔ z ∈ ([3,3,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,3,1,2,3,4] : List Int) ([3,3,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0011
theorem StreamProof.Lists.case_0012 : StreamQ.polarity false (¬ ∀ z, z ∈ ([11,11,1,2] : List Int) ↔ z ∈ ([11,11,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([11,11,1,2] : List Int) ([11,11,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0012
theorem StreamProof.Lists.case_0013 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,5,1,2,3,4,5,6,7] : List Int) ↔ z ∈ ([5,5,1,2,3,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,5,1,2,3,4,5,6,7] : List Int) ([5,5,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0013
theorem StreamProof.Lists.case_0014 : StreamQ.polarity false (¬ ∀ z, z ∈ ([4,4,1,2] : List Int) ↔ z ∈ ([4,4,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([4,4,1,2] : List Int) ([4,4,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0014
theorem StreamProof.Lists.case_0015 : StreamQ.polarity false (¬ ∀ z, z ∈ ([1,1,1987] : List Int) ↔ z ∈ ([1,1,1987] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([1,1,1987] : List Int) ([1,1,1987] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0015
theorem StreamProof.Lists.case_0016 : StreamQ.polarity false (¬ ∀ z, z ∈ ([14,14,3,4,15] : List Int) ↔ z ∈ ([14,14,3,4,15] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([14,14,3,4,15] : List Int) ([14,14,3,4,15] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0016
theorem StreamProof.Lists.case_0017 : StreamQ.polarity false (¬ ∀ z, z ∈ ([16,16,3,25,1986] : List Int) ↔ z ∈ ([16,16,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,16,3,25,1986] : List Int) ([16,16,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0017
theorem StreamProof.Lists.case_0018 : StreamQ.polarity false (¬ ∀ z, z ∈ ([19,19,3,25,1986] : List Int) ↔ z ∈ ([19,19,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([19,19,3,25,1986] : List Int) ([19,19,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0018
theorem StreamProof.Lists.case_0019 : StreamQ.polarity false (¬ ∀ z, z ∈ ([2,2,30,1992,1992] : List Int) ↔ z ∈ ([2,2,30,1992,1992] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,2,30,1992,1992] : List Int) ([2,2,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0019
theorem StreamProof.Lists.case_0020 : StreamQ.polarity false (¬ ∀ z, z ∈ ([23,23,2,11] : List Int) ↔ z ∈ ([23,23,2,11] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([23,23,2,11] : List Int) ([23,23,2,11] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0020
theorem StreamProof.Lists.case_0021 : StreamQ.polarity false (¬ ∀ z, z ∈ ([25,25,1991] : List Int) ↔ z ∈ ([25,25,1991] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([25,25,1991] : List Int) ([25,25,1991] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0021
theorem StreamProof.Lists.case_0022 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,26,3,25,1986] : List Int) ↔ z ∈ ([26,26,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,26,3,25,1986] : List Int) ([26,26,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0022
theorem StreamProof.Lists.case_0023 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,5,7,1986,30,1992,1992] : List Int) ↔ z ∈ ([5,5,7,1986,30,1992,1992] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,5,7,1986,30,1992,1992] : List Int) ([5,5,7,1986,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0023
theorem StreamProof.Lists.case_0024 : StreamQ.polarity false (¬ ∀ z, z ∈ ([7,7,2,5] : List Int) ↔ z ∈ ([7,7,2,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([7,7,2,5] : List Int) ([7,7,2,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0024
theorem StreamProof.Lists.case_0025 : StreamQ.polarity true (¬ ∀ z, z ∈ ([12,12,1,2,3,17,4] : List Int) ↔ z ∈ ([12,12,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([12,12,1,2,3,17,4] : List Int) ([12,12,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0025
theorem StreamProof.Lists.case_0026 : StreamQ.polarity false (¬ ∀ z, z ∈ ([14,14,1,2] : List Int) ↔ z ∈ ([14,14,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([14,14,1,2] : List Int) ([14,14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0026
theorem StreamProof.Lists.case_0027 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,3,1,2] : List Int) ↔ z ∈ ([3,3,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,3,1,2] : List Int) ([3,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0027
theorem StreamProof.Lists.case_0028 : StreamQ.polarity false (¬ ∀ z, z ∈ ([1,1,1,2,3,17,1973,4] : List Int) ↔ z ∈ ([1,1,1,2,3,17,1973,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([1,1,1,2,3,17,1973,4] : List Int) ([1,1,1,2,3,17,1973,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0028
theorem StreamProof.Lists.case_0029 : StreamQ.polarity false (¬ ∀ z, z ∈ ([2,2,3,1] : List Int) ↔ z ∈ ([2,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,2,3,1] : List Int) ([2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0029
theorem StreamProof.Lists.case_0030 : StreamQ.polarity false (¬ ∀ z, z ∈ ([16,16,1,2,3,4,5] : List Int) ↔ z ∈ ([16,16,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,16,1,2,3,4,5] : List Int) ([16,16,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0030
theorem StreamProof.Lists.case_0031 : StreamQ.polarity false (¬ ∀ z, z ∈ ([23,23,1,2] : List Int) ↔ z ∈ ([23,23,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([23,23,1,2] : List Int) ([23,23,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0031
theorem StreamProof.Lists.case_0032 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,26,1,2] : List Int) ↔ z ∈ ([26,26,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,26,1,2] : List Int) ([26,26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0032
theorem StreamProof.Lists.case_0033 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,5,1,2,3,4] : List Int) ↔ z ∈ ([5,5,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,5,1,2,3,4] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0033
theorem StreamProof.Lists.case_0034 : StreamQ.polarity true (¬ ∀ z, z ∈ ([10,10,2,26,4,25] : List Int) ↔ z ∈ ([10,10,2,2,4,25] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([10,10,2,26,4,25] : List Int) ([10,10,2,2,4,25] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0034
theorem StreamProof.Lists.case_0035 : StreamQ.polarity false (¬ ∀ z, z ∈ ([15,15,1,2,3,4] : List Int) ↔ z ∈ ([15,15,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([15,15,1,2,3,4] : List Int) ([15,15,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0035
theorem StreamProof.Lists.case_0036 : StreamQ.polarity true (¬ ∀ z, z ∈ ([2,2,5] : List Int) ↔ z ∈ ([2,2,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,2,5] : List Int) ([2,2,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0036
theorem StreamProof.Lists.case_0037 : StreamQ.polarity false (¬ ∀ z, z ∈ ([4,4,1,2,3] : List Int) ↔ z ∈ ([4,4,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([4,4,1,2,3] : List Int) ([4,4,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0037
theorem StreamProof.Lists.case_0038 : StreamQ.polarity false (¬ ∀ z, z ∈ ([7,7,1,2,3] : List Int) ↔ z ∈ ([7,7,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([7,7,1,2,3] : List Int) ([7,7,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0038
theorem StreamProof.Lists.case_0039 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,8,1,2,3,4,5] : List Int) ↔ z ∈ ([8,8,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,8,1,2,3,4,5] : List Int) ([8,8,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0039
theorem StreamProof.Lists.case_0040 : StreamQ.polarity false (¬ ∀ z, z ∈ ([104,1,1958] : List Int) ↔ z ∈ ([104,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([104,1,1958] : List Int) ([104,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0040
theorem StreamProof.Lists.case_0041 : StreamQ.polarity true (¬ ∀ z, z ∈ ([105,1,1958,30,25,1957,1,1958] : List Int) ↔ z ∈ ([105,1,1958,25,1957,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([105,1,1958,30,25,1957,1,1958] : List Int) ([105,1,1958,25,1957,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0041
theorem StreamProof.Lists.case_0042 : StreamQ.polarity false (¬ ∀ z, z ∈ ([106,1,1958] : List Int) ↔ z ∈ ([106,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([106,1,1958] : List Int) ([106,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0042
theorem StreamProof.Lists.case_0043 : StreamQ.polarity false (¬ ∀ z, z ∈ ([11,7,8,10] : List Int) ↔ z ∈ ([11,7,8,10] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([11,7,8,10] : List Int) ([11,7,8,10] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0043
theorem StreamProof.Lists.case_0044 : StreamQ.polarity false (¬ ∀ z, z ∈ ([134,1,2] : List Int) ↔ z ∈ ([134,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([134,1,2] : List Int) ([134,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0044
theorem StreamProof.Lists.case_0045 : StreamQ.polarity false (¬ ∀ z, z ∈ ([144,12,83] : List Int) ↔ z ∈ ([144,12,83] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([144,12,83] : List Int) ([144,12,83] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0045
theorem StreamProof.Lists.case_0046 : StreamQ.polarity false (¬ ∀ z, z ∈ ([17,1,18,23,48,2,1,3,1,4] : List Int) ↔ z ∈ ([17,1,18,23,48,2,1,3,1,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([17,1,18,23,48,2,1,3,1,4] : List Int) ([17,1,18,23,48,2,1,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0046
theorem StreamProof.Lists.case_0047 : StreamQ.polarity false (¬ ∀ z, z ∈ ([172,1,2,3,4,314] : List Int) ↔ z ∈ ([172,1,2,3,4,314] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([172,1,2,3,4,314] : List Int) ([172,1,2,3,4,314] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0047
theorem StreamProof.Lists.case_0048 : StreamQ.polarity false (¬ ∀ z, z ∈ ([174,1,2] : List Int) ↔ z ∈ ([174,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([174,1,2] : List Int) ([174,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0048
theorem StreamProof.Lists.case_0049 : StreamQ.polarity false (¬ ∀ z, z ∈ ([176,1,2,3,322,4] : List Int) ↔ z ∈ ([176,1,2,3,322,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([176,1,2,3,322,4] : List Int) ([176,1,2,3,322,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0049
theorem StreamProof.Lists.case_0050 : StreamQ.polarity false (¬ ∀ z, z ∈ ([194,1,2,3,4,5] : List Int) ↔ z ∈ ([194,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([194,1,2,3,4,5] : List Int) ([194,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0050
theorem StreamProof.Lists.case_0051 : StreamQ.polarity false (¬ ∀ z, z ∈ ([198,2,22,1972] : List Int) ↔ z ∈ ([198,2,22,1972] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([198,2,22,1972] : List Int) ([198,2,22,1972] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0051
theorem StreamProof.Lists.case_0052 : StreamQ.polarity false (¬ ∀ z, z ∈ ([20,19,17] : List Int) ↔ z ∈ ([20,19,17] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([20,19,17] : List Int) ([20,19,17] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0052
theorem StreamProof.Lists.case_0053 : StreamQ.polarity false (¬ ∀ z, z ∈ ([206,48,2,5] : List Int) ↔ z ∈ ([206,48,2,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([206,48,2,5] : List Int) ([206,48,2,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0053
theorem StreamProof.Lists.case_0054 : StreamQ.polarity false (¬ ∀ z, z ∈ ([21,17,17] : List Int) ↔ z ∈ ([21,17,17] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([21,17,17] : List Int) ([21,17,17] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0054
theorem StreamProof.Lists.case_0055 : StreamQ.polarity false (¬ ∀ z, z ∈ ([22,1,18,2] : List Int) ↔ z ∈ ([22,1,18,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([22,1,18,2] : List Int) ([22,1,18,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0055
theorem StreamProof.Lists.case_0056 : StreamQ.polarity false (¬ ∀ z, z ∈ ([24,1,2,3,12,13,12,13,13,12] : List Int) ↔ z ∈ ([24,1,2,3,12,13,12,13,13,12] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([24,1,2,3,12,13,12,13,13,12] : List Int) ([24,1,2,3,12,13,12,13,13,12] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0056
theorem StreamProof.Lists.case_0057 : StreamQ.polarity false (¬ ∀ z, z ∈ ([25,1,16,1,2,2,1,17,23,3] : List Int) ↔ z ∈ ([25,1,16,1,2,2,1,17,23,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([25,1,16,1,2,2,1,17,23,3] : List Int) ([25,1,16,1,2,2,1,17,23,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0057
theorem StreamProof.Lists.case_0058 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,1,24,25,2,24] : List Int) ↔ z ∈ ([26,1,24,25,2,24] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,1,24,25,2,24] : List Int) ([26,1,24,25,2,24] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0058
theorem StreamProof.Lists.case_0059 : StreamQ.polarity false (¬ ∀ z, z ∈ ([29,103,104] : List Int) ↔ z ∈ ([29,103,104] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([29,103,104] : List Int) ([29,103,104] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0059
theorem StreamProof.Lists.case_0060 : StreamQ.polarity false (¬ ∀ z, z ∈ ([38,258,259] : List Int) ↔ z ∈ ([38,258,259] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([38,258,259] : List Int) ([38,258,259] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0060
theorem StreamProof.Lists.case_0061 : StreamQ.polarity false (¬ ∀ z, z ∈ ([39,33,36,37] : List Int) ↔ z ∈ ([39,33,36,37] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([39,33,36,37] : List Int) ([39,33,36,37] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0061
theorem StreamProof.Lists.case_0062 : StreamQ.polarity false (¬ ∀ z, z ∈ ([4,1,2,134] : List Int) ↔ z ∈ ([4,1,2,134] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([4,1,2,134] : List Int) ([4,1,2,134] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0062
theorem StreamProof.Lists.case_0063 : StreamQ.polarity false (¬ ∀ z, z ∈ ([46,1,2] : List Int) ↔ z ∈ ([46,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([46,1,2] : List Int) ([46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0063
theorem StreamProof.Lists.case_0064 : StreamQ.polarity false (¬ ∀ z, z ∈ ([52,1,2] : List Int) ↔ z ∈ ([52,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([52,1,2] : List Int) ([52,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0064
theorem StreamProof.Lists.case_0065 : StreamQ.polarity false (¬ ∀ z, z ∈ ([57,1,8,2,58,62,63] : List Int) ↔ z ∈ ([57,1,8,2,58,62,63] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([57,1,8,2,58,62,63] : List Int) ([57,1,8,2,58,62,63] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0065
theorem StreamProof.Lists.case_0066 : StreamQ.polarity false (¬ ∀ z, z ∈ ([58,43,44] : List Int) ↔ z ∈ ([58,43,44] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([58,43,44] : List Int) ([58,43,44] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0066
theorem StreamProof.Lists.case_0067 : StreamQ.polarity true (¬ ∀ z, z ∈ ([60,10,68,69] : List Int) ↔ z ∈ ([60,68,69] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([60,10,68,69] : List Int) ([60,68,69] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0067
theorem StreamProof.Lists.case_0068 : StreamQ.polarity false (¬ ∀ z, z ∈ ([62,1,60,59,2,7,3,89,1] : List Int) ↔ z ∈ ([62,1,60,59,2,7,3,89,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([62,1,60,59,2,7,3,89,1] : List Int) ([62,1,60,59,2,7,3,89,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0068
theorem StreamProof.Lists.case_0069 : StreamQ.polarity false (¬ ∀ z, z ∈ ([75,7,8] : List Int) ↔ z ∈ ([75,7,8] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([75,7,8] : List Int) ([75,7,8] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0069
theorem StreamProof.Lists.case_0070 : StreamQ.polarity false (¬ ∀ z, z ∈ ([76,1,1958] : List Int) ↔ z ∈ ([76,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([76,1,1958] : List Int) ([76,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0070
theorem StreamProof.Lists.case_0071 : StreamQ.polarity false (¬ ∀ z, z ∈ ([78,77,77] : List Int) ↔ z ∈ ([78,77,77] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([78,77,77] : List Int) ([78,77,77] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0071
theorem StreamProof.Lists.case_0072 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,1,2] : List Int) ↔ z ∈ ([8,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,1,2] : List Int) ([8,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0072
theorem StreamProof.Lists.case_0073 : StreamQ.polarity false (¬ ∀ z, z ∈ ([82,79,258,259] : List Int) ↔ z ∈ ([82,79,258,259] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([82,79,258,259] : List Int) ([82,79,258,259] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0073
theorem StreamProof.Lists.case_0074 : StreamQ.polarity false (¬ ∀ z, z ∈ ([83,1,2,1,164,157,1,3,4] : List Int) ↔ z ∈ ([83,1,2,1,164,157,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([83,1,2,1,164,157,1,3,4] : List Int) ([83,1,2,1,164,157,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0074
theorem StreamProof.Lists.case_0075 : StreamQ.polarity false (¬ ∀ z, z ∈ ([89,1,2,3,4] : List Int) ↔ z ∈ ([89,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([89,1,2,3,4] : List Int) ([89,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0075
theorem StreamProof.Lists.case_0076 : StreamQ.polarity false (¬ ∀ z, z ∈ ([9,1,2] : List Int) ↔ z ∈ ([9,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([9,1,2] : List Int) ([9,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0076
theorem StreamProof.Lists.case_0077 : StreamQ.polarity false (¬ ∀ z, z ∈ ([1,1,2] : List Int) ↔ z ∈ ([1,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([1,1,2] : List Int) ([1,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0077
theorem StreamProof.Lists.case_0078 : StreamQ.polarity false (¬ ∀ z, z ∈ ([100,80,1,2] : List Int) ↔ z ∈ ([100,80,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([100,80,1,2] : List Int) ([100,80,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0078
theorem StreamProof.Lists.case_0079 : StreamQ.polarity false (¬ ∀ z, z ∈ ([101,81,1,2,3,1] : List Int) ↔ z ∈ ([101,81,1,2,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([101,81,1,2,3,1] : List Int) ([101,81,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0079

theorem StreamProof.Lists.case_0080 : StreamQ.polarity false (¬ ∀ z, z ∈ ([104,84,103,101,3,102] : List Int) ↔ z ∈ ([104,84,103,101,3,102] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([104,84,103,101,3,102] : List Int) ([104,84,103,101,3,102] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0080
theorem StreamProof.Lists.case_0081 : StreamQ.polarity false (¬ ∀ z, z ∈ ([105,85,1,104,101,102,2,3,103,2] : List Int) ↔ z ∈ ([105,85,1,104,101,102,2,3,103,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([105,85,1,104,101,102,2,3,103,2] : List Int) ([105,85,1,104,101,102,2,3,103,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0081
theorem StreamProof.Lists.case_0082 : StreamQ.polarity false (¬ ∀ z, z ∈ ([107,87,1,2,3,349] : List Int) ↔ z ∈ ([107,87,1,2,3,349] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([107,87,1,2,3,349] : List Int) ([107,87,1,2,3,349] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0082
theorem StreamProof.Lists.case_0083 : StreamQ.polarity false (¬ ∀ z, z ∈ ([109,89,107,108,108,3] : List Int) ↔ z ∈ ([109,89,107,108,108,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([109,89,107,108,108,3] : List Int) ([109,89,107,108,108,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0083
theorem StreamProof.Lists.case_0084 : StreamQ.polarity false (¬ ∀ z, z ∈ ([115,94,114] : List Int) ↔ z ∈ ([115,94,114] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([115,94,114] : List Int) ([115,94,114] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0084
theorem StreamProof.Lists.case_0085 : StreamQ.polarity false (¬ ∀ z, z ∈ ([117,97,1,116,2,116,116] : List Int) ↔ z ∈ ([117,97,1,116,2,116,116] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([117,97,1,116,2,116,116] : List Int) ([117,97,1,116,2,116,116] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0085
theorem StreamProof.Lists.case_0086 : StreamQ.polarity false (¬ ∀ z, z ∈ ([119,4,1,3,2,3] : List Int) ↔ z ∈ ([119,4,1,3,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([119,4,1,3,2,3] : List Int) ([119,4,1,3,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0086
theorem StreamProof.Lists.case_0087 : StreamQ.polarity false (¬ ∀ z, z ∈ ([12,153,2] : List Int) ↔ z ∈ ([12,153,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([12,153,2] : List Int) ([12,153,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0087
theorem StreamProof.Lists.case_0088 : StreamQ.polarity false (¬ ∀ z, z ∈ ([120,98,3,121,2,119] : List Int) ↔ z ∈ ([120,98,3,121,2,119] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([120,98,3,121,2,119] : List Int) ([120,98,3,121,2,119] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0088
theorem StreamProof.Lists.case_0089 : StreamQ.polarity false (¬ ∀ z, z ∈ ([122,100,1,2] : List Int) ↔ z ∈ ([122,100,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([122,100,1,2] : List Int) ([122,100,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0089
theorem StreamProof.Lists.case_0090 : StreamQ.polarity false (¬ ∀ z, z ∈ ([123,101,1,2,1] : List Int) ↔ z ∈ ([123,101,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([123,101,1,2,1] : List Int) ([123,101,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0090
theorem StreamProof.Lists.case_0091 : StreamQ.polarity false (¬ ∀ z, z ∈ ([125,103,1,2,123,124] : List Int) ↔ z ∈ ([125,103,1,2,123,124] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([125,103,1,2,123,124] : List Int) ([125,103,1,2,123,124] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0091
theorem StreamProof.Lists.case_0092 : StreamQ.polarity false (¬ ∀ z, z ∈ ([128,106,1,2] : List Int) ↔ z ∈ ([128,106,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([128,106,1,2] : List Int) ([128,106,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0092
theorem StreamProof.Lists.case_0093 : StreamQ.polarity false (¬ ∀ z, z ∈ ([138,111,4,1,2,3,1,2,238,3] : List Int) ↔ z ∈ ([138,111,4,1,2,3,1,2,238,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([138,111,4,1,2,3,1,2,238,3] : List Int) ([138,111,4,1,2,3,1,2,238,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0093
theorem StreamProof.Lists.case_0094 : StreamQ.polarity false (¬ ∀ z, z ∈ ([14,16,4,93,106,107] : List Int) ↔ z ∈ ([14,16,4,93,106,107] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([14,16,4,93,106,107] : List Int) ([14,16,4,93,106,107] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0094
theorem StreamProof.Lists.case_0095 : StreamQ.polarity false (¬ ∀ z, z ∈ ([141,123,3,117,2,1,129,1,44,2] : List Int) ↔ z ∈ ([141,123,3,117,2,1,129,1,44,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([141,123,3,117,2,1,129,1,44,2] : List Int) ([141,123,3,117,2,1,129,1,44,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0095
theorem StreamProof.Lists.case_0096 : StreamQ.polarity false (¬ ∀ z, z ∈ ([142,124,1] : List Int) ↔ z ∈ ([142,124,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([142,124,1] : List Int) ([142,124,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0096
theorem StreamProof.Lists.case_0097 : StreamQ.polarity false (¬ ∀ z, z ∈ ([143,119,1,2,3] : List Int) ↔ z ∈ ([143,119,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([143,119,1,2,3] : List Int) ([143,119,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0097
theorem StreamProof.Lists.case_0098 : StreamQ.polarity false (¬ ∀ z, z ∈ ([144,120,1,143,2,2,143,3] : List Int) ↔ z ∈ ([144,120,1,143,2,2,143,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([144,120,1,143,2,2,143,3] : List Int) ([144,120,1,143,2,2,143,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0098
theorem StreamProof.Lists.case_0099 : StreamQ.polarity false (¬ ∀ z, z ∈ ([145,125,3] : List Int) ↔ z ∈ ([145,125,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([145,125,3] : List Int) ([145,125,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0099
theorem StreamProof.Lists.case_0100 : StreamQ.polarity false (¬ ∀ z, z ∈ ([146,126,1,145,121,2,2,148] : List Int) ↔ z ∈ ([146,126,1,145,121,2,2,148] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([146,126,1,145,121,2,2,148] : List Int) ([146,126,1,145,121,2,2,148] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0100
theorem StreamProof.Lists.case_0101 : StreamQ.polarity false (¬ ∀ z, z ∈ ([147,127,1,2] : List Int) ↔ z ∈ ([147,127,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([147,127,1,2] : List Int) ([147,127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0101
theorem StreamProof.Lists.case_0102 : StreamQ.polarity false (¬ ∀ z, z ∈ ([15,255,1,2,3] : List Int) ↔ z ∈ ([15,255,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([15,255,1,2,3] : List Int) ([15,255,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0102
theorem StreamProof.Lists.case_0103 : StreamQ.polarity false (¬ ∀ z, z ∈ ([150,130,240,148] : List Int) ↔ z ∈ ([150,130,240,148] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([150,130,240,148] : List Int) ([150,130,240,148] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0103
theorem StreamProof.Lists.case_0104 : StreamQ.polarity false (¬ ∀ z, z ∈ ([151,136,18,1961,1989] : List Int) ↔ z ∈ ([151,136,18,1961,1989] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([151,136,18,1961,1989] : List Int) ([151,136,18,1961,1989] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0104
theorem StreamProof.Lists.case_0105 : StreamQ.polarity false (¬ ∀ z, z ∈ ([154,138,1,2,3,4,2,3,155] : List Int) ↔ z ∈ ([154,138,1,2,3,4,2,3,155] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([154,138,1,2,3,4,2,3,155] : List Int) ([154,138,1,2,3,4,2,3,155] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0105
theorem StreamProof.Lists.case_0106 : StreamQ.polarity false (¬ ∀ z, z ∈ ([155,139,1,2,153,153,2] : List Int) ↔ z ∈ ([155,139,1,2,153,153,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([155,139,1,2,153,153,2] : List Int) ([155,139,1,2,153,153,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0106
theorem StreamProof.Lists.case_0107 : StreamQ.polarity false (¬ ∀ z, z ∈ ([156,140,151] : List Int) ↔ z ∈ ([156,140,151] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([156,140,151] : List Int) ([156,140,151] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0107
theorem StreamProof.Lists.case_0108 : StreamQ.polarity false (¬ ∀ z, z ∈ ([157,141,1,2,3,4] : List Int) ↔ z ∈ ([157,141,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([157,141,1,2,3,4] : List Int) ([157,141,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0108
theorem StreamProof.Lists.case_0109 : StreamQ.polarity false (¬ ∀ z, z ∈ ([159,143,151] : List Int) ↔ z ∈ ([159,143,151] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([159,143,151] : List Int) ([159,143,151] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0109
theorem StreamProof.Lists.case_0110 : StreamQ.polarity false (¬ ∀ z, z ∈ ([16,286,1,2,39] : List Int) ↔ z ∈ ([16,286,1,2,39] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,286,1,2,39] : List Int) ([16,286,1,2,39] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0110
theorem StreamProof.Lists.case_0111 : StreamQ.polarity false (¬ ∀ z, z ∈ ([160,144,240] : List Int) ↔ z ∈ ([160,144,240] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([160,144,240] : List Int) ([160,144,240] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0111
theorem StreamProof.Lists.case_0112 : StreamQ.polarity false (¬ ∀ z, z ∈ ([165,149,1,2,3,4] : List Int) ↔ z ∈ ([165,149,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([165,149,1,2,3,4] : List Int) ([165,149,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0112
theorem StreamProof.Lists.case_0113 : StreamQ.polarity false (¬ ∀ z, z ∈ ([166,150,1,2,3,4] : List Int) ↔ z ∈ ([166,150,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([166,150,1,2,3,4] : List Int) ([166,150,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0113
theorem StreamProof.Lists.case_0114 : StreamQ.polarity false (¬ ∀ z, z ∈ ([167,151,1,2,3,4,5] : List Int) ↔ z ∈ ([167,151,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([167,151,1,2,3,4,5] : List Int) ([167,151,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0114
theorem StreamProof.Lists.case_0115 : StreamQ.polarity false (¬ ∀ z, z ∈ ([169,153,1,2,1,114,3,2,4,3] : List Int) ↔ z ∈ ([169,153,1,2,1,114,3,2,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([169,153,1,2,1,114,3,2,4,3] : List Int) ([169,153,1,2,1,114,3,2,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0115
theorem StreamProof.Lists.case_0116 : StreamQ.polarity false (¬ ∀ z, z ∈ ([17,1,2,3] : List Int) ↔ z ∈ ([17,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([17,1,2,3] : List Int) ([17,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0116
theorem StreamProof.Lists.case_0117 : StreamQ.polarity false (¬ ∀ z, z ∈ ([170,154,1,26,174,2] : List Int) ↔ z ∈ ([170,154,1,26,174,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([170,154,1,26,174,2] : List Int) ([170,154,1,26,174,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0117
theorem StreamProof.Lists.case_0118 : StreamQ.polarity false (¬ ∀ z, z ∈ ([171,155,1,170,177,2,170,3] : List Int) ↔ z ∈ ([171,155,1,170,177,2,170,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([171,155,1,170,177,2,170,3] : List Int) ([171,155,1,170,177,2,170,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0118
theorem StreamProof.Lists.case_0119 : StreamQ.polarity false (¬ ∀ z, z ∈ ([172,156,171,1] : List Int) ↔ z ∈ ([172,156,171,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([172,156,171,1] : List Int) ([172,156,171,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0119
theorem StreamProof.Lists.case_0120 : StreamQ.polarity false (¬ ∀ z, z ∈ ([175,159,174,174] : List Int) ↔ z ∈ ([175,159,174,174] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([175,159,174,174] : List Int) ([175,159,174,174] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0120
theorem StreamProof.Lists.case_0121 : StreamQ.polarity false (¬ ∀ z, z ∈ ([177,161,178] : List Int) ↔ z ∈ ([177,161,178] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([177,161,178] : List Int) ([177,161,178] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0121
theorem StreamProof.Lists.case_0122 : StreamQ.polarity false (¬ ∀ z, z ∈ ([178,162,43,164] : List Int) ↔ z ∈ ([178,162,43,164] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([178,162,43,164] : List Int) ([178,162,43,164] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0122
theorem StreamProof.Lists.case_0123 : StreamQ.polarity false (¬ ∀ z, z ∈ ([181,165,1,2,1] : List Int) ↔ z ∈ ([181,165,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([181,165,1,2,1] : List Int) ([181,165,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0123
theorem StreamProof.Lists.case_0124 : StreamQ.polarity false (¬ ∀ z, z ∈ ([182,166,1,180,2,3,4,5] : List Int) ↔ z ∈ ([182,166,1,180,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([182,166,1,180,2,3,4,5] : List Int) ([182,166,1,180,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0124
theorem StreamProof.Lists.case_0125 : StreamQ.polarity false (¬ ∀ z, z ∈ ([188,172,187,183,184,185] : List Int) ↔ z ∈ ([188,172,187,183,184,185] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([188,172,187,183,184,185] : List Int) ([188,172,187,183,184,185] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0125
theorem StreamProof.Lists.case_0126 : StreamQ.polarity false (¬ ∀ z, z ∈ ([189,1,2,1,3,4] : List Int) ↔ z ∈ ([189,1,2,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([189,1,2,1,3,4] : List Int) ([189,1,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0126
theorem StreamProof.Lists.case_0127 : StreamQ.polarity false (¬ ∀ z, z ∈ ([19,13,1,2,1,1] : List Int) ↔ z ∈ ([19,13,1,2,1,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([19,13,1,2,1,1] : List Int) ([19,13,1,2,1,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0127
theorem StreamProof.Lists.case_0128 : StreamQ.polarity false (¬ ∀ z, z ∈ ([191,174,1,2,3,4] : List Int) ↔ z ∈ ([191,174,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([191,174,1,2,3,4] : List Int) ([191,174,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0128
theorem StreamProof.Lists.case_0129 : StreamQ.polarity false (¬ ∀ z, z ∈ ([193,176,192] : List Int) ↔ z ∈ ([193,176,192] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([193,176,192] : List Int) ([193,176,192] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0129
theorem StreamProof.Lists.case_0130 : StreamQ.polarity false (¬ ∀ z, z ∈ ([195,1,2] : List Int) ↔ z ∈ ([195,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([195,1,2] : List Int) ([195,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0130
theorem StreamProof.Lists.case_0131 : StreamQ.polarity false (¬ ∀ z, z ∈ ([196,1,2,1] : List Int) ↔ z ∈ ([196,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([196,1,2,1] : List Int) ([196,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0131
theorem StreamProof.Lists.case_0132 : StreamQ.polarity false (¬ ∀ z, z ∈ ([197,1,2,3] : List Int) ↔ z ∈ ([197,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([197,1,2,3] : List Int) ([197,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0132
theorem StreamProof.Lists.case_0133 : StreamQ.polarity false (¬ ∀ z, z ∈ ([199,183,1,2,3,4,5,203] : List Int) ↔ z ∈ ([199,183,1,2,3,4,5,203] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([199,183,1,2,3,4,5,203] : List Int) ([199,183,1,2,3,4,5,203] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0133
theorem StreamProof.Lists.case_0134 : StreamQ.polarity false (¬ ∀ z, z ∈ ([2,1,2,3,4,5,6] : List Int) ↔ z ∈ ([2,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,1,2,3,4,5,6] : List Int) ([2,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0134
theorem StreamProof.Lists.case_0135 : StreamQ.polarity false (¬ ∀ z, z ∈ ([20,17,1,2] : List Int) ↔ z ∈ ([20,17,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([20,17,1,2] : List Int) ([20,17,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0135
theorem StreamProof.Lists.case_0136 : StreamQ.polarity false (¬ ∀ z, z ∈ ([201,185,200,1] : List Int) ↔ z ∈ ([201,185,200,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([201,185,200,1] : List Int) ([201,185,200,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0136
theorem StreamProof.Lists.case_0137 : StreamQ.polarity false (¬ ∀ z, z ∈ ([202,186,203] : List Int) ↔ z ∈ ([202,186,203] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([202,186,203] : List Int) ([202,186,203] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0137
theorem StreamProof.Lists.case_0138 : StreamQ.polarity false (¬ ∀ z, z ∈ ([204,188,198,203] : List Int) ↔ z ∈ ([204,188,198,203] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([204,188,198,203] : List Int) ([204,188,198,203] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0138
theorem StreamProof.Lists.case_0139 : StreamQ.polarity false (¬ ∀ z, z ∈ ([208,177,1,2] : List Int) ↔ z ∈ ([208,177,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([208,177,1,2] : List Int) ([208,177,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0139
theorem StreamProof.Lists.case_0140 : StreamQ.polarity false (¬ ∀ z, z ∈ ([209,179,1,2,21,208,3,1] : List Int) ↔ z ∈ ([209,179,1,2,21,208,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([209,179,1,2,21,208,3,1] : List Int) ([209,179,1,2,21,208,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0140
theorem StreamProof.Lists.case_0141 : StreamQ.polarity false (¬ ∀ z, z ∈ ([21,18,1,2,1,3,1] : List Int) ↔ z ∈ ([21,18,1,2,1,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([21,18,1,2,1,3,1] : List Int) ([21,18,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0141
theorem StreamProof.Lists.case_0142 : StreamQ.polarity false (¬ ∀ z, z ∈ ([210,180,1,2,1] : List Int) ↔ z ∈ ([210,180,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([210,180,1,2,1] : List Int) ([210,180,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0142
theorem StreamProof.Lists.case_0143 : StreamQ.polarity false (¬ ∀ z, z ∈ ([212,181,1,208,211,2,1,3] : List Int) ↔ z ∈ ([212,181,1,208,211,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([212,181,1,208,211,2,1,3] : List Int) ([212,181,1,208,211,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0143
theorem StreamProof.Lists.case_0144 : StreamQ.polarity false (¬ ∀ z, z ∈ ([214,1,2,3,4,1,21,5,6,7] : List Int) ↔ z ∈ ([214,1,2,3,4,1,21,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([214,1,2,3,4,1,21,5,6,7] : List Int) ([214,1,2,3,4,1,21,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0144
theorem StreamProof.Lists.case_0145 : StreamQ.polarity false (¬ ∀ z, z ∈ ([215,301,1,2,2,2,1,3] : List Int) ↔ z ∈ ([215,301,1,2,2,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([215,301,1,2,2,2,1,3] : List Int) ([215,301,1,2,2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0145
theorem StreamProof.Lists.case_0146 : StreamQ.polarity false (¬ ∀ z, z ∈ ([216,1,2] : List Int) ↔ z ∈ ([216,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([216,1,2] : List Int) ([216,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0146
theorem StreamProof.Lists.case_0147 : StreamQ.polarity false (¬ ∀ z, z ∈ ([22,19,1,2,223,1] : List Int) ↔ z ∈ ([22,19,1,2,223,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([22,19,1,2,223,1] : List Int) ([22,19,1,2,223,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0147
theorem StreamProof.Lists.case_0148 : StreamQ.polarity false (¬ ∀ z, z ∈ ([220,302,304,1,2] : List Int) ↔ z ∈ ([220,302,304,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([220,302,304,1,2] : List Int) ([220,302,304,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0148
theorem StreamProof.Lists.case_0149 : StreamQ.polarity false (¬ ∀ z, z ∈ ([221,1,2] : List Int) ↔ z ∈ ([221,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([221,1,2] : List Int) ([221,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0149
theorem StreamProof.Lists.case_0150 : StreamQ.polarity false (¬ ∀ z, z ∈ ([222,1,2,3,31,1,240,71,4] : List Int) ↔ z ∈ ([222,1,2,3,31,1,240,71,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([222,1,2,3,31,1,240,71,4] : List Int) ([222,1,2,3,31,1,240,71,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0150
theorem StreamProof.Lists.case_0151 : StreamQ.polarity false (¬ ∀ z, z ∈ ([224,191,10,4] : List Int) ↔ z ∈ ([224,191,10,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([224,191,10,4] : List Int) ([224,191,10,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0151
theorem StreamProof.Lists.case_0152 : StreamQ.polarity false (¬ ∀ z, z ∈ ([228,195,1,2,3,4] : List Int) ↔ z ∈ ([228,195,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([228,195,1,2,3,4] : List Int) ([228,195,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0152
theorem StreamProof.Lists.case_0153 : StreamQ.polarity false (¬ ∀ z, z ∈ ([234,201,17] : List Int) ↔ z ∈ ([234,201,17] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([234,201,17] : List Int) ([234,201,17] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0153
theorem StreamProof.Lists.case_0154 : StreamQ.polarity false (¬ ∀ z, z ∈ ([235,1,16,4,238,2,2,3,4] : List Int) ↔ z ∈ ([235,1,16,4,238,2,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([235,1,16,4,238,2,2,3,4] : List Int) ([235,1,16,4,238,2,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0154
theorem StreamProof.Lists.case_0155 : StreamQ.polarity false (¬ ∀ z, z ∈ ([236,16,6,16,9] : List Int) ↔ z ∈ ([236,16,6,16,9] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([236,16,6,16,9] : List Int) ([236,16,6,16,9] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0155
theorem StreamProof.Lists.case_0156 : StreamQ.polarity false (¬ ∀ z, z ∈ ([24,21,11,227,228,13,55,1] : List Int) ↔ z ∈ ([24,21,11,227,228,13,55,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([24,21,11,227,228,13,55,1] : List Int) ([24,21,11,227,228,13,55,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0156
theorem StreamProof.Lists.case_0157 : StreamQ.polarity false (¬ ∀ z, z ∈ ([240,207,1,2,3] : List Int) ↔ z ∈ ([240,207,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([240,207,1,2,3] : List Int) ([240,207,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0157
theorem StreamProof.Lists.case_0158 : StreamQ.polarity false (¬ ∀ z, z ∈ ([244,17,5] : List Int) ↔ z ∈ ([244,17,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([244,17,5] : List Int) ([244,17,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0158
theorem StreamProof.Lists.case_0159 : StreamQ.polarity false (¬ ∀ z, z ∈ ([245,213,247] : List Int) ↔ z ∈ ([245,213,247] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([245,213,247] : List Int) ([245,213,247] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0159

theorem StreamProof.Lists.case_0160 : StreamQ.polarity false (¬ ∀ z, z ∈ ([246,215,17,3,17,7,18,1,17] : List Int) ↔ z ∈ ([246,215,17,3,17,7,18,1,17] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([246,215,17,3,17,7,18,1,17] : List Int) ([246,215,17,3,17,7,18,1,17] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0160
theorem StreamProof.Lists.case_0161 : StreamQ.polarity false (¬ ∀ z, z ∈ ([248,217,2,18,4,17,6] : List Int) ↔ z ∈ ([248,217,2,18,4,17,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([248,217,2,18,4,17,6] : List Int) ([248,217,2,18,4,17,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0161
theorem StreamProof.Lists.case_0162 : StreamQ.polarity false (¬ ∀ z, z ∈ ([249,218,2,212,1,2] : List Int) ↔ z ∈ ([249,218,2,212,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([249,218,2,212,1,2] : List Int) ([249,218,2,212,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0162
theorem StreamProof.Lists.case_0163 : StreamQ.polarity false (¬ ∀ z, z ∈ ([25,22,20,2] : List Int) ↔ z ∈ ([25,22,20,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([25,22,20,2] : List Int) ([25,22,20,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0163
theorem StreamProof.Lists.case_0164 : StreamQ.polarity false (¬ ∀ z, z ∈ ([253,223,255] : List Int) ↔ z ∈ ([253,223,255] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([253,223,255] : List Int) ([253,223,255] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0164
theorem StreamProof.Lists.case_0165 : StreamQ.polarity false (¬ ∀ z, z ∈ ([254,224,255] : List Int) ↔ z ∈ ([254,224,255] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([254,224,255] : List Int) ([254,224,255] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0165
theorem StreamProof.Lists.case_0166 : StreamQ.polarity false (¬ ∀ z, z ∈ ([255,253,254] : List Int) ↔ z ∈ ([255,253,254] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([255,253,254] : List Int) ([255,253,254] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0166
theorem StreamProof.Lists.case_0167 : StreamQ.polarity false (¬ ∀ z, z ∈ ([257,225,64] : List Int) ↔ z ∈ ([257,225,64] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([257,225,64] : List Int) ([257,225,64] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0167
theorem StreamProof.Lists.case_0168 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,14,1,2,3] : List Int) ↔ z ∈ ([26,14,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,14,1,2,3] : List Int) ([26,14,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0168
theorem StreamProof.Lists.case_0169 : StreamQ.polarity false (¬ ∀ z, z ∈ ([260,228,1,2,259,3,258] : List Int) ↔ z ∈ ([260,228,1,2,259,3,258] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([260,228,1,2,259,3,258] : List Int) ([260,228,1,2,259,3,258] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0169
theorem StreamProof.Lists.case_0170 : StreamQ.polarity false (¬ ∀ z, z ∈ ([266,233,340] : List Int) ↔ z ∈ ([266,233,340] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([266,233,340] : List Int) ([266,233,340] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0170
theorem StreamProof.Lists.case_0171 : StreamQ.polarity false (¬ ∀ z, z ∈ ([268,235,340] : List Int) ↔ z ∈ ([268,235,340] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([268,235,340] : List Int) ([268,235,340] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0171
theorem StreamProof.Lists.case_0172 : StreamQ.polarity false (¬ ∀ z, z ∈ ([27,15,26] : List Int) ↔ z ∈ ([27,15,26] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([27,15,26] : List Int) ([27,15,26] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0172
theorem StreamProof.Lists.case_0173 : StreamQ.polarity false (¬ ∀ z, z ∈ ([275,40,263,2] : List Int) ↔ z ∈ ([275,40,263,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([275,40,263,2] : List Int) ([275,40,263,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0173
theorem StreamProof.Lists.case_0174 : StreamQ.polarity false (¬ ∀ z, z ∈ ([276,4,5] : List Int) ↔ z ∈ ([276,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([276,4,5] : List Int) ([276,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0174
theorem StreamProof.Lists.case_0175 : StreamQ.polarity false (¬ ∀ z, z ∈ ([277,241,263,263] : List Int) ↔ z ∈ ([277,241,263,263] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([277,241,263,263] : List Int) ([277,241,263,263] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0175
theorem StreamProof.Lists.case_0176 : StreamQ.polarity false (¬ ∀ z, z ∈ ([280,244,299] : List Int) ↔ z ∈ ([280,244,299] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([280,244,299] : List Int) ([280,244,299] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0176
theorem StreamProof.Lists.case_0177 : StreamQ.polarity false (¬ ∀ z, z ∈ ([281,245,64] : List Int) ↔ z ∈ ([281,245,64] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([281,245,64] : List Int) ([281,245,64] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0177
theorem StreamProof.Lists.case_0178 : StreamQ.polarity false (¬ ∀ z, z ∈ ([282,1,2,3,4,127,133,138,5] : List Int) ↔ z ∈ ([282,1,2,3,4,127,133,138,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([282,1,2,3,4,127,133,138,5] : List Int) ([282,1,2,3,4,127,133,138,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0178
theorem StreamProof.Lists.case_0179 : StreamQ.polarity false (¬ ∀ z, z ∈ ([283,112,1,2] : List Int) ↔ z ∈ ([283,112,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([283,112,1,2] : List Int) ([283,112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0179
theorem StreamProof.Lists.case_0180 : StreamQ.polarity false (¬ ∀ z, z ∈ ([284,113,1,2,3] : List Int) ↔ z ∈ ([284,113,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([284,113,1,2,3] : List Int) ([284,113,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0180
theorem StreamProof.Lists.case_0181 : StreamQ.polarity false (¬ ∀ z, z ∈ ([289,1,294,2,3,4] : List Int) ↔ z ∈ ([289,1,294,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([289,1,294,2,3,4] : List Int) ([289,1,294,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0181
theorem StreamProof.Lists.case_0182 : StreamQ.polarity false (¬ ∀ z, z ∈ ([290,1,2,3] : List Int) ↔ z ∈ ([290,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([290,1,2,3] : List Int) ([290,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0182
theorem StreamProof.Lists.case_0183 : StreamQ.polarity false (¬ ∀ z, z ∈ ([291,1,2,24,26,3,2,4] : List Int) ↔ z ∈ ([291,1,2,24,26,3,2,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([291,1,2,24,26,3,2,4] : List Int) ([291,1,2,24,26,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0183
theorem StreamProof.Lists.case_0184 : StreamQ.polarity false (¬ ∀ z, z ∈ ([297,254,1,2] : List Int) ↔ z ∈ ([297,254,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([297,254,1,2] : List Int) ([297,254,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0184
theorem StreamProof.Lists.case_0185 : StreamQ.polarity false (¬ ∀ z, z ∈ ([298,1,2,336] : List Int) ↔ z ∈ ([298,1,2,336] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([298,1,2,336] : List Int) ([298,1,2,336] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0185
theorem StreamProof.Lists.case_0186 : StreamQ.polarity false (¬ ∀ z, z ∈ ([300,1,2,3,4,5,2,3] : List Int) ↔ z ∈ ([300,1,2,3,4,5,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([300,1,2,3,4,5,2,3] : List Int) ([300,1,2,3,4,5,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0186
theorem StreamProof.Lists.case_0187 : StreamQ.polarity false (¬ ∀ z, z ∈ ([301,258,350] : List Int) ↔ z ∈ ([301,258,350] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([301,258,350] : List Int) ([301,258,350] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0187
theorem StreamProof.Lists.case_0188 : StreamQ.polarity false (¬ ∀ z, z ∈ ([302,259,1,2] : List Int) ↔ z ∈ ([302,259,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([302,259,1,2] : List Int) ([302,259,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0188
theorem StreamProof.Lists.case_0189 : StreamQ.polarity false (¬ ∀ z, z ∈ ([305,263,350,300,3] : List Int) ↔ z ∈ ([305,263,350,300,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([305,263,350,300,3] : List Int) ([305,263,350,300,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0189
theorem StreamProof.Lists.case_0190 : StreamQ.polarity false (¬ ∀ z, z ∈ ([307,265,304] : List Int) ↔ z ∈ ([307,265,304] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([307,265,304] : List Int) ([307,265,304] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0190
theorem StreamProof.Lists.case_0191 : StreamQ.polarity false (¬ ∀ z, z ∈ ([312,1,2,3,4,5] : List Int) ↔ z ∈ ([312,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([312,1,2,3,4,5] : List Int) ([312,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0191
theorem StreamProof.Lists.case_0192 : StreamQ.polarity false (¬ ∀ z, z ∈ ([313,272,1,1,31] : List Int) ↔ z ∈ ([313,272,1,1,31] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([313,272,1,1,31] : List Int) ([313,272,1,1,31] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0192
theorem StreamProof.Lists.case_0193 : StreamQ.polarity false (¬ ∀ z, z ∈ ([315,273,322,322,311] : List Int) ↔ z ∈ ([315,273,322,322,311] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([315,273,322,322,311] : List Int) ([315,273,322,322,311] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0193
theorem StreamProof.Lists.case_0194 : StreamQ.polarity false (¬ ∀ z, z ∈ ([316,271,322,322] : List Int) ↔ z ∈ ([316,271,322,322] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([316,271,322,322] : List Int) ([316,271,322,322] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0194
theorem StreamProof.Lists.case_0195 : StreamQ.polarity false (¬ ∀ z, z ∈ ([317,274,322,322] : List Int) ↔ z ∈ ([317,274,322,322] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([317,274,322,322] : List Int) ([317,274,322,322] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0195
theorem StreamProof.Lists.case_0196 : StreamQ.polarity false (¬ ∀ z, z ∈ ([318,275,319] : List Int) ↔ z ∈ ([318,275,319] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([318,275,319] : List Int) ([318,275,319] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0196
theorem StreamProof.Lists.case_0197 : StreamQ.polarity false (¬ ∀ z, z ∈ ([319,276,1,318,287,1,2,3] : List Int) ↔ z ∈ ([319,276,1,318,287,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([319,276,1,318,287,1,2,3] : List Int) ([319,276,1,318,287,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0197
theorem StreamProof.Lists.case_0198 : StreamQ.polarity false (¬ ∀ z, z ∈ ([325,280,1,2,3,4,5] : List Int) ↔ z ∈ ([325,280,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([325,280,1,2,3,4,5] : List Int) ([325,280,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0198
theorem StreamProof.Lists.case_0199 : StreamQ.polarity false (¬ ∀ z, z ∈ ([326,27,27,40,40,43,45,11,11] : List Int) ↔ z ∈ ([326,27,27,40,40,43,45,11,11] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([326,27,27,40,40,43,45,11,11] : List Int) ([326,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0199
theorem StreamProof.Lists.case_0200 : StreamQ.polarity false (¬ ∀ z, z ∈ ([327,27,27,40,40,43,45,11,11] : List Int) ↔ z ∈ ([327,27,27,40,40,43,45,11,11] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([327,27,27,40,40,43,45,11,11] : List Int) ([327,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0200
theorem StreamProof.Lists.case_0201 : StreamQ.polarity false (¬ ∀ z, z ∈ ([332,27,27,40,40,43,45,11,11] : List Int) ↔ z ∈ ([332,27,27,40,40,43,45,11,11] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([332,27,27,40,40,43,45,11,11] : List Int) ([332,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0201
theorem StreamProof.Lists.case_0202 : StreamQ.polarity false (¬ ∀ z, z ∈ ([334,27,27,40,40,43,45,11,11] : List Int) ↔ z ∈ ([334,27,27,40,40,43,45,11,11] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([334,27,27,40,40,43,45,11,11] : List Int) ([334,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0202
theorem StreamProof.Lists.case_0203 : StreamQ.polarity false (¬ ∀ z, z ∈ ([338,285,1,5,2] : List Int) ↔ z ∈ ([338,285,1,5,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([338,285,1,5,2] : List Int) ([338,285,1,5,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0203
theorem StreamProof.Lists.case_0204 : StreamQ.polarity false (¬ ∀ z, z ∈ ([343,291,8,1965] : List Int) ↔ z ∈ ([343,291,8,1965] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([343,291,8,1965] : List Int) ([343,291,8,1965] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0204
theorem StreamProof.Lists.case_0205 : StreamQ.polarity false (¬ ∀ z, z ∈ ([346,296,1,2,15,1958,1] : List Int) ↔ z ∈ ([346,296,1,2,15,1958,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([346,296,1,2,15,1958,1] : List Int) ([346,296,1,2,15,1958,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0205
theorem StreamProof.Lists.case_0206 : StreamQ.polarity false (¬ ∀ z, z ∈ ([348,298,346,347,258,259,346,347] : List Int) ↔ z ∈ ([348,298,346,347,258,259,346,347] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([348,298,346,347,258,259,346,347] : List Int) ([348,298,346,347,258,259,346,347] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0206
theorem StreamProof.Lists.case_0207 : StreamQ.polarity false (¬ ∀ z, z ∈ ([351,307,1,1958] : List Int) ↔ z ∈ ([351,307,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([351,307,1,1958] : List Int) ([351,307,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0207
theorem StreamProof.Lists.case_0208 : StreamQ.polarity false (¬ ∀ z, z ∈ ([352,308,1,2,5,3,3,4,40] : List Int) ↔ z ∈ ([352,308,1,2,5,3,3,4,40] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([352,308,1,2,5,3,3,4,40] : List Int) ([352,308,1,2,5,3,3,4,40] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0208
theorem StreamProof.Lists.case_0209 : StreamQ.polarity false (¬ ∀ z, z ∈ ([353,48,7,311,312,2,352,354] : List Int) ↔ z ∈ ([353,48,7,311,312,2,352,354] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([353,48,7,311,312,2,352,354] : List Int) ([353,48,7,311,312,2,352,354] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0209
theorem StreamProof.Lists.case_0210 : StreamQ.polarity false (¬ ∀ z, z ∈ ([36,30,34,35] : List Int) ↔ z ∈ ([36,30,34,35] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([36,30,34,35] : List Int) ([36,30,34,35] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0210
theorem StreamProof.Lists.case_0211 : StreamQ.polarity false (¬ ∀ z, z ∈ ([38,32,1,2,39,44,3,39,44,4] : List Int) ↔ z ∈ ([38,32,1,2,39,44,3,39,44,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([38,32,1,2,39,44,3,39,44,4] : List Int) ([38,32,1,2,39,44,3,39,44,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0211
theorem StreamProof.Lists.case_0212 : StreamQ.polarity false (¬ ∀ z, z ∈ ([39,33,1,2] : List Int) ↔ z ∈ ([39,33,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([39,33,1,2] : List Int) ([39,33,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0212
theorem StreamProof.Lists.case_0213 : StreamQ.polarity false (¬ ∀ z, z ∈ ([4,1,3,6,2,3,4] : List Int) ↔ z ∈ ([4,1,3,6,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([4,1,3,6,2,3,4] : List Int) ([4,1,3,6,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0213
theorem StreamProof.Lists.case_0214 : StreamQ.polarity false (¬ ∀ z, z ∈ ([40,34,1,39,2,1,39,39,3,1] : List Int) ↔ z ∈ ([40,34,1,39,2,1,39,39,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([40,34,1,39,2,1,39,39,3,1] : List Int) ([40,34,1,39,2,1,39,39,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0214
theorem StreamProof.Lists.case_0215 : StreamQ.polarity false (¬ ∀ z, z ∈ ([41,35,39] : List Int) ↔ z ∈ ([41,35,39] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([41,35,39] : List Int) ([41,35,39] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0215
theorem StreamProof.Lists.case_0216 : StreamQ.polarity false (¬ ∀ z, z ∈ ([42,36,43,2,39] : List Int) ↔ z ∈ ([42,36,43,2,39] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([42,36,43,2,39] : List Int) ([42,36,43,2,39] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0216
theorem StreamProof.Lists.case_0217 : StreamQ.polarity false (¬ ∀ z, z ∈ ([45,39,1,2,3,4] : List Int) ↔ z ∈ ([45,39,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([45,39,1,2,3,4] : List Int) ([45,39,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0217
theorem StreamProof.Lists.case_0218 : StreamQ.polarity false (¬ ∀ z, z ∈ ([46,40,45] : List Int) ↔ z ∈ ([46,40,45] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([46,40,45] : List Int) ([46,40,45] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0218
theorem StreamProof.Lists.case_0219 : StreamQ.polarity false (¬ ∀ z, z ∈ ([49,43,54] : List Int) ↔ z ∈ ([49,43,54] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([49,43,54] : List Int) ([49,43,54] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0219
theorem StreamProof.Lists.case_0220 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,1,2,3] : List Int) ↔ z ∈ ([5,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,1,2,3] : List Int) ([5,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0220
theorem StreamProof.Lists.case_0221 : StreamQ.polarity false (¬ ∀ z, z ∈ ([50,44,1,2,39,2,54] : List Int) ↔ z ∈ ([50,44,1,2,39,2,54] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([50,44,1,2,39,2,54] : List Int) ([50,44,1,2,39,2,54] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0221
theorem StreamProof.Lists.case_0222 : StreamQ.polarity false (¬ ∀ z, z ∈ ([52,46,1,2] : List Int) ↔ z ∈ ([52,46,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([52,46,1,2] : List Int) ([52,46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0222
theorem StreamProof.Lists.case_0223 : StreamQ.polarity false (¬ ∀ z, z ∈ ([53,47,1,2] : List Int) ↔ z ∈ ([53,47,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([53,47,1,2] : List Int) ([53,47,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0223
theorem StreamProof.Lists.case_0224 : StreamQ.polarity false (¬ ∀ z, z ∈ ([55,294,54] : List Int) ↔ z ∈ ([55,294,54] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([55,294,54] : List Int) ([55,294,54] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0224
theorem StreamProof.Lists.case_0225 : StreamQ.polarity false (¬ ∀ z, z ∈ ([58,51,1,2] : List Int) ↔ z ∈ ([58,51,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([58,51,1,2] : List Int) ([58,51,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0225
theorem StreamProof.Lists.case_0226 : StreamQ.polarity false (¬ ∀ z, z ∈ ([59,52,1,2,1] : List Int) ↔ z ∈ ([59,52,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([59,52,1,2,1] : List Int) ([59,52,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0226
theorem StreamProof.Lists.case_0227 : StreamQ.polarity false (¬ ∀ z, z ∈ ([60,53,59,1] : List Int) ↔ z ∈ ([60,53,59,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([60,53,59,1] : List Int) ([60,53,59,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0227
theorem StreamProof.Lists.case_0228 : StreamQ.polarity false (¬ ∀ z, z ∈ ([61,54,56] : List Int) ↔ z ∈ ([61,54,56] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([61,54,56] : List Int) ([61,54,56] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0228
theorem StreamProof.Lists.case_0229 : StreamQ.polarity false (¬ ∀ z, z ∈ ([62,55,51,54] : List Int) ↔ z ∈ ([62,55,51,54] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([62,55,51,54] : List Int) ([62,55,51,54] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0229
theorem StreamProof.Lists.case_0230 : StreamQ.polarity false (¬ ∀ z, z ∈ ([63,56,1,2] : List Int) ↔ z ∈ ([63,56,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([63,56,1,2] : List Int) ([63,56,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0230
theorem StreamProof.Lists.case_0231 : StreamQ.polarity false (¬ ∀ z, z ∈ ([67,61,29,1,2,3,4] : List Int) ↔ z ∈ ([67,61,29,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([67,61,29,1,2,3,4] : List Int) ([67,61,29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0231
theorem StreamProof.Lists.case_0232 : StreamQ.polarity false (¬ ∀ z, z ∈ ([69,4,5] : List Int) ↔ z ∈ ([69,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([69,4,5] : List Int) ([69,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0232
theorem StreamProof.Lists.case_0233 : StreamQ.polarity false (¬ ∀ z, z ∈ ([70,258,259,260] : List Int) ↔ z ∈ ([70,258,259,260] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([70,258,259,260] : List Int) ([70,258,259,260] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0233
theorem StreamProof.Lists.case_0234 : StreamQ.polarity false (¬ ∀ z, z ∈ ([71,36,240] : List Int) ↔ z ∈ ([71,36,240] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([71,36,240] : List Int) ([71,36,240] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0234
theorem StreamProof.Lists.case_0235 : StreamQ.polarity false (¬ ∀ z, z ∈ ([72,64,1,33] : List Int) ↔ z ∈ ([72,64,1,33] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([72,64,1,33] : List Int) ([72,64,1,33] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0235
theorem StreamProof.Lists.case_0236 : StreamQ.polarity false (¬ ∀ z, z ∈ ([74,66,76] : List Int) ↔ z ∈ ([74,66,76] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([74,66,76] : List Int) ([74,66,76] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0236
theorem StreamProof.Lists.case_0237 : StreamQ.polarity false (¬ ∀ z, z ∈ ([75,60,67] : List Int) ↔ z ∈ ([75,60,67] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([75,60,67] : List Int) ([75,60,67] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0237
theorem StreamProof.Lists.case_0238 : StreamQ.polarity false (¬ ∀ z, z ∈ ([76,4,5,74] : List Int) ↔ z ∈ ([76,4,5,74] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([76,4,5,74] : List Int) ([76,4,5,74] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0238
theorem StreamProof.Lists.case_0239 : StreamQ.polarity false (¬ ∀ z, z ∈ ([77,62,1,2,1,3,20,2,4] : List Int) ↔ z ∈ ([77,62,1,2,1,3,20,2,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([77,62,1,2,1,3,20,2,4] : List Int) ([77,62,1,2,1,3,20,2,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0239

theorem StreamProof.Lists.case_0240 : StreamQ.polarity false (¬ ∀ z, z ∈ ([79,63,3,4,1,2,1,3,4,5] : List Int) ↔ z ∈ ([79,63,3,4,1,2,1,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([79,63,3,4,1,2,1,3,4,5] : List Int) ([79,63,3,4,1,2,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0240
theorem StreamProof.Lists.case_0241 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,3,2,2] : List Int) ↔ z ∈ ([8,3,2,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,3,2,2] : List Int) ([8,3,2,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0241
theorem StreamProof.Lists.case_0242 : StreamQ.polarity false (¬ ∀ z, z ∈ ([81,65,1,2,1,3,2] : List Int) ↔ z ∈ ([81,65,1,2,1,3,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([81,65,1,2,1,3,2] : List Int) ([81,65,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0242
theorem StreamProof.Lists.case_0243 : StreamQ.polarity false (¬ ∀ z, z ∈ ([85,31,1,2,1,86] : List Int) ↔ z ∈ ([85,31,1,2,1,86] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([85,31,1,2,1,86] : List Int) ([85,31,1,2,1,86] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0243
theorem StreamProof.Lists.case_0244 : StreamQ.polarity false (¬ ∀ z, z ∈ ([88,30,1,2,3] : List Int) ↔ z ∈ ([88,30,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([88,30,1,2,3] : List Int) ([88,30,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0244
theorem StreamProof.Lists.case_0245 : StreamQ.polarity false (¬ ∀ z, z ∈ ([89,32,82,87] : List Int) ↔ z ∈ ([89,32,82,87] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([89,32,82,87] : List Int) ([89,32,82,87] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0245
theorem StreamProof.Lists.case_0246 : StreamQ.polarity false (¬ ∀ z, z ∈ ([91,71,1,90,2,1] : List Int) ↔ z ∈ ([91,71,1,90,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([91,71,1,90,2,1] : List Int) ([91,71,1,90,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0246
theorem StreamProof.Lists.case_0247 : StreamQ.polarity false (¬ ∀ z, z ∈ ([92,72,91,1,1,1958] : List Int) ↔ z ∈ ([92,72,91,1,1,1958] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([92,72,91,1,1,1958] : List Int) ([92,72,91,1,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0247
theorem StreamProof.Lists.case_0248 : StreamQ.polarity false (¬ ∀ z, z ∈ ([96,76,1,2,1,3,1] : List Int) ↔ z ∈ ([96,76,1,2,1,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([96,76,1,2,1,3,1] : List Int) ([96,76,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0248
theorem StreamProof.Lists.case_0249 : StreamQ.polarity false (¬ ∀ z, z ∈ ([12,1,2,3] : List Int) ↔ z ∈ ([12,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([12,1,2,3] : List Int) ([12,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0249
theorem StreamProof.Lists.case_0250 : StreamQ.polarity false (¬ ∀ z, z ∈ ([13,1,2,3] : List Int) ↔ z ∈ ([13,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([13,1,2,3] : List Int) ([13,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0250
theorem StreamProof.Lists.case_0251 : StreamQ.polarity false (¬ ∀ z, z ∈ ([14,1,2] : List Int) ↔ z ∈ ([14,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([14,1,2] : List Int) ([14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0251
theorem StreamProof.Lists.case_0252 : StreamQ.polarity false (¬ ∀ z, z ∈ ([15,1,2,3,4,5,6] : List Int) ↔ z ∈ ([15,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([15,1,2,3,4,5,6] : List Int) ([15,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0252
theorem StreamProof.Lists.case_0253 : StreamQ.polarity false (¬ ∀ z, z ∈ ([16,1,2] : List Int) ↔ z ∈ ([16,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,1,2] : List Int) ([16,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0253
theorem StreamProof.Lists.case_0254 : StreamQ.polarity false (¬ ∀ z, z ∈ ([18,1,2,3,4] : List Int) ↔ z ∈ ([18,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([18,1,2,3,4] : List Int) ([18,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0254
theorem StreamProof.Lists.case_0255 : StreamQ.polarity false (¬ ∀ z, z ∈ ([19,1,2,3] : List Int) ↔ z ∈ ([19,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([19,1,2,3] : List Int) ([19,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0255
theorem StreamProof.Lists.case_0256 : StreamQ.polarity false (¬ ∀ z, z ∈ ([2,1,2,3,4,5,6,7] : List Int) ↔ z ∈ ([2,1,2,3,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([2,1,2,3,4,5,6,7] : List Int) ([2,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0256
theorem StreamProof.Lists.case_0257 : StreamQ.polarity false (¬ ∀ z, z ∈ ([20,1,2] : List Int) ↔ z ∈ ([20,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([20,1,2] : List Int) ([20,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0257
theorem StreamProof.Lists.case_0258 : StreamQ.polarity false (¬ ∀ z, z ∈ ([21,1,2,3] : List Int) ↔ z ∈ ([21,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([21,1,2,3] : List Int) ([21,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0258
theorem StreamProof.Lists.case_0259 : StreamQ.polarity false (¬ ∀ z, z ∈ ([22,1,2] : List Int) ↔ z ∈ ([22,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([22,1,2] : List Int) ([22,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0259
theorem StreamProof.Lists.case_0260 : StreamQ.polarity false (¬ ∀ z, z ∈ ([23,1,2,3,4,5,6] : List Int) ↔ z ∈ ([23,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([23,1,2,3,4,5,6] : List Int) ([23,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0260
theorem StreamProof.Lists.case_0261 : StreamQ.polarity false (¬ ∀ z, z ∈ ([24,1,2] : List Int) ↔ z ∈ ([24,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([24,1,2] : List Int) ([24,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0261
theorem StreamProof.Lists.case_0262 : StreamQ.polarity false (¬ ∀ z, z ∈ ([25,1,2] : List Int) ↔ z ∈ ([25,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([25,1,2] : List Int) ([25,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0262
theorem StreamProof.Lists.case_0263 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,1,2] : List Int) ↔ z ∈ ([26,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,1,2] : List Int) ([26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0263
theorem StreamProof.Lists.case_0264 : StreamQ.polarity false (¬ ∀ z, z ∈ ([27,1,2,3,4] : List Int) ↔ z ∈ ([27,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([27,1,2,3,4] : List Int) ([27,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0264
theorem StreamProof.Lists.case_0265 : StreamQ.polarity false (¬ ∀ z, z ∈ ([28,1,2] : List Int) ↔ z ∈ ([28,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([28,1,2] : List Int) ([28,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0265
theorem StreamProof.Lists.case_0266 : StreamQ.polarity false (¬ ∀ z, z ∈ ([29,1,2,3,4] : List Int) ↔ z ∈ ([29,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([29,1,2,3,4] : List Int) ([29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0266
theorem StreamProof.Lists.case_0267 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,1,2] : List Int) ↔ z ∈ ([3,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,1,2] : List Int) ([3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0267
theorem StreamProof.Lists.case_0268 : StreamQ.polarity false (¬ ∀ z, z ∈ ([30,1,2,3,4] : List Int) ↔ z ∈ ([30,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([30,1,2,3,4] : List Int) ([30,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0268
theorem StreamProof.Lists.case_0269 : StreamQ.polarity false (¬ ∀ z, z ∈ ([31,1,2] : List Int) ↔ z ∈ ([31,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([31,1,2] : List Int) ([31,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0269
theorem StreamProof.Lists.case_0270 : StreamQ.polarity false (¬ ∀ z, z ∈ ([32,1,2,3] : List Int) ↔ z ∈ ([32,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([32,1,2,3] : List Int) ([32,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0270
theorem StreamProof.Lists.case_0271 : StreamQ.polarity false (¬ ∀ z, z ∈ ([33,1,2,3,4,5] : List Int) ↔ z ∈ ([33,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([33,1,2,3,4,5] : List Int) ([33,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0271
theorem StreamProof.Lists.case_0272 : StreamQ.polarity false (¬ ∀ z, z ∈ ([35,1,2,3,4] : List Int) ↔ z ∈ ([35,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([35,1,2,3,4] : List Int) ([35,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0272
theorem StreamProof.Lists.case_0273 : StreamQ.polarity false (¬ ∀ z, z ∈ ([36,1,2] : List Int) ↔ z ∈ ([36,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([36,1,2] : List Int) ([36,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0273
theorem StreamProof.Lists.case_0274 : StreamQ.polarity false (¬ ∀ z, z ∈ ([37,1,2,3] : List Int) ↔ z ∈ ([37,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([37,1,2,3] : List Int) ([37,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0274
theorem StreamProof.Lists.case_0275 : StreamQ.polarity false (¬ ∀ z, z ∈ ([39,1,2] : List Int) ↔ z ∈ ([39,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([39,1,2] : List Int) ([39,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0275
theorem StreamProof.Lists.case_0276 : StreamQ.polarity false (¬ ∀ z, z ∈ ([4,1,2,3,4] : List Int) ↔ z ∈ ([4,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([4,1,2,3,4] : List Int) ([4,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0276
theorem StreamProof.Lists.case_0277 : StreamQ.polarity false (¬ ∀ z, z ∈ ([42,1,2,3] : List Int) ↔ z ∈ ([42,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([42,1,2,3] : List Int) ([42,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0277
theorem StreamProof.Lists.case_0278 : StreamQ.polarity false (¬ ∀ z, z ∈ ([43,1,2,3,4,5,1] : List Int) ↔ z ∈ ([43,1,2,3,4,5,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([43,1,2,3,4,5,1] : List Int) ([43,1,2,3,4,5,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0278
theorem StreamProof.Lists.case_0279 : StreamQ.polarity false (¬ ∀ z, z ∈ ([44,1,2,51,3] : List Int) ↔ z ∈ ([44,1,2,51,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([44,1,2,51,3] : List Int) ([44,1,2,51,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0279
theorem StreamProof.Lists.case_0280 : StreamQ.polarity false (¬ ∀ z, z ∈ ([45,1,2] : List Int) ↔ z ∈ ([45,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([45,1,2] : List Int) ([45,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0280
theorem StreamProof.Lists.case_0281 : StreamQ.polarity false (¬ ∀ z, z ∈ ([47,1,2,3] : List Int) ↔ z ∈ ([47,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([47,1,2,3] : List Int) ([47,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0281
theorem StreamProof.Lists.case_0282 : StreamQ.polarity false (¬ ∀ z, z ∈ ([48,1,2,3] : List Int) ↔ z ∈ ([48,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([48,1,2,3] : List Int) ([48,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0282
theorem StreamProof.Lists.case_0283 : StreamQ.polarity false (¬ ∀ z, z ∈ ([49,1,2,3] : List Int) ↔ z ∈ ([49,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([49,1,2,3] : List Int) ([49,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0283
theorem StreamProof.Lists.case_0284 : StreamQ.polarity false (¬ ∀ z, z ∈ ([5,1,2,3,4,5,6] : List Int) ↔ z ∈ ([5,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([5,1,2,3,4,5,6] : List Int) ([5,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0284
theorem StreamProof.Lists.case_0285 : StreamQ.polarity false (¬ ∀ z, z ∈ ([50,1,2,3,4] : List Int) ↔ z ∈ ([50,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([50,1,2,3,4] : List Int) ([50,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0285
theorem StreamProof.Lists.case_0286 : StreamQ.polarity false (¬ ∀ z, z ∈ ([51,1,2,3,1] : List Int) ↔ z ∈ ([51,1,2,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([51,1,2,3,1] : List Int) ([51,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0286
theorem StreamProof.Lists.case_0287 : StreamQ.polarity false (¬ ∀ z, z ∈ ([52,1,2,3,4] : List Int) ↔ z ∈ ([52,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([52,1,2,3,4] : List Int) ([52,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0287
theorem StreamProof.Lists.case_0288 : StreamQ.polarity false (¬ ∀ z, z ∈ ([53,1,2] : List Int) ↔ z ∈ ([53,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([53,1,2] : List Int) ([53,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0288
theorem StreamProof.Lists.case_0289 : StreamQ.polarity false (¬ ∀ z, z ∈ ([54,1,2,3,4,5] : List Int) ↔ z ∈ ([54,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([54,1,2,3,4,5] : List Int) ([54,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0289
theorem StreamProof.Lists.case_0290 : StreamQ.polarity false (¬ ∀ z, z ∈ ([58,1,2,3,4,5,6] : List Int) ↔ z ∈ ([58,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([58,1,2,3,4,5,6] : List Int) ([58,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0290
theorem StreamProof.Lists.case_0291 : StreamQ.polarity false (¬ ∀ z, z ∈ ([59,1,2] : List Int) ↔ z ∈ ([59,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([59,1,2] : List Int) ([59,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0291
theorem StreamProof.Lists.case_0292 : StreamQ.polarity false (¬ ∀ z, z ∈ ([6,1,2,3,4,5] : List Int) ↔ z ∈ ([6,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([6,1,2,3,4,5] : List Int) ([6,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0292
theorem StreamProof.Lists.case_0293 : StreamQ.polarity false (¬ ∀ z, z ∈ ([61,1,2,3,4,5,6] : List Int) ↔ z ∈ ([61,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([61,1,2,3,4,5,6] : List Int) ([61,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0293
theorem StreamProof.Lists.case_0294 : StreamQ.polarity false (¬ ∀ z, z ∈ ([62,1,2,3,3,51] : List Int) ↔ z ∈ ([62,1,2,3,51,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([62,1,2,3,3,51] : List Int) ([62,1,2,3,51,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0294
theorem StreamProof.Lists.case_0295 : StreamQ.polarity false (¬ ∀ z, z ∈ ([63,1,2,3,17,56,4] : List Int) ↔ z ∈ ([63,1,2,3,56,17,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([63,1,2,3,17,56,4] : List Int) ([63,1,2,3,56,17,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0295
theorem StreamProof.Lists.case_0296 : StreamQ.polarity false (¬ ∀ z, z ∈ ([64,1,2,3] : List Int) ↔ z ∈ ([64,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([64,1,2,3] : List Int) ([64,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0296
theorem StreamProof.Lists.case_0297 : StreamQ.polarity false (¬ ∀ z, z ∈ ([65,1,2,3,4,5,6,7,8,9] : List Int) ↔ z ∈ ([65,1,2,3,4,5,6,7,8,9] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([65,1,2,3,4,5,6,7,8,9] : List Int) ([65,1,2,3,4,5,6,7,8,9] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0297
theorem StreamProof.Lists.case_0298 : StreamQ.polarity false (¬ ∀ z, z ∈ ([66,1,2,3,4] : List Int) ↔ z ∈ ([66,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([66,1,2,3,4] : List Int) ([66,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0298
theorem StreamProof.Lists.case_0299 : StreamQ.polarity false (¬ ∀ z, z ∈ ([67,1,2] : List Int) ↔ z ∈ ([67,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([67,1,2] : List Int) ([67,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0299
theorem StreamProof.Lists.case_0300 : StreamQ.polarity false (¬ ∀ z, z ∈ ([68,1,2,3] : List Int) ↔ z ∈ ([68,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([68,1,2,3] : List Int) ([68,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0300
theorem StreamProof.Lists.case_0301 : StreamQ.polarity false (¬ ∀ z, z ∈ ([69,1,2,3,4,5,6,7] : List Int) ↔ z ∈ ([69,1,2,3,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([69,1,2,3,4,5,6,7] : List Int) ([69,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0301
theorem StreamProof.Lists.case_0302 : StreamQ.polarity false (¬ ∀ z, z ∈ ([7,1,2] : List Int) ↔ z ∈ ([7,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([7,1,2] : List Int) ([7,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0302
theorem StreamProof.Lists.case_0303 : StreamQ.polarity false (¬ ∀ z, z ∈ ([70,1,2,3] : List Int) ↔ z ∈ ([70,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([70,1,2,3] : List Int) ([70,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0303
theorem StreamProof.Lists.case_0304 : StreamQ.polarity false (¬ ∀ z, z ∈ ([71,1,2,3,4] : List Int) ↔ z ∈ ([71,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([71,1,2,3,4] : List Int) ([71,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0304
theorem StreamProof.Lists.case_0305 : StreamQ.polarity false (¬ ∀ z, z ∈ ([72,1,2,3,4,5,6,7] : List Int) ↔ z ∈ ([72,1,2,3,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([72,1,2,3,4,5,6,7] : List Int) ([72,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0305
theorem StreamProof.Lists.case_0306 : StreamQ.polarity false (¬ ∀ z, z ∈ ([75,1,2,3,4] : List Int) ↔ z ∈ ([75,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([75,1,2,3,4] : List Int) ([75,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0306
theorem StreamProof.Lists.case_0307 : StreamQ.polarity false (¬ ∀ z, z ∈ ([76,1,2,3,4] : List Int) ↔ z ∈ ([76,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([76,1,2,3,4] : List Int) ([76,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0307
theorem StreamProof.Lists.case_0308 : StreamQ.polarity false (¬ ∀ z, z ∈ ([77,1,2,3] : List Int) ↔ z ∈ ([77,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([77,1,2,3] : List Int) ([77,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0308
theorem StreamProof.Lists.case_0309 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,1,2,3] : List Int) ↔ z ∈ ([8,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,1,2,3] : List Int) ([8,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0309
theorem StreamProof.Lists.case_0310 : StreamQ.polarity false (¬ ∀ z, z ∈ ([80,1,2,3,4] : List Int) ↔ z ∈ ([80,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([80,1,2,3,4] : List Int) ([80,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0310
theorem StreamProof.Lists.case_0311 : StreamQ.polarity false (¬ ∀ z, z ∈ ([83,1,2,3,4,5] : List Int) ↔ z ∈ ([83,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([83,1,2,3,4,5] : List Int) ([83,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0311
theorem StreamProof.Lists.case_0312 : StreamQ.polarity false (¬ ∀ z, z ∈ ([84,1,2,3,4,5] : List Int) ↔ z ∈ ([84,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([84,1,2,3,4,5] : List Int) ([84,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0312
theorem StreamProof.Lists.case_0313 : StreamQ.polarity false (¬ ∀ z, z ∈ ([85,1,2,3,4,5] : List Int) ↔ z ∈ ([85,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([85,1,2,3,4,5] : List Int) ([85,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0313
theorem StreamProof.Lists.case_0314 : StreamQ.polarity false (¬ ∀ z, z ∈ ([86,1,2] : List Int) ↔ z ∈ ([86,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([86,1,2] : List Int) ([86,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0314
theorem StreamProof.Lists.case_0315 : StreamQ.polarity false (¬ ∀ z, z ∈ ([9,1,2,3] : List Int) ↔ z ∈ ([9,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([9,1,2,3] : List Int) ([9,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0315
theorem StreamProof.Lists.case_0316 : StreamQ.polarity false (¬ ∀ z, z ∈ ([90,1,2,3,4] : List Int) ↔ z ∈ ([90,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([90,1,2,3,4] : List Int) ([90,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0316
theorem StreamProof.Lists.case_0317 : StreamQ.polarity false (¬ ∀ z, z ∈ ([91,1,2,3,4] : List Int) ↔ z ∈ ([91,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([91,1,2,3,4] : List Int) ([91,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0317
theorem StreamProof.Lists.case_0318 : StreamQ.polarity false (¬ ∀ z, z ∈ ([92,1,2,3] : List Int) ↔ z ∈ ([92,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([92,1,2,3] : List Int) ([92,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0318
theorem StreamProof.Lists.case_0319 : StreamQ.polarity false (¬ ∀ z, z ∈ ([93,7,2,5,43] : List Int) ↔ z ∈ ([93,2,7,43,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([93,7,2,5,43] : List Int) ([93,2,7,43,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0319

theorem StreamProof.Lists.case_0320 : StreamQ.polarity false (¬ ∀ z, z ∈ ([94,1,1,2026,2] : List Int) ↔ z ∈ ([94,1,2026,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([94,1,1,2026,2] : List Int) ([94,1,2026,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0320
theorem StreamProof.Lists.case_0321 : StreamQ.polarity false (¬ ∀ z, z ∈ ([96,1,2,3] : List Int) ↔ z ∈ ([96,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([96,1,2,3] : List Int) ([96,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0321
theorem StreamProof.Lists.case_0322 : StreamQ.polarity false (¬ ∀ z, z ∈ ([100,1,2,1,14,180,3] : List Int) ↔ z ∈ ([100,1,2,1,14,180,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([100,1,2,1,14,180,3] : List Int) ([100,1,2,1,14,180,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0322
theorem StreamProof.Lists.case_0323 : StreamQ.polarity true (¬ ∀ z, z ∈ ([100,1,2,1,14,180,3] : List Int) ↔ z ∈ ([100,1,66,2,1,14,180,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([100,1,2,1,14,180,3] : List Int) ([100,1,66,2,1,14,180,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0323
theorem StreamProof.Lists.case_0324 : StreamQ.polarity false (¬ ∀ z, z ∈ ([101,1,2,3,4,3] : List Int) ↔ z ∈ ([101,1,2,3,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([101,1,2,3,4,3] : List Int) ([101,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0324
theorem StreamProof.Lists.case_0325 : StreamQ.polarity false (¬ ∀ z, z ∈ ([102,1,2] : List Int) ↔ z ∈ ([102,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([102,1,2] : List Int) ([102,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0325
theorem StreamProof.Lists.case_0326 : StreamQ.polarity false (¬ ∀ z, z ∈ ([103,1,2,1,3] : List Int) ↔ z ∈ ([103,1,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([103,1,2,1,3] : List Int) ([103,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0326
theorem StreamProof.Lists.case_0327 : StreamQ.polarity true (¬ ∀ z, z ∈ ([103,1,2,1,3] : List Int) ↔ z ∈ ([103,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([103,1,2,1,3] : List Int) ([103,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0327
theorem StreamProof.Lists.case_0328 : StreamQ.polarity false (¬ ∀ z, z ∈ ([105,1,18,2,30,80] : List Int) ↔ z ∈ ([105,1,18,2,30,80] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([105,1,18,2,30,80] : List Int) ([105,1,18,2,30,80] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0328
theorem StreamProof.Lists.case_0329 : StreamQ.polarity true (¬ ∀ z, z ∈ ([105,1,18,2,30,80] : List Int) ↔ z ∈ ([105,1,6,18,2,30,80] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([105,1,18,2,30,80] : List Int) ([105,1,6,18,2,30,80] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0329
theorem StreamProof.Lists.case_0330 : StreamQ.polarity false (¬ ∀ z, z ∈ ([106,1,12,2,1,3,4] : List Int) ↔ z ∈ ([106,1,12,2,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([106,1,12,2,1,3,4] : List Int) ([106,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0330
theorem StreamProof.Lists.case_0331 : StreamQ.polarity true (¬ ∀ z, z ∈ ([106,1,12,2,1,3,4] : List Int) ↔ z ∈ ([106,1,12,2,1,3,6,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([106,1,12,2,1,3,4] : List Int) ([106,1,12,2,1,3,6,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0331
theorem StreamProof.Lists.case_0332 : StreamQ.polarity false (¬ ∀ z, z ∈ ([108,1,2,109,90,3,190,90,4] : List Int) ↔ z ∈ ([108,1,2,109,90,3,190,90,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([108,1,2,109,90,3,190,90,4] : List Int) ([108,1,2,109,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0332
theorem StreamProof.Lists.case_0333 : StreamQ.polarity true (¬ ∀ z, z ∈ ([108,1,2,109,90,3,190,90,4] : List Int) ↔ z ∈ ([108,1,2,109,90,3,109,90,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([108,1,2,109,90,3,190,90,4] : List Int) ([108,1,2,109,90,3,109,90,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0333
theorem StreamProof.Lists.case_0334 : StreamQ.polarity false (¬ ∀ z, z ∈ ([109,1,2,30] : List Int) ↔ z ∈ ([109,1,2,30] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([109,1,2,30] : List Int) ([109,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0334
theorem StreamProof.Lists.case_0335 : StreamQ.polarity false (¬ ∀ z, z ∈ ([110,1,14,2,3] : List Int) ↔ z ∈ ([110,1,14,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([110,1,14,2,3] : List Int) ([110,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0335
theorem StreamProof.Lists.case_0336 : StreamQ.polarity false (¬ ∀ z, z ∈ ([111,1,2,3,3,4,5] : List Int) ↔ z ∈ ([111,1,2,3,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([111,1,2,3,3,4,5] : List Int) ([111,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0336
theorem StreamProof.Lists.case_0337 : StreamQ.polarity true (¬ ∀ z, z ∈ ([111,1,2,3,3,4,5] : List Int) ↔ z ∈ ([111,1,2,3,3,4,74,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([111,1,2,3,3,4,5] : List Int) ([111,1,2,3,3,4,74,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0337
theorem StreamProof.Lists.case_0338 : StreamQ.polarity false (¬ ∀ z, z ∈ ([112,1,2] : List Int) ↔ z ∈ ([112,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([112,1,2] : List Int) ([112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0338
theorem StreamProof.Lists.case_0339 : StreamQ.polarity false (¬ ∀ z, z ∈ ([114,1,2] : List Int) ↔ z ∈ ([114,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([114,1,2] : List Int) ([114,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0339
theorem StreamProof.Lists.case_0340 : StreamQ.polarity false (¬ ∀ z, z ∈ ([116,1,2] : List Int) ↔ z ∈ ([116,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([116,1,2] : List Int) ([116,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0340
theorem StreamProof.Lists.case_0341 : StreamQ.polarity false (¬ ∀ z, z ∈ ([118,1,2] : List Int) ↔ z ∈ ([118,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([118,1,2] : List Int) ([118,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0341
theorem StreamProof.Lists.case_0342 : StreamQ.polarity false (¬ ∀ z, z ∈ ([12,1,2] : List Int) ↔ z ∈ ([12,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([12,1,2] : List Int) ([12,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0342
theorem StreamProof.Lists.case_0343 : StreamQ.polarity false (¬ ∀ z, z ∈ ([121,1,2,3] : List Int) ↔ z ∈ ([121,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([121,1,2,3] : List Int) ([121,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0343
theorem StreamProof.Lists.case_0344 : StreamQ.polarity false (¬ ∀ z, z ∈ ([122,1,2,20,30,3,1,4] : List Int) ↔ z ∈ ([122,1,2,20,30,3,1,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([122,1,2,20,30,3,1,4] : List Int) ([122,1,2,20,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0344
theorem StreamProof.Lists.case_0345 : StreamQ.polarity true (¬ ∀ z, z ∈ ([122,1,2,20,30,3,1,4] : List Int) ↔ z ∈ ([122,1,2,30,3,1,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([122,1,2,20,30,3,1,4] : List Int) ([122,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0345
theorem StreamProof.Lists.case_0346 : StreamQ.polarity false (¬ ∀ z, z ∈ ([127,1,2] : List Int) ↔ z ∈ ([127,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([127,1,2] : List Int) ([127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0346
theorem StreamProof.Lists.case_0347 : StreamQ.polarity false (¬ ∀ z, z ∈ ([128,1,2,3,3,30] : List Int) ↔ z ∈ ([128,1,2,3,3,30] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([128,1,2,3,3,30] : List Int) ([128,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0347
theorem StreamProof.Lists.case_0348 : StreamQ.polarity false (¬ ∀ z, z ∈ ([128,1,2,3,3,30] : List Int) ↔ z ∈ ([128,1,2,3,30] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([128,1,2,3,3,30] : List Int) ([128,1,2,3,30] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0348
theorem StreamProof.Lists.case_0349 : StreamQ.polarity false (¬ ∀ z, z ∈ ([130,1,2,3,4,3] : List Int) ↔ z ∈ ([130,1,2,3,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([130,1,2,3,4,3] : List Int) ([130,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0349
theorem StreamProof.Lists.case_0350 : StreamQ.polarity true (¬ ∀ z, z ∈ ([130,1,2,3,4,3] : List Int) ↔ z ∈ ([130,1,2,3,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([130,1,2,3,4,3] : List Int) ([130,1,2,3,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0350
theorem StreamProof.Lists.case_0351 : StreamQ.polarity false (¬ ∀ z, z ∈ ([131,1,2,3,2] : List Int) ↔ z ∈ ([131,1,2,3,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([131,1,2,3,2] : List Int) ([131,1,2,3,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0351
theorem StreamProof.Lists.case_0352 : StreamQ.polarity false (¬ ∀ z, z ∈ ([132,1,2] : List Int) ↔ z ∈ ([132,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([132,1,2] : List Int) ([132,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0352
theorem StreamProof.Lists.case_0353 : StreamQ.polarity false (¬ ∀ z, z ∈ ([133,1,2,3] : List Int) ↔ z ∈ ([133,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([133,1,2,3] : List Int) ([133,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0353
theorem StreamProof.Lists.case_0354 : StreamQ.polarity false (¬ ∀ z, z ∈ ([136,1,2] : List Int) ↔ z ∈ ([136,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([136,1,2] : List Int) ([136,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0354
theorem StreamProof.Lists.case_0355 : StreamQ.polarity false (¬ ∀ z, z ∈ ([140,1,2,3,4,3] : List Int) ↔ z ∈ ([140,1,2,3,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([140,1,2,3,4,3] : List Int) ([140,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0355
theorem StreamProof.Lists.case_0356 : StreamQ.polarity false (¬ ∀ z, z ∈ ([141,1,2] : List Int) ↔ z ∈ ([141,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([141,1,2] : List Int) ([141,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0356
theorem StreamProof.Lists.case_0357 : StreamQ.polarity false (¬ ∀ z, z ∈ ([143,1,2,1,1,3,4,5] : List Int) ↔ z ∈ ([143,1,2,1,1,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([143,1,2,1,1,3,4,5] : List Int) ([143,1,2,1,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0357
theorem StreamProof.Lists.case_0358 : StreamQ.polarity false (¬ ∀ z, z ∈ ([144,1,2,142,143] : List Int) ↔ z ∈ ([144,1,2,142,143] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([144,1,2,142,143] : List Int) ([144,1,2,142,143] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0358
theorem StreamProof.Lists.case_0359 : StreamQ.polarity false (¬ ∀ z, z ∈ ([145,1,2,3] : List Int) ↔ z ∈ ([145,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([145,1,2,3] : List Int) ([145,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0359
theorem StreamProof.Lists.case_0360 : StreamQ.polarity false (¬ ∀ z, z ∈ ([147,1,44,2,4,146,2,44,2,5] : List Int) ↔ z ∈ ([147,1,44,2,4,146,2,44,2,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([147,1,44,2,4,146,2,44,2,5] : List Int) ([147,1,44,2,4,146,2,44,2,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0360
theorem StreamProof.Lists.case_0361 : StreamQ.polarity false (¬ ∀ z, z ∈ ([15,1,2,3] : List Int) ↔ z ∈ ([15,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([15,1,2,3] : List Int) ([15,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0361
theorem StreamProof.Lists.case_0362 : StreamQ.polarity false (¬ ∀ z, z ∈ ([151,1,2,3,4] : List Int) ↔ z ∈ ([151,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([151,1,2,3,4] : List Int) ([151,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0362
theorem StreamProof.Lists.case_0363 : StreamQ.polarity false (¬ ∀ z, z ∈ ([152,1,2,1] : List Int) ↔ z ∈ ([152,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([152,1,2,1] : List Int) ([152,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0363
theorem StreamProof.Lists.case_0364 : StreamQ.polarity false (¬ ∀ z, z ∈ ([154,1,2] : List Int) ↔ z ∈ ([154,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([154,1,2] : List Int) ([154,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0364
theorem StreamProof.Lists.case_0365 : StreamQ.polarity false (¬ ∀ z, z ∈ ([158,1,47,1,2,1,3] : List Int) ↔ z ∈ ([158,1,47,1,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,47,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0365
theorem StreamProof.Lists.case_0366 : StreamQ.polarity true (¬ ∀ z, z ∈ ([158,1,47,1,2,1,3] : List Int) ↔ z ∈ ([158,1,147,1,2,1,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,147,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0366
theorem StreamProof.Lists.case_0367 : StreamQ.polarity true (¬ ∀ z, z ∈ ([158,1,47,1,2,1,3] : List Int) ↔ z ∈ ([158,1,47,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,47,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0367
theorem StreamProof.Lists.case_0368 : StreamQ.polarity false (¬ ∀ z, z ∈ ([159,1,2,90,3,139] : List Int) ↔ z ∈ ([159,1,2,90,3,139] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([159,1,2,90,3,139] : List Int) ([159,1,2,90,3,139] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0368
theorem StreamProof.Lists.case_0369 : StreamQ.polarity false (¬ ∀ z, z ∈ ([16,1,2,1] : List Int) ↔ z ∈ ([16,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,1,2,1] : List Int) ([16,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0369
theorem StreamProof.Lists.case_0370 : StreamQ.polarity true (¬ ∀ z, z ∈ ([16,1,2,1] : List Int) ↔ z ∈ ([16,1,2,1,10] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([16,1,2,1] : List Int) ([16,1,2,1,10] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0370
theorem StreamProof.Lists.case_0371 : StreamQ.polarity false (¬ ∀ z, z ∈ ([162,1,2,3] : List Int) ↔ z ∈ ([162,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([162,1,2,3] : List Int) ([162,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0371
theorem StreamProof.Lists.case_0372 : StreamQ.polarity false (¬ ∀ z, z ∈ ([163,76,221,1] : List Int) ↔ z ∈ ([163,76,221,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([163,76,221,1] : List Int) ([163,76,221,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0372
theorem StreamProof.Lists.case_0373 : StreamQ.polarity true (¬ ∀ z, z ∈ ([163,76,221,1] : List Int) ↔ z ∈ ([163,76,22,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([163,76,221,1] : List Int) ([163,76,22,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0373
theorem StreamProof.Lists.case_0374 : StreamQ.polarity false (¬ ∀ z, z ∈ ([165,1,2,3,4,5,6] : List Int) ↔ z ∈ ([165,1,2,3,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([165,1,2,3,4,5,6] : List Int) ([165,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0374
theorem StreamProof.Lists.case_0375 : StreamQ.polarity false (¬ ∀ z, z ∈ ([168,1,2,3] : List Int) ↔ z ∈ ([168,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([168,1,2,3] : List Int) ([168,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0375
theorem StreamProof.Lists.case_0376 : StreamQ.polarity false (¬ ∀ z, z ∈ ([169,1,167,6,2,3] : List Int) ↔ z ∈ ([169,1,167,6,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([169,1,167,6,2,3] : List Int) ([169,1,167,6,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0376
theorem StreamProof.Lists.case_0377 : StreamQ.polarity false (¬ ∀ z, z ∈ ([170,167,168,169] : List Int) ↔ z ∈ ([170,167,168,169] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([170,167,168,169] : List Int) ([170,167,168,169] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0377
theorem StreamProof.Lists.case_0378 : StreamQ.polarity true (¬ ∀ z, z ∈ ([170,167,168,169] : List Int) ↔ z ∈ ([170,168,169] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([170,167,168,169] : List Int) ([170,168,169] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0378
theorem StreamProof.Lists.case_0379 : StreamQ.polarity false (¬ ∀ z, z ∈ ([172,1,2] : List Int) ↔ z ∈ ([172,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([172,1,2] : List Int) ([172,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0379
theorem StreamProof.Lists.case_0380 : StreamQ.polarity true (¬ ∀ z, z ∈ ([172,1,2] : List Int) ↔ z ∈ ([172,1,110,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([172,1,2] : List Int) ([172,1,110,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0380
theorem StreamProof.Lists.case_0381 : StreamQ.polarity false (¬ ∀ z, z ∈ ([174,1,2,3,4,5,6,7,8,2] : List Int) ↔ z ∈ ([174,1,2,3,4,5,6,7,8,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([174,1,2,3,4,5,6,7,8,2] : List Int) ([174,1,2,3,4,5,6,7,8,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0381
theorem StreamProof.Lists.case_0382 : StreamQ.polarity false (¬ ∀ z, z ∈ ([175,1,174,4,2] : List Int) ↔ z ∈ ([175,1,174,4,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([175,1,174,4,2] : List Int) ([175,1,174,4,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0382
theorem StreamProof.Lists.case_0383 : StreamQ.polarity false (¬ ∀ z, z ∈ ([176,1,12,70,2,3] : List Int) ↔ z ∈ ([176,1,12,70,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([176,1,12,70,2,3] : List Int) ([176,1,12,70,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0383
theorem StreamProof.Lists.case_0384 : StreamQ.polarity true (¬ ∀ z, z ∈ ([176,1,12,70,2,3] : List Int) ↔ z ∈ ([176,1,70,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([176,1,12,70,2,3] : List Int) ([176,1,70,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0384
theorem StreamProof.Lists.case_0385 : StreamQ.polarity false (¬ ∀ z, z ∈ ([177,1,2,3,1] : List Int) ↔ z ∈ ([177,1,2,3,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([177,1,2,3,1] : List Int) ([177,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0385
theorem StreamProof.Lists.case_0386 : StreamQ.polarity false (¬ ∀ z, z ∈ ([179,1,2,3,5,4,5,6,7] : List Int) ↔ z ∈ ([179,1,2,3,5,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([179,1,2,3,5,4,5,6,7] : List Int) ([179,1,2,3,5,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0386
theorem StreamProof.Lists.case_0387 : StreamQ.polarity false (¬ ∀ z, z ∈ ([181,1,2,3,4,5] : List Int) ↔ z ∈ ([181,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([181,1,2,3,4,5] : List Int) ([181,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0387
theorem StreamProof.Lists.case_0388 : StreamQ.polarity false (¬ ∀ z, z ∈ ([182,1,2,3,4,5] : List Int) ↔ z ∈ ([182,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([182,1,2,3,4,5] : List Int) ([182,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0388
theorem StreamProof.Lists.case_0389 : StreamQ.polarity false (¬ ∀ z, z ∈ ([184,1,2,3,4] : List Int) ↔ z ∈ ([184,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([184,1,2,3,4] : List Int) ([184,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0389
theorem StreamProof.Lists.case_0390 : StreamQ.polarity false (¬ ∀ z, z ∈ ([185,1,2,3,4] : List Int) ↔ z ∈ ([185,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([185,1,2,3,4] : List Int) ([185,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0390
theorem StreamProof.Lists.case_0391 : StreamQ.polarity false (¬ ∀ z, z ∈ ([186,1,2] : List Int) ↔ z ∈ ([186,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([186,1,2] : List Int) ([186,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0391
theorem StreamProof.Lists.case_0392 : StreamQ.polarity false (¬ ∀ z, z ∈ ([187,1,2,3] : List Int) ↔ z ∈ ([187,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([187,1,2,3] : List Int) ([187,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0392
theorem StreamProof.Lists.case_0393 : StreamQ.polarity false (¬ ∀ z, z ∈ ([190,1,2] : List Int) ↔ z ∈ ([190,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([190,1,2] : List Int) ([190,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0393
theorem StreamProof.Lists.case_0394 : StreamQ.polarity false (¬ ∀ z, z ∈ ([193,1,2,3,4,5,60,6,59,1] : List Int) ↔ z ∈ ([193,1,2,3,4,5,60,6,59,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([193,1,2,3,4,5,60,6,59,1] : List Int) ([193,1,2,3,4,5,60,6,59,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0394
theorem StreamProof.Lists.case_0395 : StreamQ.polarity false (¬ ∀ z, z ∈ ([194,1,2,3] : List Int) ↔ z ∈ ([194,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([194,1,2,3] : List Int) ([194,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0395
theorem StreamProof.Lists.case_0396 : StreamQ.polarity false (¬ ∀ z, z ∈ ([195,1,2,3,1,4,5,6] : List Int) ↔ z ∈ ([195,1,2,3,1,4,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([195,1,2,3,1,4,5,6] : List Int) ([195,1,2,3,1,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0396
theorem StreamProof.Lists.case_0397 : StreamQ.polarity false (¬ ∀ z, z ∈ ([197,1,2,3,4] : List Int) ↔ z ∈ ([197,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([197,1,2,3,4] : List Int) ([197,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0397
theorem StreamProof.Lists.case_0398 : StreamQ.polarity false (¬ ∀ z, z ∈ ([199,1,2,3,4,5,6,7,8] : List Int) ↔ z ∈ ([199,1,2,3,4,5,6,7,8] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([199,1,2,3,4,5,6,7,8] : List Int) ([199,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0398
theorem StreamProof.Lists.case_0399 : StreamQ.polarity false (¬ ∀ z, z ∈ ([200,1,2] : List Int) ↔ z ∈ ([200,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([200,1,2] : List Int) ([200,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0399

theorem StreamProof.Lists.case_0400 : StreamQ.polarity false (¬ ∀ z, z ∈ ([201,1,2,3,2,4,2,3] : List Int) ↔ z ∈ ([201,1,2,3,2,4,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([201,1,2,3,2,4,2,3] : List Int) ([201,1,2,3,2,4,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0400
theorem StreamProof.Lists.case_0401 : StreamQ.polarity false (¬ ∀ z, z ∈ ([202,1,2] : List Int) ↔ z ∈ ([202,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([202,1,2] : List Int) ([202,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0401
theorem StreamProof.Lists.case_0402 : StreamQ.polarity false (¬ ∀ z, z ∈ ([203,1,2,3] : List Int) ↔ z ∈ ([203,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([203,1,2,3] : List Int) ([203,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0402
theorem StreamProof.Lists.case_0403 : StreamQ.polarity false (¬ ∀ z, z ∈ ([205,1,2,3] : List Int) ↔ z ∈ ([205,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([205,1,2,3] : List Int) ([205,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0403
theorem StreamProof.Lists.case_0404 : StreamQ.polarity false (¬ ∀ z, z ∈ ([207,1,2,3,4,2,5,6] : List Int) ↔ z ∈ ([207,1,2,3,4,2,5,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([207,1,2,3,4,2,5,6] : List Int) ([207,1,2,3,4,2,5,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0404
theorem StreamProof.Lists.case_0405 : StreamQ.polarity false (¬ ∀ z, z ∈ ([209,1,2,1] : List Int) ↔ z ∈ ([209,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([209,1,2,1] : List Int) ([209,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0405
theorem StreamProof.Lists.case_0406 : StreamQ.polarity false (¬ ∀ z, z ∈ ([21,1,2,3,4] : List Int) ↔ z ∈ ([21,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([21,1,2,3,4] : List Int) ([21,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0406
theorem StreamProof.Lists.case_0407 : StreamQ.polarity false (¬ ∀ z, z ∈ ([217,1,2,1,3,2] : List Int) ↔ z ∈ ([217,1,2,1,3,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([217,1,2,1,3,2] : List Int) ([217,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0407
theorem StreamProof.Lists.case_0408 : StreamQ.polarity false (¬ ∀ z, z ∈ ([221,1,1,1,1,1,2,3] : List Int) ↔ z ∈ ([221,1,1,1,1,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([221,1,1,1,1,1,2,3] : List Int) ([221,1,1,1,1,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0408
theorem StreamProof.Lists.case_0409 : StreamQ.polarity false (¬ ∀ z, z ∈ ([224,1,2] : List Int) ↔ z ∈ ([224,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([224,1,2] : List Int) ([224,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0409
theorem StreamProof.Lists.case_0410 : StreamQ.polarity false (¬ ∀ z, z ∈ ([231,1,2,3,3,4,5] : List Int) ↔ z ∈ ([231,1,2,3,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([231,1,2,3,3,4,5] : List Int) ([231,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0410
theorem StreamProof.Lists.case_0411 : StreamQ.polarity false (¬ ∀ z, z ∈ ([242,7,243,6] : List Int) ↔ z ∈ ([242,7,243,6] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([242,7,243,6] : List Int) ([242,7,243,6] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0411
theorem StreamProof.Lists.case_0412 : StreamQ.polarity false (¬ ∀ z, z ∈ ([26,1,2,3] : List Int) ↔ z ∈ ([26,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([26,1,2,3] : List Int) ([26,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0412
theorem StreamProof.Lists.case_0413 : StreamQ.polarity false (¬ ∀ z, z ∈ ([27,1,2,3] : List Int) ↔ z ∈ ([27,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([27,1,2,3] : List Int) ([27,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0413
theorem StreamProof.Lists.case_0414 : StreamQ.polarity false (¬ ∀ z, z ∈ ([28,1,12,35,18,2,3,18] : List Int) ↔ z ∈ ([28,1,12,35,18,2,3,18] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([28,1,12,35,18,2,3,18] : List Int) ([28,1,12,35,18,2,3,18] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0414
theorem StreamProof.Lists.case_0415 : StreamQ.polarity false (¬ ∀ z, z ∈ ([29,1,2,3,4,3] : List Int) ↔ z ∈ ([29,1,2,3,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([29,1,2,3,4,3] : List Int) ([29,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0415
theorem StreamProof.Lists.case_0416 : StreamQ.polarity false (¬ ∀ z, z ∈ ([3,1,2,3] : List Int) ↔ z ∈ ([3,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([3,1,2,3] : List Int) ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0416
theorem StreamProof.Lists.case_0417 : StreamQ.polarity false (¬ ∀ z, z ∈ ([31,1,2,1] : List Int) ↔ z ∈ ([31,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([31,1,2,1] : List Int) ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0417
theorem StreamProof.Lists.case_0418 : StreamQ.polarity false (¬ ∀ z, z ∈ ([32,1,2] : List Int) ↔ z ∈ ([32,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([32,1,2] : List Int) ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0418
theorem StreamProof.Lists.case_0419 : StreamQ.polarity false (¬ ∀ z, z ∈ ([33,1,2,3,1,2] : List Int) ↔ z ∈ ([33,1,2,3,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([33,1,2,3,1,2] : List Int) ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0419
theorem StreamProof.Lists.case_0420 : StreamQ.polarity false (¬ ∀ z, z ∈ ([35,1,48,48,48,2,3,4,5] : List Int) ↔ z ∈ ([35,1,48,48,48,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([35,1,48,48,48,2,3,4,5] : List Int) ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0420
theorem StreamProof.Lists.case_0421 : StreamQ.polarity true (¬ ∀ z, z ∈ ([35,1,48,48,48,2,3,4,5] : List Int) ↔ z ∈ ([35,1,40,48,48,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([35,1,48,48,48,2,3,4,5] : List Int) ([35,1,40,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0421
theorem StreamProof.Lists.case_0422 : StreamQ.polarity false (¬ ∀ z, z ∈ ([36,1,2,1] : List Int) ↔ z ∈ ([36,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([36,1,2,1] : List Int) ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0422
theorem StreamProof.Lists.case_0423 : StreamQ.polarity false (¬ ∀ z, z ∈ ([39,1,2,3] : List Int) ↔ z ∈ ([39,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([39,1,2,3] : List Int) ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0423
theorem StreamProof.Lists.case_0424 : StreamQ.polarity false (¬ ∀ z, z ∈ ([40,1,2] : List Int) ↔ z ∈ ([40,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([40,1,2] : List Int) ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0424
theorem StreamProof.Lists.case_0425 : StreamQ.polarity false (¬ ∀ z, z ∈ ([41,1,2,3,4,3] : List Int) ↔ z ∈ ([41,1,2,3,4,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([41,1,2,3,4,3] : List Int) ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0425
theorem StreamProof.Lists.case_0426 : StreamQ.polarity false (¬ ∀ z, z ∈ ([42,1,2,3,4,5,6,76,1,5] : List Int) ↔ z ∈ ([42,1,2,3,4,5,6,76,1,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([42,1,2,3,4,5,6,76,1,5] : List Int) ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0426
theorem StreamProof.Lists.case_0427 : StreamQ.polarity false (¬ ∀ z, z ∈ ([43,44,104,156] : List Int) ↔ z ∈ ([43,44,104,156] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([43,44,104,156] : List Int) ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0427
theorem StreamProof.Lists.case_0428 : StreamQ.polarity true (¬ ∀ z, z ∈ ([43,44,104,156] : List Int) ↔ z ∈ ([43,1,44,104,156] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([43,44,104,156] : List Int) ([43,1,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0428
theorem StreamProof.Lists.case_0429 : StreamQ.polarity false (¬ ∀ z, z ∈ ([45,1,74,75,2] : List Int) ↔ z ∈ ([45,1,74,75,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([45,1,74,75,2] : List Int) ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0429
theorem StreamProof.Lists.case_0430 : StreamQ.polarity false (¬ ∀ z, z ∈ ([46,1,350,400,18,2] : List Int) ↔ z ∈ ([46,1,350,400,18,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([46,1,350,400,18,2] : List Int) ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0430
theorem StreamProof.Lists.case_0431 : StreamQ.polarity true (¬ ∀ z, z ∈ ([46,1,350,400,18,2] : List Int) ↔ z ∈ ([46,1,6,350,400,18,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([46,1,350,400,18,2] : List Int) ([46,1,6,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0431
theorem StreamProof.Lists.case_0432 : StreamQ.polarity true (¬ ∀ z, z ∈ ([46,1,350,400,18,2] : List Int) ↔ z ∈ ([46,1,350,4000,18,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([46,1,350,400,18,2] : List Int) ([46,1,350,4000,18,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0432
theorem StreamProof.Lists.case_0433 : StreamQ.polarity false (¬ ∀ z, z ∈ ([47,1,12,2,1,3,4] : List Int) ↔ z ∈ ([47,1,12,2,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([47,1,12,2,1,3,4] : List Int) ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0433
theorem StreamProof.Lists.case_0434 : StreamQ.polarity true (¬ ∀ z, z ∈ ([47,1,12,2,1,3,4] : List Int) ↔ z ∈ ([47,1,34,12,2,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([47,1,12,2,1,3,4] : List Int) ([47,1,34,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0434
theorem StreamProof.Lists.case_0435 : StreamQ.polarity false (¬ ∀ z, z ∈ ([49,1,2,50,90,3,190,90,4] : List Int) ↔ z ∈ ([49,1,2,50,90,3,190,90,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([49,1,2,50,90,3,190,90,4] : List Int) ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0435
theorem StreamProof.Lists.case_0436 : StreamQ.polarity false (¬ ∀ z, z ∈ ([50,1,2,30] : List Int) ↔ z ∈ ([50,1,2,30] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([50,1,2,30] : List Int) ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0436
theorem StreamProof.Lists.case_0437 : StreamQ.polarity false (¬ ∀ z, z ∈ ([51,1,14,2,3] : List Int) ↔ z ∈ ([51,1,14,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([51,1,14,2,3] : List Int) ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0437
theorem StreamProof.Lists.case_0438 : StreamQ.polarity false (¬ ∀ z, z ∈ ([52,1,2,3,3,4,5] : List Int) ↔ z ∈ ([52,1,2,3,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([52,1,2,3,3,4,5] : List Int) ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0438
theorem StreamProof.Lists.case_0439 : StreamQ.polarity true (¬ ∀ z, z ∈ ([52,1,2,3,3,4,5] : List Int) ↔ z ∈ ([52,1,2,36,3,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([52,1,2,3,3,4,5] : List Int) ([52,1,2,36,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0439
theorem StreamProof.Lists.case_0440 : StreamQ.polarity true (¬ ∀ z, z ∈ ([53,1,2] : List Int) ↔ z ∈ ([53,1,1,3,2,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([53,1,2] : List Int) ([53,1,1,3,2,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0440
theorem StreamProof.Lists.case_0441 : StreamQ.polarity false (¬ ∀ z, z ∈ ([55,1,2] : List Int) ↔ z ∈ ([55,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([55,1,2] : List Int) ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0441
theorem StreamProof.Lists.case_0442 : StreamQ.polarity false (¬ ∀ z, z ∈ ([57,1,2] : List Int) ↔ z ∈ ([57,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([57,1,2] : List Int) ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0442
theorem StreamProof.Lists.case_0443 : StreamQ.polarity false (¬ ∀ z, z ∈ ([6,1,2,3,4,2,5] : List Int) ↔ z ∈ ([6,1,2,3,4,2,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([6,1,2,3,4,2,5] : List Int) ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0443
theorem StreamProof.Lists.case_0444 : StreamQ.polarity false (¬ ∀ z, z ∈ ([60,1,2,61,2,3] : List Int) ↔ z ∈ ([60,1,2,61,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([60,1,2,61,2,3] : List Int) ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0444
theorem StreamProof.Lists.case_0445 : StreamQ.polarity false (¬ ∀ z, z ∈ ([61,1,3,2,30,3,2,4] : List Int) ↔ z ∈ ([61,1,3,2,30,3,2,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([61,1,3,2,30,3,2,4] : List Int) ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0445
theorem StreamProof.Lists.case_0446 : StreamQ.polarity true (¬ ∀ z, z ∈ ([61,1,3,2,30,3,2,4] : List Int) ↔ z ∈ ([61,1,3,2,30,2,2008,3,2,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([61,1,3,2,30,3,2,4] : List Int) ([61,1,3,2,30,2,2008,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0446
theorem StreamProof.Lists.case_0447 : StreamQ.polarity false (¬ ∀ z, z ∈ ([62,1,2,3,4,5,6,2] : List Int) ↔ z ∈ ([62,1,2,3,4,5,6,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([62,1,2,3,4,5,6,2] : List Int) ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0447
theorem StreamProof.Lists.case_0448 : StreamQ.polarity false (¬ ∀ z, z ∈ ([63,1,2,3] : List Int) ↔ z ∈ ([63,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([63,1,2,3] : List Int) ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0448
theorem StreamProof.Lists.case_0449 : StreamQ.polarity false (¬ ∀ z, z ∈ ([64,1,2,3,4,5,3,6,7] : List Int) ↔ z ∈ ([64,1,2,3,4,5,3,6,7] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([64,1,2,3,4,5,3,6,7] : List Int) ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0449
theorem StreamProof.Lists.case_0450 : StreamQ.polarity false (¬ ∀ z, z ∈ ([65,1,2,1,2,76] : List Int) ↔ z ∈ ([65,1,2,1,2,76] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([65,1,2,1,2,76] : List Int) ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0450
theorem StreamProof.Lists.case_0451 : StreamQ.polarity false (¬ ∀ z, z ∈ ([66,1,2] : List Int) ↔ z ∈ ([66,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([66,1,2] : List Int) ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0451
theorem StreamProof.Lists.case_0452 : StreamQ.polarity false (¬ ∀ z, z ∈ ([68,4,76,3] : List Int) ↔ z ∈ ([68,4,76,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([68,4,76,3] : List Int) ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0452
theorem StreamProof.Lists.case_0453 : StreamQ.polarity true (¬ ∀ z, z ∈ ([68,4,76,3] : List Int) ↔ z ∈ ([68,1,4,76,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([68,4,76,3] : List Int) ([68,1,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0453
theorem StreamProof.Lists.case_0454 : StreamQ.polarity false (¬ ∀ z, z ∈ ([7,1,2,3,36] : List Int) ↔ z ∈ ([7,1,2,3,36] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([7,1,2,3,36] : List Int) ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0454
theorem StreamProof.Lists.case_0455 : StreamQ.polarity false (¬ ∀ z, z ∈ ([70,1,2,75] : List Int) ↔ z ∈ ([70,1,2,75] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([70,1,2,75] : List Int) ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0455
theorem StreamProof.Lists.case_0456 : StreamQ.polarity false (¬ ∀ z, z ∈ ([72,1,2] : List Int) ↔ z ∈ ([72,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([72,1,2] : List Int) ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0456
theorem StreamProof.Lists.case_0457 : StreamQ.polarity false (¬ ∀ z, z ∈ ([73,1,2,214,3,76,3,2,4,5] : List Int) ↔ z ∈ ([73,1,2,214,3,76,3,2,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([73,1,2,214,3,76,3,2,4,5] : List Int) ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0457
theorem StreamProof.Lists.case_0458 : StreamQ.polarity false (¬ ∀ z, z ∈ ([75,1,74,76,2,65] : List Int) ↔ z ∈ ([75,1,74,76,2,65] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([75,1,74,76,2,65] : List Int) ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0458
theorem StreamProof.Lists.case_0459 : StreamQ.polarity true (¬ ∀ z, z ∈ ([75,1,74,76,2,65] : List Int) ↔ z ∈ ([75,1,74,75,2,65] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([75,1,74,76,2,65] : List Int) ([75,1,74,75,2,65] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0459
theorem StreamProof.Lists.case_0460 : StreamQ.polarity false (¬ ∀ z, z ∈ ([78,1,2] : List Int) ↔ z ∈ ([78,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([78,1,2] : List Int) ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0460
theorem StreamProof.Lists.case_0461 : StreamQ.polarity false (¬ ∀ z, z ∈ ([8,1,2,3,2,36,1,4] : List Int) ↔ z ∈ ([8,1,2,3,2,36,1,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([8,1,2,3,2,36,1,4] : List Int) ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0461
theorem StreamProof.Lists.case_0462 : StreamQ.polarity false (¬ ∀ z, z ∈ ([80,1,2,30,3,1,4] : List Int) ↔ z ∈ ([80,1,2,30,3,1,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([80,1,2,30,3,1,4] : List Int) ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0462
theorem StreamProof.Lists.case_0463 : StreamQ.polarity true (¬ ∀ z, z ∈ ([84,1,2,24155,6,2002] : List Int) ↔ z ∈ ([84,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([84,1,2,24155,6,2002] : List Int) ([84,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0463
theorem StreamProof.Lists.case_0464 : StreamQ.polarity false (¬ ∀ z, z ∈ ([85,1,2] : List Int) ↔ z ∈ ([85,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([85,1,2] : List Int) ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0464
theorem StreamProof.Lists.case_0465 : StreamQ.polarity false (¬ ∀ z, z ∈ ([86,1,2,3,3,30] : List Int) ↔ z ∈ ([86,1,2,3,3,30] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([86,1,2,3,3,30] : List Int) ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0465
theorem StreamProof.Lists.case_0466 : StreamQ.polarity false (¬ ∀ z, z ∈ ([88,1,2] : List Int) ↔ z ∈ ([88,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([88,1,2] : List Int) ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0466
theorem StreamProof.Lists.case_0467 : StreamQ.polarity false (¬ ∀ z, z ∈ ([89,1,2,1] : List Int) ↔ z ∈ ([89,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([89,1,2,1] : List Int) ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0467
theorem StreamProof.Lists.case_0468 : StreamQ.polarity true (¬ ∀ z, z ∈ ([89,1,2,1] : List Int) ↔ z ∈ ([89,1,2,62,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([89,1,2,1] : List Int) ([89,1,2,62,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0468
theorem StreamProof.Lists.case_0469 : StreamQ.polarity false (¬ ∀ z, z ∈ ([9,1,2,3,4,3,5,3] : List Int) ↔ z ∈ ([9,1,2,3,4,3,5,3] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([9,1,2,3,4,3,5,3] : List Int) ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0469
theorem StreamProof.Lists.case_0470 : StreamQ.polarity false (¬ ∀ z, z ∈ ([90,1,2,3,2,4] : List Int) ↔ z ∈ ([90,1,2,3,2,4] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([90,1,2,3,2,4] : List Int) ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0470
theorem StreamProof.Lists.case_0471 : StreamQ.polarity false (¬ ∀ z, z ∈ ([91,1,2,3,4,5] : List Int) ↔ z ∈ ([91,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([91,1,2,3,4,5] : List Int) ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0471
theorem StreamProof.Lists.case_0472 : StreamQ.polarity false (¬ ∀ z, z ∈ ([93,1,2,1] : List Int) ↔ z ∈ ([93,1,2,1] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([93,1,2,1] : List Int) ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0472
theorem StreamProof.Lists.case_0473 : StreamQ.polarity false (¬ ∀ z, z ∈ ([96,1,2] : List Int) ↔ z ∈ ([96,1,2] : List Int)) :=
  StreamQ.certify (Juris.lists_spec ([96,1,2] : List Int) ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Lists.case_0473
