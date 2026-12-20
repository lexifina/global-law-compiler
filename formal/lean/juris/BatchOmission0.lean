import Queue

theorem StreamProof.Omission.case_0000 : StreamQ.polarity false (∃ l z r, ([11,11,10] : List Int) = l ++ r ∧ ([11,11,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([11,11,10] : List Int) ([11,11,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0000
theorem StreamProof.Omission.case_0001 : StreamQ.polarity false (∃ l z r, ([13,13,1,2,3,4,5,6,7,8] : List Int) = l ++ r ∧ ([13,13,1,2,3,4,5,6,7,8] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([13,13,1,2,3,4,5,6,7,8] : List Int) ([13,13,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0001
theorem StreamProof.Omission.case_0002 : StreamQ.polarity false (∃ l z r, ([3,3,1,2,3,4,5,6,7,8] : List Int) = l ++ r ∧ ([3,3,1,2,3,4,5,6,7,8] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,3,1,2,3,4,5,6,7,8] : List Int) ([3,3,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0002
theorem StreamProof.Omission.case_0003 : StreamQ.polarity true (∃ l z r, ([8,8,2] : List Int) = l ++ r ∧ ([8,8,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,8,2] : List Int) ([8,8,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0003
theorem StreamProof.Omission.case_0004 : StreamQ.polarity false (∃ l z r, ([8,8,7] : List Int) = l ++ r ∧ ([8,8,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,8,7] : List Int) ([8,8,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0004
theorem StreamProof.Omission.case_0005 : StreamQ.polarity false (∃ l z r, ([17,17,1,2,3,4] : List Int) = l ++ r ∧ ([17,17,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([17,17,1,2,3,4] : List Int) ([17,17,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0005
theorem StreamProof.Omission.case_0006 : StreamQ.polarity false (∃ l z r, ([18,18,1,2] : List Int) = l ++ r ∧ ([18,18,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([18,18,1,2] : List Int) ([18,18,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0006
theorem StreamProof.Omission.case_0007 : StreamQ.polarity false (∃ l z r, ([19,19,1,2] : List Int) = l ++ r ∧ ([19,19,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([19,19,1,2] : List Int) ([19,19,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0007
theorem StreamProof.Omission.case_0008 : StreamQ.polarity false (∃ l z r, ([2,2,1,2,3,4,5] : List Int) = l ++ r ∧ ([2,2,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,2,1,2,3,4,5] : List Int) ([2,2,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0008
theorem StreamProof.Omission.case_0009 : StreamQ.polarity false (∃ l z r, ([3,3,1,2,3] : List Int) = l ++ r ∧ ([3,3,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,3,1,2,3] : List Int) ([3,3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0009
theorem StreamProof.Omission.case_0010 : StreamQ.polarity false (∃ l z r, ([5,5,1,2,3,4,5] : List Int) = l ++ r ∧ ([5,5,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,5,1,2,3,4,5] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0010
theorem StreamProof.Omission.case_0011 : StreamQ.polarity false (∃ l z r, ([3,3,1,2,3,4] : List Int) = l ++ r ∧ ([3,3,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,3,1,2,3,4] : List Int) ([3,3,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0011
theorem StreamProof.Omission.case_0012 : StreamQ.polarity false (∃ l z r, ([11,11,1,2] : List Int) = l ++ r ∧ ([11,11,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([11,11,1,2] : List Int) ([11,11,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0012
theorem StreamProof.Omission.case_0013 : StreamQ.polarity false (∃ l z r, ([5,5,1,2,3,4,5,6,7] : List Int) = l ++ r ∧ ([5,5,1,2,3,4,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,5,1,2,3,4,5,6,7] : List Int) ([5,5,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0013
theorem StreamProof.Omission.case_0014 : StreamQ.polarity false (∃ l z r, ([4,4,1,2] : List Int) = l ++ r ∧ ([4,4,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([4,4,1,2] : List Int) ([4,4,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0014
theorem StreamProof.Omission.case_0015 : StreamQ.polarity false (∃ l z r, ([1,1,1987] : List Int) = l ++ r ∧ ([1,1,1987] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([1,1,1987] : List Int) ([1,1,1987] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0015
theorem StreamProof.Omission.case_0016 : StreamQ.polarity false (∃ l z r, ([14,14,3,4,15] : List Int) = l ++ r ∧ ([14,14,3,4,15] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([14,14,3,4,15] : List Int) ([14,14,3,4,15] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0016
theorem StreamProof.Omission.case_0017 : StreamQ.polarity false (∃ l z r, ([16,16,3,25,1986] : List Int) = l ++ r ∧ ([16,16,3,25,1986] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,16,3,25,1986] : List Int) ([16,16,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0017
theorem StreamProof.Omission.case_0018 : StreamQ.polarity false (∃ l z r, ([19,19,3,25,1986] : List Int) = l ++ r ∧ ([19,19,3,25,1986] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([19,19,3,25,1986] : List Int) ([19,19,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0018
theorem StreamProof.Omission.case_0019 : StreamQ.polarity false (∃ l z r, ([2,2,30,1992,1992] : List Int) = l ++ r ∧ ([2,2,30,1992,1992] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,2,30,1992,1992] : List Int) ([2,2,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0019
theorem StreamProof.Omission.case_0020 : StreamQ.polarity false (∃ l z r, ([23,23,2,11] : List Int) = l ++ r ∧ ([23,23,2,11] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([23,23,2,11] : List Int) ([23,23,2,11] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0020
theorem StreamProof.Omission.case_0021 : StreamQ.polarity false (∃ l z r, ([25,25,1991] : List Int) = l ++ r ∧ ([25,25,1991] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([25,25,1991] : List Int) ([25,25,1991] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0021
theorem StreamProof.Omission.case_0022 : StreamQ.polarity false (∃ l z r, ([26,26,3,25,1986] : List Int) = l ++ r ∧ ([26,26,3,25,1986] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,26,3,25,1986] : List Int) ([26,26,3,25,1986] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0022
theorem StreamProof.Omission.case_0023 : StreamQ.polarity false (∃ l z r, ([5,5,7,1986,30,1992,1992] : List Int) = l ++ r ∧ ([5,5,7,1986,30,1992,1992] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,5,7,1986,30,1992,1992] : List Int) ([5,5,7,1986,30,1992,1992] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0023
theorem StreamProof.Omission.case_0024 : StreamQ.polarity false (∃ l z r, ([7,7,2,5] : List Int) = l ++ r ∧ ([7,7,2,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([7,7,2,5] : List Int) ([7,7,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0024
theorem StreamProof.Omission.case_0025 : StreamQ.polarity false (∃ l z r, ([12,12,1,2,3,17,4] : List Int) = l ++ r ∧ ([12,12,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([12,12,1,2,3,17,4] : List Int) ([12,12,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0025
theorem StreamProof.Omission.case_0026 : StreamQ.polarity false (∃ l z r, ([14,14,1,2] : List Int) = l ++ r ∧ ([14,14,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([14,14,1,2] : List Int) ([14,14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0026
theorem StreamProof.Omission.case_0027 : StreamQ.polarity false (∃ l z r, ([3,3,1,2] : List Int) = l ++ r ∧ ([3,3,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,3,1,2] : List Int) ([3,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0027
theorem StreamProof.Omission.case_0028 : StreamQ.polarity false (∃ l z r, ([1,1,1,2,3,17,1973,4] : List Int) = l ++ r ∧ ([1,1,1,2,3,17,1973,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([1,1,1,2,3,17,1973,4] : List Int) ([1,1,1,2,3,17,1973,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0028
theorem StreamProof.Omission.case_0029 : StreamQ.polarity false (∃ l z r, ([2,2,3,1] : List Int) = l ++ r ∧ ([2,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,2,3,1] : List Int) ([2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0029
theorem StreamProof.Omission.case_0030 : StreamQ.polarity false (∃ l z r, ([16,16,1,2,3,4,5] : List Int) = l ++ r ∧ ([16,16,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,16,1,2,3,4,5] : List Int) ([16,16,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0030
theorem StreamProof.Omission.case_0031 : StreamQ.polarity false (∃ l z r, ([23,23,1,2] : List Int) = l ++ r ∧ ([23,23,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([23,23,1,2] : List Int) ([23,23,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0031
theorem StreamProof.Omission.case_0032 : StreamQ.polarity false (∃ l z r, ([26,26,1,2] : List Int) = l ++ r ∧ ([26,26,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,26,1,2] : List Int) ([26,26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0032
theorem StreamProof.Omission.case_0033 : StreamQ.polarity false (∃ l z r, ([5,5,1,2,3,4] : List Int) = l ++ r ∧ ([5,5,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,5,1,2,3,4] : List Int) ([5,5,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0033
theorem StreamProof.Omission.case_0034 : StreamQ.polarity false (∃ l z r, ([10,10,2,26,4,25] : List Int) = l ++ r ∧ ([10,10,2,2,4,25] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([10,10,2,26,4,25] : List Int) ([10,10,2,2,4,25] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0034
theorem StreamProof.Omission.case_0035 : StreamQ.polarity false (∃ l z r, ([15,15,1,2,3,4] : List Int) = l ++ r ∧ ([15,15,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([15,15,1,2,3,4] : List Int) ([15,15,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0035
theorem StreamProof.Omission.case_0036 : StreamQ.polarity false (∃ l z r, ([2,2,5] : List Int) = l ++ r ∧ ([2,2,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,2,5] : List Int) ([2,2,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0036
theorem StreamProof.Omission.case_0037 : StreamQ.polarity false (∃ l z r, ([4,4,1,2,3] : List Int) = l ++ r ∧ ([4,4,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([4,4,1,2,3] : List Int) ([4,4,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0037
theorem StreamProof.Omission.case_0038 : StreamQ.polarity false (∃ l z r, ([7,7,1,2,3] : List Int) = l ++ r ∧ ([7,7,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([7,7,1,2,3] : List Int) ([7,7,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0038
theorem StreamProof.Omission.case_0039 : StreamQ.polarity false (∃ l z r, ([8,8,1,2,3,4,5] : List Int) = l ++ r ∧ ([8,8,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,8,1,2,3,4,5] : List Int) ([8,8,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0039
theorem StreamProof.Omission.case_0040 : StreamQ.polarity false (∃ l z r, ([104,1,1958] : List Int) = l ++ r ∧ ([104,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([104,1,1958] : List Int) ([104,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0040
theorem StreamProof.Omission.case_0041 : StreamQ.polarity false (∃ l z r, ([105,1,1958,30,25,1957,1,1958] : List Int) = l ++ r ∧ ([105,1,1958,25,1957,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([105,1,1958,30,25,1957,1,1958] : List Int) ([105,1,1958,25,1957,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0041
theorem StreamProof.Omission.case_0042 : StreamQ.polarity false (∃ l z r, ([106,1,1958] : List Int) = l ++ r ∧ ([106,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([106,1,1958] : List Int) ([106,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0042
theorem StreamProof.Omission.case_0043 : StreamQ.polarity false (∃ l z r, ([11,7,8,10] : List Int) = l ++ r ∧ ([11,7,8,10] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([11,7,8,10] : List Int) ([11,7,8,10] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0043
theorem StreamProof.Omission.case_0044 : StreamQ.polarity false (∃ l z r, ([134,1,2] : List Int) = l ++ r ∧ ([134,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([134,1,2] : List Int) ([134,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0044
theorem StreamProof.Omission.case_0045 : StreamQ.polarity false (∃ l z r, ([144,12,83] : List Int) = l ++ r ∧ ([144,12,83] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([144,12,83] : List Int) ([144,12,83] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0045
theorem StreamProof.Omission.case_0046 : StreamQ.polarity false (∃ l z r, ([17,1,18,23,48,2,1,3,1,4] : List Int) = l ++ r ∧ ([17,1,18,23,48,2,1,3,1,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([17,1,18,23,48,2,1,3,1,4] : List Int) ([17,1,18,23,48,2,1,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0046
theorem StreamProof.Omission.case_0047 : StreamQ.polarity false (∃ l z r, ([172,1,2,3,4,314] : List Int) = l ++ r ∧ ([172,1,2,3,4,314] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([172,1,2,3,4,314] : List Int) ([172,1,2,3,4,314] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0047
theorem StreamProof.Omission.case_0048 : StreamQ.polarity false (∃ l z r, ([174,1,2] : List Int) = l ++ r ∧ ([174,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([174,1,2] : List Int) ([174,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0048
theorem StreamProof.Omission.case_0049 : StreamQ.polarity false (∃ l z r, ([176,1,2,3,322,4] : List Int) = l ++ r ∧ ([176,1,2,3,322,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([176,1,2,3,322,4] : List Int) ([176,1,2,3,322,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0049
theorem StreamProof.Omission.case_0050 : StreamQ.polarity false (∃ l z r, ([194,1,2,3,4,5] : List Int) = l ++ r ∧ ([194,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([194,1,2,3,4,5] : List Int) ([194,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0050
theorem StreamProof.Omission.case_0051 : StreamQ.polarity false (∃ l z r, ([198,2,22,1972] : List Int) = l ++ r ∧ ([198,2,22,1972] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([198,2,22,1972] : List Int) ([198,2,22,1972] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0051
theorem StreamProof.Omission.case_0052 : StreamQ.polarity false (∃ l z r, ([20,19,17] : List Int) = l ++ r ∧ ([20,19,17] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([20,19,17] : List Int) ([20,19,17] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0052
theorem StreamProof.Omission.case_0053 : StreamQ.polarity false (∃ l z r, ([206,48,2,5] : List Int) = l ++ r ∧ ([206,48,2,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([206,48,2,5] : List Int) ([206,48,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0053
theorem StreamProof.Omission.case_0054 : StreamQ.polarity false (∃ l z r, ([21,17,17] : List Int) = l ++ r ∧ ([21,17,17] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([21,17,17] : List Int) ([21,17,17] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0054
theorem StreamProof.Omission.case_0055 : StreamQ.polarity false (∃ l z r, ([22,1,18,2] : List Int) = l ++ r ∧ ([22,1,18,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([22,1,18,2] : List Int) ([22,1,18,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0055
theorem StreamProof.Omission.case_0056 : StreamQ.polarity false (∃ l z r, ([24,1,2,3,12,13,12,13,13,12] : List Int) = l ++ r ∧ ([24,1,2,3,12,13,12,13,13,12] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([24,1,2,3,12,13,12,13,13,12] : List Int) ([24,1,2,3,12,13,12,13,13,12] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0056
theorem StreamProof.Omission.case_0057 : StreamQ.polarity false (∃ l z r, ([25,1,16,1,2,2,1,17,23,3] : List Int) = l ++ r ∧ ([25,1,16,1,2,2,1,17,23,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([25,1,16,1,2,2,1,17,23,3] : List Int) ([25,1,16,1,2,2,1,17,23,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0057
theorem StreamProof.Omission.case_0058 : StreamQ.polarity false (∃ l z r, ([26,1,24,25,2,24] : List Int) = l ++ r ∧ ([26,1,24,25,2,24] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,1,24,25,2,24] : List Int) ([26,1,24,25,2,24] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0058
theorem StreamProof.Omission.case_0059 : StreamQ.polarity false (∃ l z r, ([29,103,104] : List Int) = l ++ r ∧ ([29,103,104] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([29,103,104] : List Int) ([29,103,104] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0059
theorem StreamProof.Omission.case_0060 : StreamQ.polarity false (∃ l z r, ([38,258,259] : List Int) = l ++ r ∧ ([38,258,259] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([38,258,259] : List Int) ([38,258,259] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0060
theorem StreamProof.Omission.case_0061 : StreamQ.polarity false (∃ l z r, ([39,33,36,37] : List Int) = l ++ r ∧ ([39,33,36,37] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([39,33,36,37] : List Int) ([39,33,36,37] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0061
theorem StreamProof.Omission.case_0062 : StreamQ.polarity false (∃ l z r, ([4,1,2,134] : List Int) = l ++ r ∧ ([4,1,2,134] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([4,1,2,134] : List Int) ([4,1,2,134] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0062
theorem StreamProof.Omission.case_0063 : StreamQ.polarity false (∃ l z r, ([46,1,2] : List Int) = l ++ r ∧ ([46,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([46,1,2] : List Int) ([46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0063
theorem StreamProof.Omission.case_0064 : StreamQ.polarity false (∃ l z r, ([52,1,2] : List Int) = l ++ r ∧ ([52,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([52,1,2] : List Int) ([52,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0064
theorem StreamProof.Omission.case_0065 : StreamQ.polarity false (∃ l z r, ([57,1,8,2,58,62,63] : List Int) = l ++ r ∧ ([57,1,8,2,58,62,63] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([57,1,8,2,58,62,63] : List Int) ([57,1,8,2,58,62,63] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0065
theorem StreamProof.Omission.case_0066 : StreamQ.polarity false (∃ l z r, ([58,43,44] : List Int) = l ++ r ∧ ([58,43,44] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([58,43,44] : List Int) ([58,43,44] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0066
theorem StreamProof.Omission.case_0067 : StreamQ.polarity false (∃ l z r, ([60,10,68,69] : List Int) = l ++ r ∧ ([60,68,69] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([60,10,68,69] : List Int) ([60,68,69] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0067
theorem StreamProof.Omission.case_0068 : StreamQ.polarity false (∃ l z r, ([62,1,60,59,2,7,3,89,1] : List Int) = l ++ r ∧ ([62,1,60,59,2,7,3,89,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([62,1,60,59,2,7,3,89,1] : List Int) ([62,1,60,59,2,7,3,89,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0068
theorem StreamProof.Omission.case_0069 : StreamQ.polarity false (∃ l z r, ([75,7,8] : List Int) = l ++ r ∧ ([75,7,8] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([75,7,8] : List Int) ([75,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0069
theorem StreamProof.Omission.case_0070 : StreamQ.polarity false (∃ l z r, ([76,1,1958] : List Int) = l ++ r ∧ ([76,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([76,1,1958] : List Int) ([76,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0070
theorem StreamProof.Omission.case_0071 : StreamQ.polarity false (∃ l z r, ([78,77,77] : List Int) = l ++ r ∧ ([78,77,77] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([78,77,77] : List Int) ([78,77,77] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0071
theorem StreamProof.Omission.case_0072 : StreamQ.polarity false (∃ l z r, ([8,1,2] : List Int) = l ++ r ∧ ([8,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,1,2] : List Int) ([8,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0072
theorem StreamProof.Omission.case_0073 : StreamQ.polarity false (∃ l z r, ([82,79,258,259] : List Int) = l ++ r ∧ ([82,79,258,259] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([82,79,258,259] : List Int) ([82,79,258,259] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0073
theorem StreamProof.Omission.case_0074 : StreamQ.polarity false (∃ l z r, ([83,1,2,1,164,157,1,3,4] : List Int) = l ++ r ∧ ([83,1,2,1,164,157,1,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([83,1,2,1,164,157,1,3,4] : List Int) ([83,1,2,1,164,157,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0074
theorem StreamProof.Omission.case_0075 : StreamQ.polarity false (∃ l z r, ([89,1,2,3,4] : List Int) = l ++ r ∧ ([89,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([89,1,2,3,4] : List Int) ([89,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0075
theorem StreamProof.Omission.case_0076 : StreamQ.polarity false (∃ l z r, ([9,1,2] : List Int) = l ++ r ∧ ([9,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([9,1,2] : List Int) ([9,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0076
theorem StreamProof.Omission.case_0077 : StreamQ.polarity false (∃ l z r, ([1,1,2] : List Int) = l ++ r ∧ ([1,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([1,1,2] : List Int) ([1,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0077
theorem StreamProof.Omission.case_0078 : StreamQ.polarity false (∃ l z r, ([100,80,1,2] : List Int) = l ++ r ∧ ([100,80,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([100,80,1,2] : List Int) ([100,80,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0078
theorem StreamProof.Omission.case_0079 : StreamQ.polarity false (∃ l z r, ([101,81,1,2,3,1] : List Int) = l ++ r ∧ ([101,81,1,2,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([101,81,1,2,3,1] : List Int) ([101,81,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0079
