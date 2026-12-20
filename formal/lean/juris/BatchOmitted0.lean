import Queue

theorem StreamProof.Omitted.case_0000 : StreamQ.polarity true (∃ z, z ∈ ([11,11,4] : List Int) ∧ z ∉ ([11,11,10] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([11,11,10] : List Int) ([11,11,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0000
theorem StreamProof.Omitted.case_0001 : StreamQ.polarity false (∃ z, z ∈ ([13,13,1,2,3,4,5,6,7,8] : List Int) ∧ z ∉ ([13,13,1,2,3,4,5,6,7,8] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([13,13,1,2,3,4,5,6,7,8] : List Int) ([13,13,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0001
theorem StreamProof.Omitted.case_0002 : StreamQ.polarity false (∃ z, z ∈ ([3,3,1,2,3,4,5,6,7,8] : List Int) ∧ z ∉ ([3,3,1,2,3,4,5,6,7,8] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([3,3,1,2,3,4,5,6,7,8] : List Int) ([3,3,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0002
theorem StreamProof.Omitted.case_0003 : StreamQ.polarity true (∃ z, z ∈ ([8,8,2,1] : List Int) ∧ z ∉ ([8,8,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([8,8,2] : List Int) ([8,8,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0003
theorem StreamProof.Omitted.case_0004 : StreamQ.polarity false (∃ z, z ∈ ([8,8,7] : List Int) ∧ z ∉ ([8,8,7] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([8,8,7] : List Int) ([8,8,7] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0004
theorem StreamProof.Omitted.case_0005 : StreamQ.polarity false (∃ z, z ∈ ([17,17,1,2,3,4] : List Int) ∧ z ∉ ([17,17,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([17,17,1,2,3,4] : List Int) ([17,17,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0005
theorem StreamProof.Omitted.case_0006 : StreamQ.polarity false (∃ z, z ∈ ([18,18,1,2] : List Int) ∧ z ∉ ([18,18,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([18,18,1,2] : List Int) ([18,18,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0006
theorem StreamProof.Omitted.case_0007 : StreamQ.polarity false (∃ z, z ∈ ([19,19,1,2] : List Int) ∧ z ∉ ([19,19,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([19,19,1,2] : List Int) ([19,19,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0007
theorem StreamProof.Omitted.case_0008 : StreamQ.polarity false (∃ z, z ∈ ([2,2,1,2,3,4,5] : List Int) ∧ z ∉ ([2,2,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([2,2,1,2,3,4,5] : List Int) ([2,2,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0008
theorem StreamProof.Omitted.case_0009 : StreamQ.polarity false (∃ z, z ∈ ([3,3,1,2,3] : List Int) ∧ z ∉ ([3,3,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([3,3,1,2,3] : List Int) ([3,3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0009
theorem StreamProof.Omitted.case_0010 : StreamQ.polarity false (∃ z, z ∈ ([5,5,1,2,3,4] : List Int) ∧ z ∉ ([5,5,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([5,5,1,2,3,4,5] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0010
theorem StreamProof.Omitted.case_0011 : StreamQ.polarity false (∃ z, z ∈ ([3,3,1,2,3,4] : List Int) ∧ z ∉ ([3,3,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([3,3,1,2,3,4] : List Int) ([3,3,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0011
theorem StreamProof.Omitted.case_0012 : StreamQ.polarity false (∃ z, z ∈ ([11,11,1,2] : List Int) ∧ z ∉ ([11,11,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([11,11,1,2] : List Int) ([11,11,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0012
theorem StreamProof.Omitted.case_0013 : StreamQ.polarity false (∃ z, z ∈ ([5,5,1,2,3,4,5,6,7] : List Int) ∧ z ∉ ([5,5,1,2,3,4,5,6,7] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([5,5,1,2,3,4,5,6,7] : List Int) ([5,5,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0013
theorem StreamProof.Omitted.case_0014 : StreamQ.polarity false (∃ z, z ∈ ([4,4,1,2] : List Int) ∧ z ∉ ([4,4,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([4,4,1,2] : List Int) ([4,4,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0014
theorem StreamProof.Omitted.case_0015 : StreamQ.polarity false (∃ z, z ∈ ([1,1,1987] : List Int) ∧ z ∉ ([1,1,1987] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([1,1,1987] : List Int) ([1,1,1987] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0015
theorem StreamProof.Omitted.case_0016 : StreamQ.polarity false (∃ z, z ∈ ([14,14,3,4,15] : List Int) ∧ z ∉ ([14,14,3,4,15] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([14,14,3,4,15] : List Int) ([14,14,3,4,15] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0016
theorem StreamProof.Omitted.case_0017 : StreamQ.polarity false (∃ z, z ∈ ([16,16,3,25,1986] : List Int) ∧ z ∉ ([16,16,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([16,16,3,25,1986] : List Int) ([16,16,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0017
theorem StreamProof.Omitted.case_0018 : StreamQ.polarity false (∃ z, z ∈ ([19,19,3,25,1986] : List Int) ∧ z ∉ ([19,19,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([19,19,3,25,1986] : List Int) ([19,19,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0018
theorem StreamProof.Omitted.case_0019 : StreamQ.polarity false (∃ z, z ∈ ([2,2,30,1992,1992] : List Int) ∧ z ∉ ([2,2,30,1992,1992] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([2,2,30,1992,1992] : List Int) ([2,2,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0019
theorem StreamProof.Omitted.case_0020 : StreamQ.polarity false (∃ z, z ∈ ([23,23,2,11] : List Int) ∧ z ∉ ([23,23,2,11] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([23,23,2,11] : List Int) ([23,23,2,11] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0020
theorem StreamProof.Omitted.case_0021 : StreamQ.polarity false (∃ z, z ∈ ([25,25,1991] : List Int) ∧ z ∉ ([25,25,1991] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([25,25,1991] : List Int) ([25,25,1991] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0021
theorem StreamProof.Omitted.case_0022 : StreamQ.polarity false (∃ z, z ∈ ([26,26,3,25,1986] : List Int) ∧ z ∉ ([26,26,3,25,1986] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([26,26,3,25,1986] : List Int) ([26,26,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0022
theorem StreamProof.Omitted.case_0023 : StreamQ.polarity false (∃ z, z ∈ ([5,5,7,1986,30,1992,1992] : List Int) ∧ z ∉ ([5,5,7,1986,30,1992,1992] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([5,5,7,1986,30,1992,1992] : List Int) ([5,5,7,1986,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0023
theorem StreamProof.Omitted.case_0024 : StreamQ.polarity false (∃ z, z ∈ ([7,7,2,5] : List Int) ∧ z ∉ ([7,7,2,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([7,7,2,5] : List Int) ([7,7,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0024
theorem StreamProof.Omitted.case_0025 : StreamQ.polarity false (∃ z, z ∈ ([12,12,1,2,3,4] : List Int) ∧ z ∉ ([12,12,1,2,3,17,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([12,12,1,2,3,17,4] : List Int) ([12,12,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0025
theorem StreamProof.Omitted.case_0026 : StreamQ.polarity false (∃ z, z ∈ ([14,14,1,2] : List Int) ∧ z ∉ ([14,14,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([14,14,1,2] : List Int) ([14,14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0026
theorem StreamProof.Omitted.case_0027 : StreamQ.polarity false (∃ z, z ∈ ([3,3,1,2] : List Int) ∧ z ∉ ([3,3,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([3,3,1,2] : List Int) ([3,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0027
theorem StreamProof.Omitted.case_0028 : StreamQ.polarity false (∃ z, z ∈ ([1,1,1,2,3,17,1973,4] : List Int) ∧ z ∉ ([1,1,1,2,3,17,1973,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([1,1,1,2,3,17,1973,4] : List Int) ([1,1,1,2,3,17,1973,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0028
theorem StreamProof.Omitted.case_0029 : StreamQ.polarity false (∃ z, z ∈ ([2,2,1,3] : List Int) ∧ z ∉ ([2,2,3,1] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([2,2,3,1] : List Int) ([2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0029
theorem StreamProof.Omitted.case_0030 : StreamQ.polarity false (∃ z, z ∈ ([16,16,1,2,3,4,5] : List Int) ∧ z ∉ ([16,16,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([16,16,1,2,3,4,5] : List Int) ([16,16,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0030
theorem StreamProof.Omitted.case_0031 : StreamQ.polarity false (∃ z, z ∈ ([23,23,1,2] : List Int) ∧ z ∉ ([23,23,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([23,23,1,2] : List Int) ([23,23,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0031
theorem StreamProof.Omitted.case_0032 : StreamQ.polarity false (∃ z, z ∈ ([26,26,1,2] : List Int) ∧ z ∉ ([26,26,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([26,26,1,2] : List Int) ([26,26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0032
theorem StreamProof.Omitted.case_0033 : StreamQ.polarity false (∃ z, z ∈ ([5,5,1,2,3,4] : List Int) ∧ z ∉ ([5,5,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([5,5,1,2,3,4] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0033
theorem StreamProof.Omitted.case_0034 : StreamQ.polarity false (∃ z, z ∈ ([10,10,2,2,4,25] : List Int) ∧ z ∉ ([10,10,2,26,4,25] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([10,10,2,26,4,25] : List Int) ([10,10,2,2,4,25] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0034
theorem StreamProof.Omitted.case_0035 : StreamQ.polarity false (∃ z, z ∈ ([15,15,1,2,3,4] : List Int) ∧ z ∉ ([15,15,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([15,15,1,2,3,4] : List Int) ([15,15,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0035
theorem StreamProof.Omitted.case_0036 : StreamQ.polarity true (∃ z, z ∈ ([2,2,7] : List Int) ∧ z ∉ ([2,2,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([2,2,5] : List Int) ([2,2,7] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0036
theorem StreamProof.Omitted.case_0037 : StreamQ.polarity false (∃ z, z ∈ ([4,4,1,2,3] : List Int) ∧ z ∉ ([4,4,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([4,4,1,2,3] : List Int) ([4,4,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0037
theorem StreamProof.Omitted.case_0038 : StreamQ.polarity false (∃ z, z ∈ ([7,7,1,2,3] : List Int) ∧ z ∉ ([7,7,1,2,3] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([7,7,1,2,3] : List Int) ([7,7,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0038
theorem StreamProof.Omitted.case_0039 : StreamQ.polarity false (∃ z, z ∈ ([8,8,1,2,3,4,5] : List Int) ∧ z ∉ ([8,8,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([8,8,1,2,3,4,5] : List Int) ([8,8,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0039
theorem StreamProof.Omitted.case_0040 : StreamQ.polarity false (∃ z, z ∈ ([104,1,1958] : List Int) ∧ z ∉ ([104,1,1958] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([104,1,1958] : List Int) ([104,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0040
theorem StreamProof.Omitted.case_0041 : StreamQ.polarity false (∃ z, z ∈ ([105,1,1958,25,1957,1,1958] : List Int) ∧ z ∉ ([105,1,1958,30,25,1957,1,1958] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([105,1,1958,30,25,1957,1,1958] : List Int) ([105,1,1958,25,1957,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0041
theorem StreamProof.Omitted.case_0042 : StreamQ.polarity false (∃ z, z ∈ ([106,1,1958] : List Int) ∧ z ∉ ([106,1,1958] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([106,1,1958] : List Int) ([106,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0042
theorem StreamProof.Omitted.case_0043 : StreamQ.polarity false (∃ z, z ∈ ([11,7,8,10] : List Int) ∧ z ∉ ([11,7,8,10] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([11,7,8,10] : List Int) ([11,7,8,10] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0043
theorem StreamProof.Omitted.case_0044 : StreamQ.polarity false (∃ z, z ∈ ([134,1,2] : List Int) ∧ z ∉ ([134,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([134,1,2] : List Int) ([134,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0044
theorem StreamProof.Omitted.case_0045 : StreamQ.polarity false (∃ z, z ∈ ([144,12,83] : List Int) ∧ z ∉ ([144,12,83] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([144,12,83] : List Int) ([144,12,83] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0045
theorem StreamProof.Omitted.case_0046 : StreamQ.polarity false (∃ z, z ∈ ([17,1,18,23,48,2,1,3,1,4] : List Int) ∧ z ∉ ([17,1,18,23,48,2,1,3,1,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([17,1,18,23,48,2,1,3,1,4] : List Int) ([17,1,18,23,48,2,1,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0046
theorem StreamProof.Omitted.case_0047 : StreamQ.polarity false (∃ z, z ∈ ([172,1,2,3,4,314] : List Int) ∧ z ∉ ([172,1,2,3,4,314] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([172,1,2,3,4,314] : List Int) ([172,1,2,3,4,314] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0047
theorem StreamProof.Omitted.case_0048 : StreamQ.polarity false (∃ z, z ∈ ([174,1,2] : List Int) ∧ z ∉ ([174,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([174,1,2] : List Int) ([174,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0048
theorem StreamProof.Omitted.case_0049 : StreamQ.polarity false (∃ z, z ∈ ([176,1,2,3,322,4] : List Int) ∧ z ∉ ([176,1,2,3,322,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([176,1,2,3,322,4] : List Int) ([176,1,2,3,322,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0049
theorem StreamProof.Omitted.case_0050 : StreamQ.polarity false (∃ z, z ∈ ([194,1,2,3,4,5] : List Int) ∧ z ∉ ([194,1,2,3,4,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([194,1,2,3,4,5] : List Int) ([194,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0050
theorem StreamProof.Omitted.case_0051 : StreamQ.polarity false (∃ z, z ∈ ([198,2,22,1972] : List Int) ∧ z ∉ ([198,2,22,1972] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([198,2,22,1972] : List Int) ([198,2,22,1972] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0051
theorem StreamProof.Omitted.case_0052 : StreamQ.polarity false (∃ z, z ∈ ([20,19,17] : List Int) ∧ z ∉ ([20,19,17] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([20,19,17] : List Int) ([20,19,17] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0052
theorem StreamProof.Omitted.case_0053 : StreamQ.polarity false (∃ z, z ∈ ([206,48,2,5] : List Int) ∧ z ∉ ([206,48,2,5] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([206,48,2,5] : List Int) ([206,48,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0053
theorem StreamProof.Omitted.case_0054 : StreamQ.polarity false (∃ z, z ∈ ([21,17,17] : List Int) ∧ z ∉ ([21,17,17] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([21,17,17] : List Int) ([21,17,17] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0054
theorem StreamProof.Omitted.case_0055 : StreamQ.polarity false (∃ z, z ∈ ([22,1,18,2] : List Int) ∧ z ∉ ([22,1,18,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([22,1,18,2] : List Int) ([22,1,18,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0055
theorem StreamProof.Omitted.case_0056 : StreamQ.polarity false (∃ z, z ∈ ([24,1,2,3,12,13,12,13,13,12] : List Int) ∧ z ∉ ([24,1,2,3,12,13,12,13,13,12] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([24,1,2,3,12,13,12,13,13,12] : List Int) ([24,1,2,3,12,13,12,13,13,12] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0056
theorem StreamProof.Omitted.case_0057 : StreamQ.polarity false (∃ z, z ∈ ([25,1,16,1,2,2,1,17,23,3] : List Int) ∧ z ∉ ([25,1,16,1,2,2,1,17,23,3] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([25,1,16,1,2,2,1,17,23,3] : List Int) ([25,1,16,1,2,2,1,17,23,3] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0057
theorem StreamProof.Omitted.case_0058 : StreamQ.polarity false (∃ z, z ∈ ([26,1,24,25,2,24] : List Int) ∧ z ∉ ([26,1,24,25,2,24] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([26,1,24,25,2,24] : List Int) ([26,1,24,25,2,24] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0058
theorem StreamProof.Omitted.case_0059 : StreamQ.polarity false (∃ z, z ∈ ([29,103,104] : List Int) ∧ z ∉ ([29,103,104] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([29,103,104] : List Int) ([29,103,104] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0059
theorem StreamProof.Omitted.case_0060 : StreamQ.polarity false (∃ z, z ∈ ([38,258,259] : List Int) ∧ z ∉ ([38,258,259] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([38,258,259] : List Int) ([38,258,259] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0060
theorem StreamProof.Omitted.case_0061 : StreamQ.polarity false (∃ z, z ∈ ([39,33,36,37] : List Int) ∧ z ∉ ([39,33,36,37] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([39,33,36,37] : List Int) ([39,33,36,37] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0061
theorem StreamProof.Omitted.case_0062 : StreamQ.polarity false (∃ z, z ∈ ([4,1,2,134] : List Int) ∧ z ∉ ([4,1,2,134] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([4,1,2,134] : List Int) ([4,1,2,134] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0062
theorem StreamProof.Omitted.case_0063 : StreamQ.polarity false (∃ z, z ∈ ([46,1,2] : List Int) ∧ z ∉ ([46,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([46,1,2] : List Int) ([46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0063
theorem StreamProof.Omitted.case_0064 : StreamQ.polarity false (∃ z, z ∈ ([52,1,2] : List Int) ∧ z ∉ ([52,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([52,1,2] : List Int) ([52,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0064
theorem StreamProof.Omitted.case_0065 : StreamQ.polarity false (∃ z, z ∈ ([57,1,8,2,58,62,63] : List Int) ∧ z ∉ ([57,1,8,2,58,62,63] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([57,1,8,2,58,62,63] : List Int) ([57,1,8,2,58,62,63] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0065
theorem StreamProof.Omitted.case_0066 : StreamQ.polarity false (∃ z, z ∈ ([58,43,44] : List Int) ∧ z ∉ ([58,43,44] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([58,43,44] : List Int) ([58,43,44] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0066
theorem StreamProof.Omitted.case_0067 : StreamQ.polarity false (∃ z, z ∈ ([60,68,69] : List Int) ∧ z ∉ ([60,10,68,69] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([60,10,68,69] : List Int) ([60,68,69] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0067
theorem StreamProof.Omitted.case_0068 : StreamQ.polarity false (∃ z, z ∈ ([62,1,60,59,2,7,3,89,1] : List Int) ∧ z ∉ ([62,1,60,59,2,7,3,89,1] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([62,1,60,59,2,7,3,89,1] : List Int) ([62,1,60,59,2,7,3,89,1] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0068
theorem StreamProof.Omitted.case_0069 : StreamQ.polarity false (∃ z, z ∈ ([75,7,8] : List Int) ∧ z ∉ ([75,7,8] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([75,7,8] : List Int) ([75,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0069
theorem StreamProof.Omitted.case_0070 : StreamQ.polarity false (∃ z, z ∈ ([76,1,1958] : List Int) ∧ z ∉ ([76,1,1958] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([76,1,1958] : List Int) ([76,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0070
theorem StreamProof.Omitted.case_0071 : StreamQ.polarity false (∃ z, z ∈ ([78,77,77] : List Int) ∧ z ∉ ([78,77,77] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([78,77,77] : List Int) ([78,77,77] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0071
theorem StreamProof.Omitted.case_0072 : StreamQ.polarity false (∃ z, z ∈ ([8,1,2] : List Int) ∧ z ∉ ([8,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([8,1,2] : List Int) ([8,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0072
theorem StreamProof.Omitted.case_0073 : StreamQ.polarity false (∃ z, z ∈ ([82,79,258,259] : List Int) ∧ z ∉ ([82,79,258,259] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([82,79,258,259] : List Int) ([82,79,258,259] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0073
theorem StreamProof.Omitted.case_0074 : StreamQ.polarity false (∃ z, z ∈ ([83,1,2,1,164,157,1,3,4] : List Int) ∧ z ∉ ([83,1,2,1,164,157,1,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([83,1,2,1,164,157,1,3,4] : List Int) ([83,1,2,1,164,157,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0074
theorem StreamProof.Omitted.case_0075 : StreamQ.polarity false (∃ z, z ∈ ([89,1,2,3,4] : List Int) ∧ z ∉ ([89,1,2,3,4] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([89,1,2,3,4] : List Int) ([89,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0075
theorem StreamProof.Omitted.case_0076 : StreamQ.polarity false (∃ z, z ∈ ([9,1,2] : List Int) ∧ z ∉ ([9,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([9,1,2] : List Int) ([9,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0076
theorem StreamProof.Omitted.case_0077 : StreamQ.polarity false (∃ z, z ∈ ([1,1,2] : List Int) ∧ z ∉ ([1,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([1,1,2] : List Int) ([1,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0077
theorem StreamProof.Omitted.case_0078 : StreamQ.polarity false (∃ z, z ∈ ([100,80,1,2] : List Int) ∧ z ∉ ([100,80,1,2] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([100,80,1,2] : List Int) ([100,80,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0078
theorem StreamProof.Omitted.case_0079 : StreamQ.polarity false (∃ z, z ∈ ([101,81,1,2,3,1] : List Int) ∧ z ∉ ([101,81,1,2,3,1] : List Int)) :=
  StreamQ.certify (Juris.omitted_spec ([101,81,1,2,3,1] : List Int) ([101,81,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omitted.case_0079
