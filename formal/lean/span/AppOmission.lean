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

theorem StreamProof.Omission.case_0080 : StreamQ.polarity false (∃ l z r, ([104,84,103,101,3,102] : List Int) = l ++ r ∧ ([104,84,103,101,3,102] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([104,84,103,101,3,102] : List Int) ([104,84,103,101,3,102] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0080
theorem StreamProof.Omission.case_0081 : StreamQ.polarity false (∃ l z r, ([105,85,1,104,101,102,2,3,103,2] : List Int) = l ++ r ∧ ([105,85,1,104,101,102,2,3,103,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([105,85,1,104,101,102,2,3,103,2] : List Int) ([105,85,1,104,101,102,2,3,103,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0081
theorem StreamProof.Omission.case_0082 : StreamQ.polarity false (∃ l z r, ([107,87,1,2,3,349] : List Int) = l ++ r ∧ ([107,87,1,2,3,349] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([107,87,1,2,3,349] : List Int) ([107,87,1,2,3,349] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0082
theorem StreamProof.Omission.case_0083 : StreamQ.polarity false (∃ l z r, ([109,89,107,108,108,3] : List Int) = l ++ r ∧ ([109,89,107,108,108,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([109,89,107,108,108,3] : List Int) ([109,89,107,108,108,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0083
theorem StreamProof.Omission.case_0084 : StreamQ.polarity false (∃ l z r, ([115,94,114] : List Int) = l ++ r ∧ ([115,94,114] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([115,94,114] : List Int) ([115,94,114] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0084
theorem StreamProof.Omission.case_0085 : StreamQ.polarity false (∃ l z r, ([117,97,1,116,2,116,116] : List Int) = l ++ r ∧ ([117,97,1,116,2,116,116] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([117,97,1,116,2,116,116] : List Int) ([117,97,1,116,2,116,116] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0085
theorem StreamProof.Omission.case_0086 : StreamQ.polarity false (∃ l z r, ([119,4,1,3,2,3] : List Int) = l ++ r ∧ ([119,4,1,3,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([119,4,1,3,2,3] : List Int) ([119,4,1,3,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0086
theorem StreamProof.Omission.case_0087 : StreamQ.polarity false (∃ l z r, ([12,153,2] : List Int) = l ++ r ∧ ([12,153,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([12,153,2] : List Int) ([12,153,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0087
theorem StreamProof.Omission.case_0088 : StreamQ.polarity false (∃ l z r, ([120,98,3,121,2,119] : List Int) = l ++ r ∧ ([120,98,3,121,2,119] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([120,98,3,121,2,119] : List Int) ([120,98,3,121,2,119] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0088
theorem StreamProof.Omission.case_0089 : StreamQ.polarity false (∃ l z r, ([122,100,1,2] : List Int) = l ++ r ∧ ([122,100,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([122,100,1,2] : List Int) ([122,100,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0089
theorem StreamProof.Omission.case_0090 : StreamQ.polarity false (∃ l z r, ([123,101,1,2,1] : List Int) = l ++ r ∧ ([123,101,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([123,101,1,2,1] : List Int) ([123,101,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0090
theorem StreamProof.Omission.case_0091 : StreamQ.polarity false (∃ l z r, ([125,103,1,2,123,124] : List Int) = l ++ r ∧ ([125,103,1,2,123,124] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([125,103,1,2,123,124] : List Int) ([125,103,1,2,123,124] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0091
theorem StreamProof.Omission.case_0092 : StreamQ.polarity false (∃ l z r, ([128,106,1,2] : List Int) = l ++ r ∧ ([128,106,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([128,106,1,2] : List Int) ([128,106,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0092
theorem StreamProof.Omission.case_0093 : StreamQ.polarity false (∃ l z r, ([138,111,4,1,2,3,1,2,238,3] : List Int) = l ++ r ∧ ([138,111,4,1,2,3,1,2,238,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([138,111,4,1,2,3,1,2,238,3] : List Int) ([138,111,4,1,2,3,1,2,238,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0093
theorem StreamProof.Omission.case_0094 : StreamQ.polarity false (∃ l z r, ([14,16,4,93,106,107] : List Int) = l ++ r ∧ ([14,16,4,93,106,107] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([14,16,4,93,106,107] : List Int) ([14,16,4,93,106,107] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0094
theorem StreamProof.Omission.case_0095 : StreamQ.polarity false (∃ l z r, ([141,123,3,117,2,1,129,1,44,2] : List Int) = l ++ r ∧ ([141,123,3,117,2,1,129,1,44,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([141,123,3,117,2,1,129,1,44,2] : List Int) ([141,123,3,117,2,1,129,1,44,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0095
theorem StreamProof.Omission.case_0096 : StreamQ.polarity false (∃ l z r, ([142,124,1] : List Int) = l ++ r ∧ ([142,124,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([142,124,1] : List Int) ([142,124,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0096
theorem StreamProof.Omission.case_0097 : StreamQ.polarity false (∃ l z r, ([143,119,1,2,3] : List Int) = l ++ r ∧ ([143,119,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([143,119,1,2,3] : List Int) ([143,119,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0097
theorem StreamProof.Omission.case_0098 : StreamQ.polarity false (∃ l z r, ([144,120,1,143,2,2,143,3] : List Int) = l ++ r ∧ ([144,120,1,143,2,2,143,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([144,120,1,143,2,2,143,3] : List Int) ([144,120,1,143,2,2,143,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0098
theorem StreamProof.Omission.case_0099 : StreamQ.polarity false (∃ l z r, ([145,125,3] : List Int) = l ++ r ∧ ([145,125,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([145,125,3] : List Int) ([145,125,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0099
theorem StreamProof.Omission.case_0100 : StreamQ.polarity false (∃ l z r, ([146,126,1,145,121,2,2,148] : List Int) = l ++ r ∧ ([146,126,1,145,121,2,2,148] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([146,126,1,145,121,2,2,148] : List Int) ([146,126,1,145,121,2,2,148] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0100
theorem StreamProof.Omission.case_0101 : StreamQ.polarity false (∃ l z r, ([147,127,1,2] : List Int) = l ++ r ∧ ([147,127,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([147,127,1,2] : List Int) ([147,127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0101
theorem StreamProof.Omission.case_0102 : StreamQ.polarity false (∃ l z r, ([15,255,1,2,3] : List Int) = l ++ r ∧ ([15,255,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([15,255,1,2,3] : List Int) ([15,255,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0102
theorem StreamProof.Omission.case_0103 : StreamQ.polarity false (∃ l z r, ([150,130,240,148] : List Int) = l ++ r ∧ ([150,130,240,148] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([150,130,240,148] : List Int) ([150,130,240,148] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0103
theorem StreamProof.Omission.case_0104 : StreamQ.polarity false (∃ l z r, ([151,136,18,1961,1989] : List Int) = l ++ r ∧ ([151,136,18,1961,1989] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([151,136,18,1961,1989] : List Int) ([151,136,18,1961,1989] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0104
theorem StreamProof.Omission.case_0105 : StreamQ.polarity false (∃ l z r, ([154,138,1,2,3,4,2,3,155] : List Int) = l ++ r ∧ ([154,138,1,2,3,4,2,3,155] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([154,138,1,2,3,4,2,3,155] : List Int) ([154,138,1,2,3,4,2,3,155] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0105
theorem StreamProof.Omission.case_0106 : StreamQ.polarity false (∃ l z r, ([155,139,1,2,153,153,2] : List Int) = l ++ r ∧ ([155,139,1,2,153,153,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([155,139,1,2,153,153,2] : List Int) ([155,139,1,2,153,153,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0106
theorem StreamProof.Omission.case_0107 : StreamQ.polarity false (∃ l z r, ([156,140,151] : List Int) = l ++ r ∧ ([156,140,151] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([156,140,151] : List Int) ([156,140,151] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0107
theorem StreamProof.Omission.case_0108 : StreamQ.polarity false (∃ l z r, ([157,141,1,2,3,4] : List Int) = l ++ r ∧ ([157,141,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([157,141,1,2,3,4] : List Int) ([157,141,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0108
theorem StreamProof.Omission.case_0109 : StreamQ.polarity false (∃ l z r, ([159,143,151] : List Int) = l ++ r ∧ ([159,143,151] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([159,143,151] : List Int) ([159,143,151] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0109
theorem StreamProof.Omission.case_0110 : StreamQ.polarity false (∃ l z r, ([16,286,1,2,39] : List Int) = l ++ r ∧ ([16,286,1,2,39] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,286,1,2,39] : List Int) ([16,286,1,2,39] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0110
theorem StreamProof.Omission.case_0111 : StreamQ.polarity false (∃ l z r, ([160,144,240] : List Int) = l ++ r ∧ ([160,144,240] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([160,144,240] : List Int) ([160,144,240] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0111
theorem StreamProof.Omission.case_0112 : StreamQ.polarity false (∃ l z r, ([165,149,1,2,3,4] : List Int) = l ++ r ∧ ([165,149,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([165,149,1,2,3,4] : List Int) ([165,149,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0112
theorem StreamProof.Omission.case_0113 : StreamQ.polarity false (∃ l z r, ([166,150,1,2,3,4] : List Int) = l ++ r ∧ ([166,150,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([166,150,1,2,3,4] : List Int) ([166,150,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0113
theorem StreamProof.Omission.case_0114 : StreamQ.polarity false (∃ l z r, ([167,151,1,2,3,4,5] : List Int) = l ++ r ∧ ([167,151,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([167,151,1,2,3,4,5] : List Int) ([167,151,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0114
theorem StreamProof.Omission.case_0115 : StreamQ.polarity false (∃ l z r, ([169,153,1,2,1,114,3,2,4,3] : List Int) = l ++ r ∧ ([169,153,1,2,1,114,3,2,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([169,153,1,2,1,114,3,2,4,3] : List Int) ([169,153,1,2,1,114,3,2,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0115
theorem StreamProof.Omission.case_0116 : StreamQ.polarity false (∃ l z r, ([17,1,2,3] : List Int) = l ++ r ∧ ([17,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([17,1,2,3] : List Int) ([17,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0116
theorem StreamProof.Omission.case_0117 : StreamQ.polarity false (∃ l z r, ([170,154,1,26,174,2] : List Int) = l ++ r ∧ ([170,154,1,26,174,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([170,154,1,26,174,2] : List Int) ([170,154,1,26,174,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0117
theorem StreamProof.Omission.case_0118 : StreamQ.polarity false (∃ l z r, ([171,155,1,170,177,2,170,3] : List Int) = l ++ r ∧ ([171,155,1,170,177,2,170,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([171,155,1,170,177,2,170,3] : List Int) ([171,155,1,170,177,2,170,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0118
theorem StreamProof.Omission.case_0119 : StreamQ.polarity false (∃ l z r, ([172,156,171,1] : List Int) = l ++ r ∧ ([172,156,171,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([172,156,171,1] : List Int) ([172,156,171,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0119
theorem StreamProof.Omission.case_0120 : StreamQ.polarity false (∃ l z r, ([175,159,174,174] : List Int) = l ++ r ∧ ([175,159,174,174] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([175,159,174,174] : List Int) ([175,159,174,174] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0120
theorem StreamProof.Omission.case_0121 : StreamQ.polarity false (∃ l z r, ([177,161,178] : List Int) = l ++ r ∧ ([177,161,178] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([177,161,178] : List Int) ([177,161,178] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0121
theorem StreamProof.Omission.case_0122 : StreamQ.polarity false (∃ l z r, ([178,162,43,164] : List Int) = l ++ r ∧ ([178,162,43,164] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([178,162,43,164] : List Int) ([178,162,43,164] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0122
theorem StreamProof.Omission.case_0123 : StreamQ.polarity false (∃ l z r, ([181,165,1,2,1] : List Int) = l ++ r ∧ ([181,165,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([181,165,1,2,1] : List Int) ([181,165,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0123
theorem StreamProof.Omission.case_0124 : StreamQ.polarity false (∃ l z r, ([182,166,1,180,2,3,4,5] : List Int) = l ++ r ∧ ([182,166,1,180,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([182,166,1,180,2,3,4,5] : List Int) ([182,166,1,180,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0124
theorem StreamProof.Omission.case_0125 : StreamQ.polarity false (∃ l z r, ([188,172,187,183,184,185] : List Int) = l ++ r ∧ ([188,172,187,183,184,185] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([188,172,187,183,184,185] : List Int) ([188,172,187,183,184,185] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0125
theorem StreamProof.Omission.case_0126 : StreamQ.polarity false (∃ l z r, ([189,1,2,1,3,4] : List Int) = l ++ r ∧ ([189,1,2,1,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([189,1,2,1,3,4] : List Int) ([189,1,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0126
theorem StreamProof.Omission.case_0127 : StreamQ.polarity false (∃ l z r, ([19,13,1,2,1,1] : List Int) = l ++ r ∧ ([19,13,1,2,1,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([19,13,1,2,1,1] : List Int) ([19,13,1,2,1,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0127
theorem StreamProof.Omission.case_0128 : StreamQ.polarity false (∃ l z r, ([191,174,1,2,3,4] : List Int) = l ++ r ∧ ([191,174,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([191,174,1,2,3,4] : List Int) ([191,174,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0128
theorem StreamProof.Omission.case_0129 : StreamQ.polarity false (∃ l z r, ([193,176,192] : List Int) = l ++ r ∧ ([193,176,192] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([193,176,192] : List Int) ([193,176,192] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0129
theorem StreamProof.Omission.case_0130 : StreamQ.polarity false (∃ l z r, ([195,1,2] : List Int) = l ++ r ∧ ([195,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([195,1,2] : List Int) ([195,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0130
theorem StreamProof.Omission.case_0131 : StreamQ.polarity false (∃ l z r, ([196,1,2,1] : List Int) = l ++ r ∧ ([196,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([196,1,2,1] : List Int) ([196,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0131
theorem StreamProof.Omission.case_0132 : StreamQ.polarity false (∃ l z r, ([197,1,2,3] : List Int) = l ++ r ∧ ([197,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([197,1,2,3] : List Int) ([197,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0132
theorem StreamProof.Omission.case_0133 : StreamQ.polarity false (∃ l z r, ([199,183,1,2,3,4,5,203] : List Int) = l ++ r ∧ ([199,183,1,2,3,4,5,203] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([199,183,1,2,3,4,5,203] : List Int) ([199,183,1,2,3,4,5,203] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0133
theorem StreamProof.Omission.case_0134 : StreamQ.polarity false (∃ l z r, ([2,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([2,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,1,2,3,4,5,6] : List Int) ([2,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0134
theorem StreamProof.Omission.case_0135 : StreamQ.polarity false (∃ l z r, ([20,17,1,2] : List Int) = l ++ r ∧ ([20,17,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([20,17,1,2] : List Int) ([20,17,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0135
theorem StreamProof.Omission.case_0136 : StreamQ.polarity false (∃ l z r, ([201,185,200,1] : List Int) = l ++ r ∧ ([201,185,200,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([201,185,200,1] : List Int) ([201,185,200,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0136
theorem StreamProof.Omission.case_0137 : StreamQ.polarity false (∃ l z r, ([202,186,203] : List Int) = l ++ r ∧ ([202,186,203] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([202,186,203] : List Int) ([202,186,203] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0137
theorem StreamProof.Omission.case_0138 : StreamQ.polarity false (∃ l z r, ([204,188,198,203] : List Int) = l ++ r ∧ ([204,188,198,203] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([204,188,198,203] : List Int) ([204,188,198,203] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0138
theorem StreamProof.Omission.case_0139 : StreamQ.polarity false (∃ l z r, ([208,177,1,2] : List Int) = l ++ r ∧ ([208,177,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([208,177,1,2] : List Int) ([208,177,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0139
theorem StreamProof.Omission.case_0140 : StreamQ.polarity false (∃ l z r, ([209,179,1,2,21,208,3,1] : List Int) = l ++ r ∧ ([209,179,1,2,21,208,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([209,179,1,2,21,208,3,1] : List Int) ([209,179,1,2,21,208,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0140
theorem StreamProof.Omission.case_0141 : StreamQ.polarity false (∃ l z r, ([21,18,1,2,1,3,1] : List Int) = l ++ r ∧ ([21,18,1,2,1,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([21,18,1,2,1,3,1] : List Int) ([21,18,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0141
theorem StreamProof.Omission.case_0142 : StreamQ.polarity false (∃ l z r, ([210,180,1,2,1] : List Int) = l ++ r ∧ ([210,180,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([210,180,1,2,1] : List Int) ([210,180,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0142
theorem StreamProof.Omission.case_0143 : StreamQ.polarity false (∃ l z r, ([212,181,1,208,211,2,1,3] : List Int) = l ++ r ∧ ([212,181,1,208,211,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([212,181,1,208,211,2,1,3] : List Int) ([212,181,1,208,211,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0143
theorem StreamProof.Omission.case_0144 : StreamQ.polarity false (∃ l z r, ([214,1,2,3,4,1,21,5,6,7] : List Int) = l ++ r ∧ ([214,1,2,3,4,1,21,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([214,1,2,3,4,1,21,5,6,7] : List Int) ([214,1,2,3,4,1,21,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0144
theorem StreamProof.Omission.case_0145 : StreamQ.polarity false (∃ l z r, ([215,301,1,2,2,2,1,3] : List Int) = l ++ r ∧ ([215,301,1,2,2,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([215,301,1,2,2,2,1,3] : List Int) ([215,301,1,2,2,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0145
theorem StreamProof.Omission.case_0146 : StreamQ.polarity false (∃ l z r, ([216,1,2] : List Int) = l ++ r ∧ ([216,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([216,1,2] : List Int) ([216,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0146
theorem StreamProof.Omission.case_0147 : StreamQ.polarity false (∃ l z r, ([22,19,1,2,223,1] : List Int) = l ++ r ∧ ([22,19,1,2,223,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([22,19,1,2,223,1] : List Int) ([22,19,1,2,223,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0147
theorem StreamProof.Omission.case_0148 : StreamQ.polarity false (∃ l z r, ([220,302,304,1,2] : List Int) = l ++ r ∧ ([220,302,304,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([220,302,304,1,2] : List Int) ([220,302,304,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0148
theorem StreamProof.Omission.case_0149 : StreamQ.polarity false (∃ l z r, ([221,1,2] : List Int) = l ++ r ∧ ([221,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([221,1,2] : List Int) ([221,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0149
theorem StreamProof.Omission.case_0150 : StreamQ.polarity false (∃ l z r, ([222,1,2,3,31,1,240,71,4] : List Int) = l ++ r ∧ ([222,1,2,3,31,1,240,71,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([222,1,2,3,31,1,240,71,4] : List Int) ([222,1,2,3,31,1,240,71,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0150
theorem StreamProof.Omission.case_0151 : StreamQ.polarity false (∃ l z r, ([224,191,10,4] : List Int) = l ++ r ∧ ([224,191,10,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([224,191,10,4] : List Int) ([224,191,10,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0151
theorem StreamProof.Omission.case_0152 : StreamQ.polarity false (∃ l z r, ([228,195,1,2,3,4] : List Int) = l ++ r ∧ ([228,195,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([228,195,1,2,3,4] : List Int) ([228,195,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0152
theorem StreamProof.Omission.case_0153 : StreamQ.polarity false (∃ l z r, ([234,201,17] : List Int) = l ++ r ∧ ([234,201,17] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([234,201,17] : List Int) ([234,201,17] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0153
theorem StreamProof.Omission.case_0154 : StreamQ.polarity false (∃ l z r, ([235,1,16,4,238,2,2,3,4] : List Int) = l ++ r ∧ ([235,1,16,4,238,2,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([235,1,16,4,238,2,2,3,4] : List Int) ([235,1,16,4,238,2,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0154
theorem StreamProof.Omission.case_0155 : StreamQ.polarity false (∃ l z r, ([236,16,6,16,9] : List Int) = l ++ r ∧ ([236,16,6,16,9] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([236,16,6,16,9] : List Int) ([236,16,6,16,9] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0155
theorem StreamProof.Omission.case_0156 : StreamQ.polarity false (∃ l z r, ([24,21,11,227,228,13,55,1] : List Int) = l ++ r ∧ ([24,21,11,227,228,13,55,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([24,21,11,227,228,13,55,1] : List Int) ([24,21,11,227,228,13,55,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0156
theorem StreamProof.Omission.case_0157 : StreamQ.polarity false (∃ l z r, ([240,207,1,2,3] : List Int) = l ++ r ∧ ([240,207,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([240,207,1,2,3] : List Int) ([240,207,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0157
theorem StreamProof.Omission.case_0158 : StreamQ.polarity false (∃ l z r, ([244,17,5] : List Int) = l ++ r ∧ ([244,17,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([244,17,5] : List Int) ([244,17,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0158
theorem StreamProof.Omission.case_0159 : StreamQ.polarity false (∃ l z r, ([245,213,247] : List Int) = l ++ r ∧ ([245,213,247] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([245,213,247] : List Int) ([245,213,247] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0159

theorem StreamProof.Omission.case_0160 : StreamQ.polarity false (∃ l z r, ([246,215,17,3,17,7,18,1,17] : List Int) = l ++ r ∧ ([246,215,17,3,17,7,18,1,17] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([246,215,17,3,17,7,18,1,17] : List Int) ([246,215,17,3,17,7,18,1,17] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0160
theorem StreamProof.Omission.case_0161 : StreamQ.polarity false (∃ l z r, ([248,217,2,18,4,17,6] : List Int) = l ++ r ∧ ([248,217,2,18,4,17,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([248,217,2,18,4,17,6] : List Int) ([248,217,2,18,4,17,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0161
theorem StreamProof.Omission.case_0162 : StreamQ.polarity false (∃ l z r, ([249,218,2,212,1,2] : List Int) = l ++ r ∧ ([249,218,2,212,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([249,218,2,212,1,2] : List Int) ([249,218,2,212,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0162
theorem StreamProof.Omission.case_0163 : StreamQ.polarity false (∃ l z r, ([25,22,20,2] : List Int) = l ++ r ∧ ([25,22,20,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([25,22,20,2] : List Int) ([25,22,20,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0163
theorem StreamProof.Omission.case_0164 : StreamQ.polarity false (∃ l z r, ([253,223,255] : List Int) = l ++ r ∧ ([253,223,255] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([253,223,255] : List Int) ([253,223,255] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0164
theorem StreamProof.Omission.case_0165 : StreamQ.polarity false (∃ l z r, ([254,224,255] : List Int) = l ++ r ∧ ([254,224,255] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([254,224,255] : List Int) ([254,224,255] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0165
theorem StreamProof.Omission.case_0166 : StreamQ.polarity false (∃ l z r, ([255,253,254] : List Int) = l ++ r ∧ ([255,253,254] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([255,253,254] : List Int) ([255,253,254] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0166
theorem StreamProof.Omission.case_0167 : StreamQ.polarity false (∃ l z r, ([257,225,64] : List Int) = l ++ r ∧ ([257,225,64] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([257,225,64] : List Int) ([257,225,64] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0167
theorem StreamProof.Omission.case_0168 : StreamQ.polarity false (∃ l z r, ([26,14,1,2,3] : List Int) = l ++ r ∧ ([26,14,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,14,1,2,3] : List Int) ([26,14,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0168
theorem StreamProof.Omission.case_0169 : StreamQ.polarity false (∃ l z r, ([260,228,1,2,259,3,258] : List Int) = l ++ r ∧ ([260,228,1,2,259,3,258] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([260,228,1,2,259,3,258] : List Int) ([260,228,1,2,259,3,258] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0169
theorem StreamProof.Omission.case_0170 : StreamQ.polarity false (∃ l z r, ([266,233,340] : List Int) = l ++ r ∧ ([266,233,340] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([266,233,340] : List Int) ([266,233,340] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0170
theorem StreamProof.Omission.case_0171 : StreamQ.polarity false (∃ l z r, ([268,235,340] : List Int) = l ++ r ∧ ([268,235,340] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([268,235,340] : List Int) ([268,235,340] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0171
theorem StreamProof.Omission.case_0172 : StreamQ.polarity false (∃ l z r, ([27,15,26] : List Int) = l ++ r ∧ ([27,15,26] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([27,15,26] : List Int) ([27,15,26] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0172
theorem StreamProof.Omission.case_0173 : StreamQ.polarity false (∃ l z r, ([275,40,263,2] : List Int) = l ++ r ∧ ([275,40,263,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([275,40,263,2] : List Int) ([275,40,263,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0173
theorem StreamProof.Omission.case_0174 : StreamQ.polarity false (∃ l z r, ([276,4,5] : List Int) = l ++ r ∧ ([276,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([276,4,5] : List Int) ([276,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0174
theorem StreamProof.Omission.case_0175 : StreamQ.polarity false (∃ l z r, ([277,241,263,263] : List Int) = l ++ r ∧ ([277,241,263,263] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([277,241,263,263] : List Int) ([277,241,263,263] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0175
theorem StreamProof.Omission.case_0176 : StreamQ.polarity false (∃ l z r, ([280,244,299] : List Int) = l ++ r ∧ ([280,244,299] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([280,244,299] : List Int) ([280,244,299] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0176
theorem StreamProof.Omission.case_0177 : StreamQ.polarity false (∃ l z r, ([281,245,64] : List Int) = l ++ r ∧ ([281,245,64] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([281,245,64] : List Int) ([281,245,64] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0177
theorem StreamProof.Omission.case_0178 : StreamQ.polarity false (∃ l z r, ([282,1,2,3,4,127,133,138,5] : List Int) = l ++ r ∧ ([282,1,2,3,4,127,133,138,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([282,1,2,3,4,127,133,138,5] : List Int) ([282,1,2,3,4,127,133,138,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0178
theorem StreamProof.Omission.case_0179 : StreamQ.polarity false (∃ l z r, ([283,112,1,2] : List Int) = l ++ r ∧ ([283,112,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([283,112,1,2] : List Int) ([283,112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0179
theorem StreamProof.Omission.case_0180 : StreamQ.polarity false (∃ l z r, ([284,113,1,2,3] : List Int) = l ++ r ∧ ([284,113,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([284,113,1,2,3] : List Int) ([284,113,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0180
theorem StreamProof.Omission.case_0181 : StreamQ.polarity false (∃ l z r, ([289,1,294,2,3,4] : List Int) = l ++ r ∧ ([289,1,294,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([289,1,294,2,3,4] : List Int) ([289,1,294,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0181
theorem StreamProof.Omission.case_0182 : StreamQ.polarity false (∃ l z r, ([290,1,2,3] : List Int) = l ++ r ∧ ([290,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([290,1,2,3] : List Int) ([290,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0182
theorem StreamProof.Omission.case_0183 : StreamQ.polarity false (∃ l z r, ([291,1,2,24,26,3,2,4] : List Int) = l ++ r ∧ ([291,1,2,24,26,3,2,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([291,1,2,24,26,3,2,4] : List Int) ([291,1,2,24,26,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0183
theorem StreamProof.Omission.case_0184 : StreamQ.polarity false (∃ l z r, ([297,254,1,2] : List Int) = l ++ r ∧ ([297,254,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([297,254,1,2] : List Int) ([297,254,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0184
theorem StreamProof.Omission.case_0185 : StreamQ.polarity false (∃ l z r, ([298,1,2,336] : List Int) = l ++ r ∧ ([298,1,2,336] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([298,1,2,336] : List Int) ([298,1,2,336] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0185
theorem StreamProof.Omission.case_0186 : StreamQ.polarity false (∃ l z r, ([300,1,2,3,4,5,2,3] : List Int) = l ++ r ∧ ([300,1,2,3,4,5,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([300,1,2,3,4,5,2,3] : List Int) ([300,1,2,3,4,5,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0186
theorem StreamProof.Omission.case_0187 : StreamQ.polarity false (∃ l z r, ([301,258,350] : List Int) = l ++ r ∧ ([301,258,350] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([301,258,350] : List Int) ([301,258,350] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0187
theorem StreamProof.Omission.case_0188 : StreamQ.polarity false (∃ l z r, ([302,259,1,2] : List Int) = l ++ r ∧ ([302,259,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([302,259,1,2] : List Int) ([302,259,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0188
theorem StreamProof.Omission.case_0189 : StreamQ.polarity false (∃ l z r, ([305,263,350,300,3] : List Int) = l ++ r ∧ ([305,263,350,300,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([305,263,350,300,3] : List Int) ([305,263,350,300,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0189
theorem StreamProof.Omission.case_0190 : StreamQ.polarity false (∃ l z r, ([307,265,304] : List Int) = l ++ r ∧ ([307,265,304] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([307,265,304] : List Int) ([307,265,304] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0190
theorem StreamProof.Omission.case_0191 : StreamQ.polarity false (∃ l z r, ([312,1,2,3,4,5] : List Int) = l ++ r ∧ ([312,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([312,1,2,3,4,5] : List Int) ([312,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0191
theorem StreamProof.Omission.case_0192 : StreamQ.polarity false (∃ l z r, ([313,272,1,1,31] : List Int) = l ++ r ∧ ([313,272,1,1,31] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([313,272,1,1,31] : List Int) ([313,272,1,1,31] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0192
theorem StreamProof.Omission.case_0193 : StreamQ.polarity false (∃ l z r, ([315,273,322,322,311] : List Int) = l ++ r ∧ ([315,273,322,322,311] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([315,273,322,322,311] : List Int) ([315,273,322,322,311] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0193
theorem StreamProof.Omission.case_0194 : StreamQ.polarity false (∃ l z r, ([316,271,322,322] : List Int) = l ++ r ∧ ([316,271,322,322] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([316,271,322,322] : List Int) ([316,271,322,322] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0194
theorem StreamProof.Omission.case_0195 : StreamQ.polarity false (∃ l z r, ([317,274,322,322] : List Int) = l ++ r ∧ ([317,274,322,322] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([317,274,322,322] : List Int) ([317,274,322,322] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0195
theorem StreamProof.Omission.case_0196 : StreamQ.polarity false (∃ l z r, ([318,275,319] : List Int) = l ++ r ∧ ([318,275,319] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([318,275,319] : List Int) ([318,275,319] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0196
theorem StreamProof.Omission.case_0197 : StreamQ.polarity false (∃ l z r, ([319,276,1,318,287,1,2,3] : List Int) = l ++ r ∧ ([319,276,1,318,287,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([319,276,1,318,287,1,2,3] : List Int) ([319,276,1,318,287,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0197
theorem StreamProof.Omission.case_0198 : StreamQ.polarity false (∃ l z r, ([325,280,1,2,3,4,5] : List Int) = l ++ r ∧ ([325,280,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([325,280,1,2,3,4,5] : List Int) ([325,280,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0198
theorem StreamProof.Omission.case_0199 : StreamQ.polarity false (∃ l z r, ([326,27,27,40,40,43,45,11,11] : List Int) = l ++ r ∧ ([326,27,27,40,40,43,45,11,11] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([326,27,27,40,40,43,45,11,11] : List Int) ([326,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0199
theorem StreamProof.Omission.case_0200 : StreamQ.polarity false (∃ l z r, ([327,27,27,40,40,43,45,11,11] : List Int) = l ++ r ∧ ([327,27,27,40,40,43,45,11,11] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([327,27,27,40,40,43,45,11,11] : List Int) ([327,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0200
theorem StreamProof.Omission.case_0201 : StreamQ.polarity false (∃ l z r, ([332,27,27,40,40,43,45,11,11] : List Int) = l ++ r ∧ ([332,27,27,40,40,43,45,11,11] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([332,27,27,40,40,43,45,11,11] : List Int) ([332,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0201
theorem StreamProof.Omission.case_0202 : StreamQ.polarity false (∃ l z r, ([334,27,27,40,40,43,45,11,11] : List Int) = l ++ r ∧ ([334,27,27,40,40,43,45,11,11] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([334,27,27,40,40,43,45,11,11] : List Int) ([334,27,27,40,40,43,45,11,11] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0202
theorem StreamProof.Omission.case_0203 : StreamQ.polarity false (∃ l z r, ([338,285,1,5,2] : List Int) = l ++ r ∧ ([338,285,1,5,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([338,285,1,5,2] : List Int) ([338,285,1,5,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0203
theorem StreamProof.Omission.case_0204 : StreamQ.polarity false (∃ l z r, ([343,291,8,1965] : List Int) = l ++ r ∧ ([343,291,8,1965] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([343,291,8,1965] : List Int) ([343,291,8,1965] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0204
theorem StreamProof.Omission.case_0205 : StreamQ.polarity false (∃ l z r, ([346,296,1,2,15,1958,1] : List Int) = l ++ r ∧ ([346,296,1,2,15,1958,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([346,296,1,2,15,1958,1] : List Int) ([346,296,1,2,15,1958,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0205
theorem StreamProof.Omission.case_0206 : StreamQ.polarity false (∃ l z r, ([348,298,346,347,258,259,346,347] : List Int) = l ++ r ∧ ([348,298,346,347,258,259,346,347] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([348,298,346,347,258,259,346,347] : List Int) ([348,298,346,347,258,259,346,347] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0206
theorem StreamProof.Omission.case_0207 : StreamQ.polarity false (∃ l z r, ([351,307,1,1958] : List Int) = l ++ r ∧ ([351,307,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([351,307,1,1958] : List Int) ([351,307,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0207
theorem StreamProof.Omission.case_0208 : StreamQ.polarity false (∃ l z r, ([352,308,1,2,5,3,3,4,40] : List Int) = l ++ r ∧ ([352,308,1,2,5,3,3,4,40] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([352,308,1,2,5,3,3,4,40] : List Int) ([352,308,1,2,5,3,3,4,40] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0208
theorem StreamProof.Omission.case_0209 : StreamQ.polarity false (∃ l z r, ([353,48,7,311,312,2,352,354] : List Int) = l ++ r ∧ ([353,48,7,311,312,2,352,354] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([353,48,7,311,312,2,352,354] : List Int) ([353,48,7,311,312,2,352,354] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0209
theorem StreamProof.Omission.case_0210 : StreamQ.polarity false (∃ l z r, ([36,30,34,35] : List Int) = l ++ r ∧ ([36,30,34,35] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([36,30,34,35] : List Int) ([36,30,34,35] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0210
theorem StreamProof.Omission.case_0211 : StreamQ.polarity false (∃ l z r, ([38,32,1,2,39,44,3,39,44,4] : List Int) = l ++ r ∧ ([38,32,1,2,39,44,3,39,44,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([38,32,1,2,39,44,3,39,44,4] : List Int) ([38,32,1,2,39,44,3,39,44,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0211
theorem StreamProof.Omission.case_0212 : StreamQ.polarity false (∃ l z r, ([39,33,1,2] : List Int) = l ++ r ∧ ([39,33,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([39,33,1,2] : List Int) ([39,33,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0212
theorem StreamProof.Omission.case_0213 : StreamQ.polarity false (∃ l z r, ([4,1,3,6,2,3,4] : List Int) = l ++ r ∧ ([4,1,3,6,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([4,1,3,6,2,3,4] : List Int) ([4,1,3,6,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0213
theorem StreamProof.Omission.case_0214 : StreamQ.polarity false (∃ l z r, ([40,34,1,39,2,1,39,39,3,1] : List Int) = l ++ r ∧ ([40,34,1,39,2,1,39,39,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([40,34,1,39,2,1,39,39,3,1] : List Int) ([40,34,1,39,2,1,39,39,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0214
theorem StreamProof.Omission.case_0215 : StreamQ.polarity false (∃ l z r, ([41,35,39] : List Int) = l ++ r ∧ ([41,35,39] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([41,35,39] : List Int) ([41,35,39] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0215
theorem StreamProof.Omission.case_0216 : StreamQ.polarity false (∃ l z r, ([42,36,43,2,39] : List Int) = l ++ r ∧ ([42,36,43,2,39] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([42,36,43,2,39] : List Int) ([42,36,43,2,39] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0216
theorem StreamProof.Omission.case_0217 : StreamQ.polarity false (∃ l z r, ([45,39,1,2,3,4] : List Int) = l ++ r ∧ ([45,39,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([45,39,1,2,3,4] : List Int) ([45,39,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0217
theorem StreamProof.Omission.case_0218 : StreamQ.polarity false (∃ l z r, ([46,40,45] : List Int) = l ++ r ∧ ([46,40,45] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([46,40,45] : List Int) ([46,40,45] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0218
theorem StreamProof.Omission.case_0219 : StreamQ.polarity false (∃ l z r, ([49,43,54] : List Int) = l ++ r ∧ ([49,43,54] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([49,43,54] : List Int) ([49,43,54] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0219
theorem StreamProof.Omission.case_0220 : StreamQ.polarity false (∃ l z r, ([5,1,2,3] : List Int) = l ++ r ∧ ([5,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,1,2,3] : List Int) ([5,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0220
theorem StreamProof.Omission.case_0221 : StreamQ.polarity false (∃ l z r, ([50,44,1,2,39,2,54] : List Int) = l ++ r ∧ ([50,44,1,2,39,2,54] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([50,44,1,2,39,2,54] : List Int) ([50,44,1,2,39,2,54] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0221
theorem StreamProof.Omission.case_0222 : StreamQ.polarity false (∃ l z r, ([52,46,1,2] : List Int) = l ++ r ∧ ([52,46,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([52,46,1,2] : List Int) ([52,46,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0222
theorem StreamProof.Omission.case_0223 : StreamQ.polarity false (∃ l z r, ([53,47,1,2] : List Int) = l ++ r ∧ ([53,47,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([53,47,1,2] : List Int) ([53,47,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0223
theorem StreamProof.Omission.case_0224 : StreamQ.polarity false (∃ l z r, ([55,294,54] : List Int) = l ++ r ∧ ([55,294,54] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([55,294,54] : List Int) ([55,294,54] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0224
theorem StreamProof.Omission.case_0225 : StreamQ.polarity false (∃ l z r, ([58,51,1,2] : List Int) = l ++ r ∧ ([58,51,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([58,51,1,2] : List Int) ([58,51,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0225
theorem StreamProof.Omission.case_0226 : StreamQ.polarity false (∃ l z r, ([59,52,1,2,1] : List Int) = l ++ r ∧ ([59,52,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([59,52,1,2,1] : List Int) ([59,52,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0226
theorem StreamProof.Omission.case_0227 : StreamQ.polarity false (∃ l z r, ([60,53,59,1] : List Int) = l ++ r ∧ ([60,53,59,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([60,53,59,1] : List Int) ([60,53,59,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0227
theorem StreamProof.Omission.case_0228 : StreamQ.polarity false (∃ l z r, ([61,54,56] : List Int) = l ++ r ∧ ([61,54,56] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([61,54,56] : List Int) ([61,54,56] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0228
theorem StreamProof.Omission.case_0229 : StreamQ.polarity false (∃ l z r, ([62,55,51,54] : List Int) = l ++ r ∧ ([62,55,51,54] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([62,55,51,54] : List Int) ([62,55,51,54] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0229
theorem StreamProof.Omission.case_0230 : StreamQ.polarity false (∃ l z r, ([63,56,1,2] : List Int) = l ++ r ∧ ([63,56,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([63,56,1,2] : List Int) ([63,56,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0230
theorem StreamProof.Omission.case_0231 : StreamQ.polarity false (∃ l z r, ([67,61,29,1,2,3,4] : List Int) = l ++ r ∧ ([67,61,29,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([67,61,29,1,2,3,4] : List Int) ([67,61,29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0231
theorem StreamProof.Omission.case_0232 : StreamQ.polarity false (∃ l z r, ([69,4,5] : List Int) = l ++ r ∧ ([69,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([69,4,5] : List Int) ([69,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0232
theorem StreamProof.Omission.case_0233 : StreamQ.polarity false (∃ l z r, ([70,258,259,260] : List Int) = l ++ r ∧ ([70,258,259,260] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([70,258,259,260] : List Int) ([70,258,259,260] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0233
theorem StreamProof.Omission.case_0234 : StreamQ.polarity false (∃ l z r, ([71,36,240] : List Int) = l ++ r ∧ ([71,36,240] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([71,36,240] : List Int) ([71,36,240] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0234
theorem StreamProof.Omission.case_0235 : StreamQ.polarity false (∃ l z r, ([72,64,1,33] : List Int) = l ++ r ∧ ([72,64,1,33] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([72,64,1,33] : List Int) ([72,64,1,33] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0235
theorem StreamProof.Omission.case_0236 : StreamQ.polarity false (∃ l z r, ([74,66,76] : List Int) = l ++ r ∧ ([74,66,76] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([74,66,76] : List Int) ([74,66,76] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0236
theorem StreamProof.Omission.case_0237 : StreamQ.polarity false (∃ l z r, ([75,60,67] : List Int) = l ++ r ∧ ([75,60,67] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([75,60,67] : List Int) ([75,60,67] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0237
theorem StreamProof.Omission.case_0238 : StreamQ.polarity false (∃ l z r, ([76,4,5,74] : List Int) = l ++ r ∧ ([76,4,5,74] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([76,4,5,74] : List Int) ([76,4,5,74] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0238
theorem StreamProof.Omission.case_0239 : StreamQ.polarity false (∃ l z r, ([77,62,1,2,1,3,20,2,4] : List Int) = l ++ r ∧ ([77,62,1,2,1,3,20,2,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([77,62,1,2,1,3,20,2,4] : List Int) ([77,62,1,2,1,3,20,2,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0239

theorem StreamProof.Omission.case_0240 : StreamQ.polarity false (∃ l z r, ([79,63,3,4,1,2,1,3,4,5] : List Int) = l ++ r ∧ ([79,63,3,4,1,2,1,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([79,63,3,4,1,2,1,3,4,5] : List Int) ([79,63,3,4,1,2,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0240
theorem StreamProof.Omission.case_0241 : StreamQ.polarity false (∃ l z r, ([8,3,2,2] : List Int) = l ++ r ∧ ([8,3,2,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,3,2,2] : List Int) ([8,3,2,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0241
theorem StreamProof.Omission.case_0242 : StreamQ.polarity false (∃ l z r, ([81,65,1,2,1,3,2] : List Int) = l ++ r ∧ ([81,65,1,2,1,3,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([81,65,1,2,1,3,2] : List Int) ([81,65,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0242
theorem StreamProof.Omission.case_0243 : StreamQ.polarity false (∃ l z r, ([85,31,1,2,1,86] : List Int) = l ++ r ∧ ([85,31,1,2,1,86] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([85,31,1,2,1,86] : List Int) ([85,31,1,2,1,86] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0243
theorem StreamProof.Omission.case_0244 : StreamQ.polarity false (∃ l z r, ([88,30,1,2,3] : List Int) = l ++ r ∧ ([88,30,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([88,30,1,2,3] : List Int) ([88,30,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0244
theorem StreamProof.Omission.case_0245 : StreamQ.polarity false (∃ l z r, ([89,32,82,87] : List Int) = l ++ r ∧ ([89,32,82,87] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([89,32,82,87] : List Int) ([89,32,82,87] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0245
theorem StreamProof.Omission.case_0246 : StreamQ.polarity false (∃ l z r, ([91,71,1,90,2,1] : List Int) = l ++ r ∧ ([91,71,1,90,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([91,71,1,90,2,1] : List Int) ([91,71,1,90,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0246
theorem StreamProof.Omission.case_0247 : StreamQ.polarity false (∃ l z r, ([92,72,91,1,1,1958] : List Int) = l ++ r ∧ ([92,72,91,1,1,1958] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([92,72,91,1,1,1958] : List Int) ([92,72,91,1,1,1958] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0247
theorem StreamProof.Omission.case_0248 : StreamQ.polarity false (∃ l z r, ([96,76,1,2,1,3,1] : List Int) = l ++ r ∧ ([96,76,1,2,1,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([96,76,1,2,1,3,1] : List Int) ([96,76,1,2,1,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0248
theorem StreamProof.Omission.case_0249 : StreamQ.polarity false (∃ l z r, ([12,1,2,3] : List Int) = l ++ r ∧ ([12,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([12,1,2,3] : List Int) ([12,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0249
theorem StreamProof.Omission.case_0250 : StreamQ.polarity false (∃ l z r, ([13,1,2,3] : List Int) = l ++ r ∧ ([13,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([13,1,2,3] : List Int) ([13,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0250
theorem StreamProof.Omission.case_0251 : StreamQ.polarity false (∃ l z r, ([14,1,2] : List Int) = l ++ r ∧ ([14,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([14,1,2] : List Int) ([14,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0251
theorem StreamProof.Omission.case_0252 : StreamQ.polarity false (∃ l z r, ([15,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([15,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([15,1,2,3,4,5,6] : List Int) ([15,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0252
theorem StreamProof.Omission.case_0253 : StreamQ.polarity false (∃ l z r, ([16,1,2] : List Int) = l ++ r ∧ ([16,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,1,2] : List Int) ([16,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0253
theorem StreamProof.Omission.case_0254 : StreamQ.polarity false (∃ l z r, ([18,1,2,3,4] : List Int) = l ++ r ∧ ([18,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([18,1,2,3,4] : List Int) ([18,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0254
theorem StreamProof.Omission.case_0255 : StreamQ.polarity false (∃ l z r, ([19,1,2,3] : List Int) = l ++ r ∧ ([19,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([19,1,2,3] : List Int) ([19,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0255
theorem StreamProof.Omission.case_0256 : StreamQ.polarity false (∃ l z r, ([2,1,2,3,4,5,6,7] : List Int) = l ++ r ∧ ([2,1,2,3,4,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([2,1,2,3,4,5,6,7] : List Int) ([2,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0256
theorem StreamProof.Omission.case_0257 : StreamQ.polarity false (∃ l z r, ([20,1,2] : List Int) = l ++ r ∧ ([20,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([20,1,2] : List Int) ([20,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0257
theorem StreamProof.Omission.case_0258 : StreamQ.polarity false (∃ l z r, ([21,1,2,3] : List Int) = l ++ r ∧ ([21,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([21,1,2,3] : List Int) ([21,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0258
theorem StreamProof.Omission.case_0259 : StreamQ.polarity false (∃ l z r, ([22,1,2] : List Int) = l ++ r ∧ ([22,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([22,1,2] : List Int) ([22,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0259
theorem StreamProof.Omission.case_0260 : StreamQ.polarity false (∃ l z r, ([23,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([23,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([23,1,2,3,4,5,6] : List Int) ([23,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0260
theorem StreamProof.Omission.case_0261 : StreamQ.polarity false (∃ l z r, ([24,1,2] : List Int) = l ++ r ∧ ([24,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([24,1,2] : List Int) ([24,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0261
theorem StreamProof.Omission.case_0262 : StreamQ.polarity false (∃ l z r, ([25,1,2] : List Int) = l ++ r ∧ ([25,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([25,1,2] : List Int) ([25,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0262
theorem StreamProof.Omission.case_0263 : StreamQ.polarity false (∃ l z r, ([26,1,2] : List Int) = l ++ r ∧ ([26,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,1,2] : List Int) ([26,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0263
theorem StreamProof.Omission.case_0264 : StreamQ.polarity false (∃ l z r, ([27,1,2,3,4] : List Int) = l ++ r ∧ ([27,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([27,1,2,3,4] : List Int) ([27,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0264
theorem StreamProof.Omission.case_0265 : StreamQ.polarity false (∃ l z r, ([28,1,2] : List Int) = l ++ r ∧ ([28,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([28,1,2] : List Int) ([28,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0265
theorem StreamProof.Omission.case_0266 : StreamQ.polarity false (∃ l z r, ([29,1,2,3,4] : List Int) = l ++ r ∧ ([29,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([29,1,2,3,4] : List Int) ([29,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0266
theorem StreamProof.Omission.case_0267 : StreamQ.polarity false (∃ l z r, ([3,1,2] : List Int) = l ++ r ∧ ([3,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,1,2] : List Int) ([3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0267
theorem StreamProof.Omission.case_0268 : StreamQ.polarity false (∃ l z r, ([30,1,2,3,4] : List Int) = l ++ r ∧ ([30,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([30,1,2,3,4] : List Int) ([30,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0268
theorem StreamProof.Omission.case_0269 : StreamQ.polarity false (∃ l z r, ([31,1,2] : List Int) = l ++ r ∧ ([31,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([31,1,2] : List Int) ([31,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0269
theorem StreamProof.Omission.case_0270 : StreamQ.polarity false (∃ l z r, ([32,1,2,3] : List Int) = l ++ r ∧ ([32,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([32,1,2,3] : List Int) ([32,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0270
theorem StreamProof.Omission.case_0271 : StreamQ.polarity false (∃ l z r, ([33,1,2,3,4,5] : List Int) = l ++ r ∧ ([33,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([33,1,2,3,4,5] : List Int) ([33,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0271
theorem StreamProof.Omission.case_0272 : StreamQ.polarity false (∃ l z r, ([35,1,2,3,4] : List Int) = l ++ r ∧ ([35,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([35,1,2,3,4] : List Int) ([35,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0272
theorem StreamProof.Omission.case_0273 : StreamQ.polarity false (∃ l z r, ([36,1,2] : List Int) = l ++ r ∧ ([36,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([36,1,2] : List Int) ([36,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0273
theorem StreamProof.Omission.case_0274 : StreamQ.polarity false (∃ l z r, ([37,1,2,3] : List Int) = l ++ r ∧ ([37,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([37,1,2,3] : List Int) ([37,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0274
theorem StreamProof.Omission.case_0275 : StreamQ.polarity false (∃ l z r, ([39,1,2] : List Int) = l ++ r ∧ ([39,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([39,1,2] : List Int) ([39,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0275
theorem StreamProof.Omission.case_0276 : StreamQ.polarity false (∃ l z r, ([4,1,2,3,4] : List Int) = l ++ r ∧ ([4,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([4,1,2,3,4] : List Int) ([4,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0276
theorem StreamProof.Omission.case_0277 : StreamQ.polarity false (∃ l z r, ([42,1,2,3] : List Int) = l ++ r ∧ ([42,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([42,1,2,3] : List Int) ([42,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0277
theorem StreamProof.Omission.case_0278 : StreamQ.polarity false (∃ l z r, ([43,1,2,3,4,5,1] : List Int) = l ++ r ∧ ([43,1,2,3,4,5,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([43,1,2,3,4,5,1] : List Int) ([43,1,2,3,4,5,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0278
theorem StreamProof.Omission.case_0279 : StreamQ.polarity false (∃ l z r, ([44,1,2,51,3] : List Int) = l ++ r ∧ ([44,1,2,51,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([44,1,2,51,3] : List Int) ([44,1,2,51,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0279
theorem StreamProof.Omission.case_0280 : StreamQ.polarity false (∃ l z r, ([45,1,2] : List Int) = l ++ r ∧ ([45,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([45,1,2] : List Int) ([45,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0280
theorem StreamProof.Omission.case_0281 : StreamQ.polarity false (∃ l z r, ([47,1,2,3] : List Int) = l ++ r ∧ ([47,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([47,1,2,3] : List Int) ([47,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0281
theorem StreamProof.Omission.case_0282 : StreamQ.polarity false (∃ l z r, ([48,1,2,3] : List Int) = l ++ r ∧ ([48,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([48,1,2,3] : List Int) ([48,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0282
theorem StreamProof.Omission.case_0283 : StreamQ.polarity false (∃ l z r, ([49,1,2,3] : List Int) = l ++ r ∧ ([49,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([49,1,2,3] : List Int) ([49,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0283
theorem StreamProof.Omission.case_0284 : StreamQ.polarity false (∃ l z r, ([5,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([5,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([5,1,2,3,4,5,6] : List Int) ([5,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0284
theorem StreamProof.Omission.case_0285 : StreamQ.polarity false (∃ l z r, ([50,1,2,3,4] : List Int) = l ++ r ∧ ([50,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([50,1,2,3,4] : List Int) ([50,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0285
theorem StreamProof.Omission.case_0286 : StreamQ.polarity false (∃ l z r, ([51,1,2,3,1] : List Int) = l ++ r ∧ ([51,1,2,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([51,1,2,3,1] : List Int) ([51,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0286
theorem StreamProof.Omission.case_0287 : StreamQ.polarity false (∃ l z r, ([52,1,2,3,4] : List Int) = l ++ r ∧ ([52,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([52,1,2,3,4] : List Int) ([52,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0287
theorem StreamProof.Omission.case_0288 : StreamQ.polarity false (∃ l z r, ([53,1,2] : List Int) = l ++ r ∧ ([53,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([53,1,2] : List Int) ([53,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0288
theorem StreamProof.Omission.case_0289 : StreamQ.polarity false (∃ l z r, ([54,1,2,3,4,5] : List Int) = l ++ r ∧ ([54,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([54,1,2,3,4,5] : List Int) ([54,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0289
theorem StreamProof.Omission.case_0290 : StreamQ.polarity false (∃ l z r, ([58,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([58,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([58,1,2,3,4,5,6] : List Int) ([58,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0290
theorem StreamProof.Omission.case_0291 : StreamQ.polarity false (∃ l z r, ([59,1,2] : List Int) = l ++ r ∧ ([59,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([59,1,2] : List Int) ([59,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0291
theorem StreamProof.Omission.case_0292 : StreamQ.polarity false (∃ l z r, ([6,1,2,3,4,5] : List Int) = l ++ r ∧ ([6,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([6,1,2,3,4,5] : List Int) ([6,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0292
theorem StreamProof.Omission.case_0293 : StreamQ.polarity false (∃ l z r, ([61,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([61,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([61,1,2,3,4,5,6] : List Int) ([61,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0293
theorem StreamProof.Omission.case_0294 : StreamQ.polarity false (∃ l z r, ([62,1,2,3,3,51] : List Int) = l ++ r ∧ ([62,1,2,3,51,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([62,1,2,3,3,51] : List Int) ([62,1,2,3,51,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0294
theorem StreamProof.Omission.case_0295 : StreamQ.polarity false (∃ l z r, ([63,1,2,3,17,56,4] : List Int) = l ++ r ∧ ([63,1,2,3,56,17,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([63,1,2,3,17,56,4] : List Int) ([63,1,2,3,56,17,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0295
theorem StreamProof.Omission.case_0296 : StreamQ.polarity false (∃ l z r, ([64,1,2,3] : List Int) = l ++ r ∧ ([64,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([64,1,2,3] : List Int) ([64,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0296
theorem StreamProof.Omission.case_0297 : StreamQ.polarity false (∃ l z r, ([65,1,2,3,4,5,6,7,8,9] : List Int) = l ++ r ∧ ([65,1,2,3,4,5,6,7,8,9] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([65,1,2,3,4,5,6,7,8,9] : List Int) ([65,1,2,3,4,5,6,7,8,9] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0297
theorem StreamProof.Omission.case_0298 : StreamQ.polarity false (∃ l z r, ([66,1,2,3,4] : List Int) = l ++ r ∧ ([66,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([66,1,2,3,4] : List Int) ([66,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0298
theorem StreamProof.Omission.case_0299 : StreamQ.polarity false (∃ l z r, ([67,1,2] : List Int) = l ++ r ∧ ([67,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([67,1,2] : List Int) ([67,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0299
theorem StreamProof.Omission.case_0300 : StreamQ.polarity false (∃ l z r, ([68,1,2,3] : List Int) = l ++ r ∧ ([68,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([68,1,2,3] : List Int) ([68,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0300
theorem StreamProof.Omission.case_0301 : StreamQ.polarity false (∃ l z r, ([69,1,2,3,4,5,6,7] : List Int) = l ++ r ∧ ([69,1,2,3,4,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([69,1,2,3,4,5,6,7] : List Int) ([69,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0301
theorem StreamProof.Omission.case_0302 : StreamQ.polarity false (∃ l z r, ([7,1,2] : List Int) = l ++ r ∧ ([7,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([7,1,2] : List Int) ([7,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0302
theorem StreamProof.Omission.case_0303 : StreamQ.polarity false (∃ l z r, ([70,1,2,3] : List Int) = l ++ r ∧ ([70,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([70,1,2,3] : List Int) ([70,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0303
theorem StreamProof.Omission.case_0304 : StreamQ.polarity false (∃ l z r, ([71,1,2,3,4] : List Int) = l ++ r ∧ ([71,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([71,1,2,3,4] : List Int) ([71,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0304
theorem StreamProof.Omission.case_0305 : StreamQ.polarity false (∃ l z r, ([72,1,2,3,4,5,6,7] : List Int) = l ++ r ∧ ([72,1,2,3,4,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([72,1,2,3,4,5,6,7] : List Int) ([72,1,2,3,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0305
theorem StreamProof.Omission.case_0306 : StreamQ.polarity false (∃ l z r, ([75,1,2,3,4] : List Int) = l ++ r ∧ ([75,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([75,1,2,3,4] : List Int) ([75,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0306
theorem StreamProof.Omission.case_0307 : StreamQ.polarity false (∃ l z r, ([76,1,2,3,4] : List Int) = l ++ r ∧ ([76,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([76,1,2,3,4] : List Int) ([76,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0307
theorem StreamProof.Omission.case_0308 : StreamQ.polarity false (∃ l z r, ([77,1,2,3] : List Int) = l ++ r ∧ ([77,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([77,1,2,3] : List Int) ([77,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0308
theorem StreamProof.Omission.case_0309 : StreamQ.polarity false (∃ l z r, ([8,1,2,3] : List Int) = l ++ r ∧ ([8,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,1,2,3] : List Int) ([8,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0309
theorem StreamProof.Omission.case_0310 : StreamQ.polarity false (∃ l z r, ([80,1,2,3,4] : List Int) = l ++ r ∧ ([80,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([80,1,2,3,4] : List Int) ([80,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0310
theorem StreamProof.Omission.case_0311 : StreamQ.polarity false (∃ l z r, ([83,1,2,3,4,5] : List Int) = l ++ r ∧ ([83,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([83,1,2,3,4,5] : List Int) ([83,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0311
theorem StreamProof.Omission.case_0312 : StreamQ.polarity false (∃ l z r, ([84,1,2,3,4,5] : List Int) = l ++ r ∧ ([84,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([84,1,2,3,4,5] : List Int) ([84,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0312
theorem StreamProof.Omission.case_0313 : StreamQ.polarity false (∃ l z r, ([85,1,2,3,4,5] : List Int) = l ++ r ∧ ([85,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([85,1,2,3,4,5] : List Int) ([85,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0313
theorem StreamProof.Omission.case_0314 : StreamQ.polarity false (∃ l z r, ([86,1,2] : List Int) = l ++ r ∧ ([86,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([86,1,2] : List Int) ([86,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0314
theorem StreamProof.Omission.case_0315 : StreamQ.polarity false (∃ l z r, ([9,1,2,3] : List Int) = l ++ r ∧ ([9,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([9,1,2,3] : List Int) ([9,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0315
theorem StreamProof.Omission.case_0316 : StreamQ.polarity false (∃ l z r, ([90,1,2,3,4] : List Int) = l ++ r ∧ ([90,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([90,1,2,3,4] : List Int) ([90,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0316
theorem StreamProof.Omission.case_0317 : StreamQ.polarity false (∃ l z r, ([91,1,2,3,4] : List Int) = l ++ r ∧ ([91,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([91,1,2,3,4] : List Int) ([91,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0317
theorem StreamProof.Omission.case_0318 : StreamQ.polarity false (∃ l z r, ([92,1,2,3] : List Int) = l ++ r ∧ ([92,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([92,1,2,3] : List Int) ([92,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0318
theorem StreamProof.Omission.case_0319 : StreamQ.polarity false (∃ l z r, ([93,7,2,5,43] : List Int) = l ++ r ∧ ([93,2,7,43,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([93,7,2,5,43] : List Int) ([93,2,7,43,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0319

theorem StreamProof.Omission.case_0320 : StreamQ.polarity false (∃ l z r, ([94,1,1,2026,2] : List Int) = l ++ r ∧ ([94,1,2026,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([94,1,1,2026,2] : List Int) ([94,1,2026,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0320
theorem StreamProof.Omission.case_0321 : StreamQ.polarity false (∃ l z r, ([96,1,2,3] : List Int) = l ++ r ∧ ([96,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([96,1,2,3] : List Int) ([96,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0321
theorem StreamProof.Omission.case_0322 : StreamQ.polarity false (∃ l z r, ([100,1,2,1,14,180,3] : List Int) = l ++ r ∧ ([100,1,2,1,14,180,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([100,1,2,1,14,180,3] : List Int) ([100,1,2,1,14,180,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0322
theorem StreamProof.Omission.case_0323 : StreamQ.polarity true (∃ l z r, ([100,1,2,1,14,180,3] : List Int) = l ++ r ∧ ([100,1,66,2,1,14,180,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([100,1,2,1,14,180,3] : List Int) ([100,1,66,2,1,14,180,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0323
theorem StreamProof.Omission.case_0324 : StreamQ.polarity false (∃ l z r, ([101,1,2,3,4,3] : List Int) = l ++ r ∧ ([101,1,2,3,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([101,1,2,3,4,3] : List Int) ([101,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0324
theorem StreamProof.Omission.case_0325 : StreamQ.polarity false (∃ l z r, ([102,1,2] : List Int) = l ++ r ∧ ([102,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([102,1,2] : List Int) ([102,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0325
theorem StreamProof.Omission.case_0326 : StreamQ.polarity false (∃ l z r, ([103,1,2,1,3] : List Int) = l ++ r ∧ ([103,1,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([103,1,2,1,3] : List Int) ([103,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0326
theorem StreamProof.Omission.case_0327 : StreamQ.polarity false (∃ l z r, ([103,1,2,1,3] : List Int) = l ++ r ∧ ([103,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([103,1,2,1,3] : List Int) ([103,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0327
theorem StreamProof.Omission.case_0328 : StreamQ.polarity false (∃ l z r, ([105,1,18,2,30,80] : List Int) = l ++ r ∧ ([105,1,18,2,30,80] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([105,1,18,2,30,80] : List Int) ([105,1,18,2,30,80] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0328
theorem StreamProof.Omission.case_0329 : StreamQ.polarity true (∃ l z r, ([105,1,18,2,30,80] : List Int) = l ++ r ∧ ([105,1,6,18,2,30,80] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([105,1,18,2,30,80] : List Int) ([105,1,6,18,2,30,80] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0329
theorem StreamProof.Omission.case_0330 : StreamQ.polarity false (∃ l z r, ([106,1,12,2,1,3,4] : List Int) = l ++ r ∧ ([106,1,12,2,1,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([106,1,12,2,1,3,4] : List Int) ([106,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0330
theorem StreamProof.Omission.case_0331 : StreamQ.polarity true (∃ l z r, ([106,1,12,2,1,3,4] : List Int) = l ++ r ∧ ([106,1,12,2,1,3,6,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([106,1,12,2,1,3,4] : List Int) ([106,1,12,2,1,3,6,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0331
theorem StreamProof.Omission.case_0332 : StreamQ.polarity false (∃ l z r, ([108,1,2,109,90,3,190,90,4] : List Int) = l ++ r ∧ ([108,1,2,109,90,3,190,90,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([108,1,2,109,90,3,190,90,4] : List Int) ([108,1,2,109,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0332
theorem StreamProof.Omission.case_0333 : StreamQ.polarity false (∃ l z r, ([108,1,2,109,90,3,190,90,4] : List Int) = l ++ r ∧ ([108,1,2,109,90,3,109,90,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([108,1,2,109,90,3,190,90,4] : List Int) ([108,1,2,109,90,3,109,90,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0333
theorem StreamProof.Omission.case_0334 : StreamQ.polarity false (∃ l z r, ([109,1,2,30] : List Int) = l ++ r ∧ ([109,1,2,30] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([109,1,2,30] : List Int) ([109,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0334
theorem StreamProof.Omission.case_0335 : StreamQ.polarity false (∃ l z r, ([110,1,14,2,3] : List Int) = l ++ r ∧ ([110,1,14,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([110,1,14,2,3] : List Int) ([110,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0335
theorem StreamProof.Omission.case_0336 : StreamQ.polarity false (∃ l z r, ([111,1,2,3,3,4,5] : List Int) = l ++ r ∧ ([111,1,2,3,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([111,1,2,3,3,4,5] : List Int) ([111,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0336
theorem StreamProof.Omission.case_0337 : StreamQ.polarity true (∃ l z r, ([111,1,2,3,3,4,5] : List Int) = l ++ r ∧ ([111,1,2,3,3,4,74,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([111,1,2,3,3,4,5] : List Int) ([111,1,2,3,3,4,74,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0337
theorem StreamProof.Omission.case_0338 : StreamQ.polarity false (∃ l z r, ([112,1,2] : List Int) = l ++ r ∧ ([112,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([112,1,2] : List Int) ([112,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0338
theorem StreamProof.Omission.case_0339 : StreamQ.polarity false (∃ l z r, ([114,1,2] : List Int) = l ++ r ∧ ([114,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([114,1,2] : List Int) ([114,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0339
theorem StreamProof.Omission.case_0340 : StreamQ.polarity false (∃ l z r, ([116,1,2] : List Int) = l ++ r ∧ ([116,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([116,1,2] : List Int) ([116,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0340
theorem StreamProof.Omission.case_0341 : StreamQ.polarity false (∃ l z r, ([118,1,2] : List Int) = l ++ r ∧ ([118,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([118,1,2] : List Int) ([118,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0341
theorem StreamProof.Omission.case_0342 : StreamQ.polarity false (∃ l z r, ([12,1,2] : List Int) = l ++ r ∧ ([12,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([12,1,2] : List Int) ([12,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0342
theorem StreamProof.Omission.case_0343 : StreamQ.polarity false (∃ l z r, ([121,1,2,3] : List Int) = l ++ r ∧ ([121,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([121,1,2,3] : List Int) ([121,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0343
theorem StreamProof.Omission.case_0344 : StreamQ.polarity false (∃ l z r, ([122,1,2,20,30,3,1,4] : List Int) = l ++ r ∧ ([122,1,2,20,30,3,1,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([122,1,2,20,30,3,1,4] : List Int) ([122,1,2,20,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0344
theorem StreamProof.Omission.case_0345 : StreamQ.polarity false (∃ l z r, ([122,1,2,20,30,3,1,4] : List Int) = l ++ r ∧ ([122,1,2,30,3,1,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([122,1,2,20,30,3,1,4] : List Int) ([122,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0345
theorem StreamProof.Omission.case_0346 : StreamQ.polarity false (∃ l z r, ([127,1,2] : List Int) = l ++ r ∧ ([127,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([127,1,2] : List Int) ([127,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0346
theorem StreamProof.Omission.case_0347 : StreamQ.polarity false (∃ l z r, ([128,1,2,3,3,30] : List Int) = l ++ r ∧ ([128,1,2,3,3,30] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([128,1,2,3,3,30] : List Int) ([128,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0347
theorem StreamProof.Omission.case_0348 : StreamQ.polarity false (∃ l z r, ([128,1,2,3,3,30] : List Int) = l ++ r ∧ ([128,1,2,3,30] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([128,1,2,3,3,30] : List Int) ([128,1,2,3,30] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0348
theorem StreamProof.Omission.case_0349 : StreamQ.polarity false (∃ l z r, ([130,1,2,3,4,3] : List Int) = l ++ r ∧ ([130,1,2,3,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([130,1,2,3,4,3] : List Int) ([130,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0349
theorem StreamProof.Omission.case_0350 : StreamQ.polarity false (∃ l z r, ([130,1,2,3,4,3] : List Int) = l ++ r ∧ ([130,1,2,3,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([130,1,2,3,4,3] : List Int) ([130,1,2,3,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0350
theorem StreamProof.Omission.case_0351 : StreamQ.polarity false (∃ l z r, ([131,1,2,3,2] : List Int) = l ++ r ∧ ([131,1,2,3,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([131,1,2,3,2] : List Int) ([131,1,2,3,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0351
theorem StreamProof.Omission.case_0352 : StreamQ.polarity false (∃ l z r, ([132,1,2] : List Int) = l ++ r ∧ ([132,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([132,1,2] : List Int) ([132,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0352
theorem StreamProof.Omission.case_0353 : StreamQ.polarity false (∃ l z r, ([133,1,2,3] : List Int) = l ++ r ∧ ([133,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([133,1,2,3] : List Int) ([133,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0353
theorem StreamProof.Omission.case_0354 : StreamQ.polarity false (∃ l z r, ([136,1,2] : List Int) = l ++ r ∧ ([136,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([136,1,2] : List Int) ([136,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0354
theorem StreamProof.Omission.case_0355 : StreamQ.polarity false (∃ l z r, ([140,1,2,3,4,3] : List Int) = l ++ r ∧ ([140,1,2,3,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([140,1,2,3,4,3] : List Int) ([140,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0355
theorem StreamProof.Omission.case_0356 : StreamQ.polarity false (∃ l z r, ([141,1,2] : List Int) = l ++ r ∧ ([141,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([141,1,2] : List Int) ([141,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0356
theorem StreamProof.Omission.case_0357 : StreamQ.polarity false (∃ l z r, ([143,1,2,1,1,3,4,5] : List Int) = l ++ r ∧ ([143,1,2,1,1,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([143,1,2,1,1,3,4,5] : List Int) ([143,1,2,1,1,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0357
theorem StreamProof.Omission.case_0358 : StreamQ.polarity false (∃ l z r, ([144,1,2,142,143] : List Int) = l ++ r ∧ ([144,1,2,142,143] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([144,1,2,142,143] : List Int) ([144,1,2,142,143] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0358
theorem StreamProof.Omission.case_0359 : StreamQ.polarity false (∃ l z r, ([145,1,2,3] : List Int) = l ++ r ∧ ([145,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([145,1,2,3] : List Int) ([145,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0359
theorem StreamProof.Omission.case_0360 : StreamQ.polarity false (∃ l z r, ([147,1,44,2,4,146,2,44,2,5] : List Int) = l ++ r ∧ ([147,1,44,2,4,146,2,44,2,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([147,1,44,2,4,146,2,44,2,5] : List Int) ([147,1,44,2,4,146,2,44,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0360
theorem StreamProof.Omission.case_0361 : StreamQ.polarity false (∃ l z r, ([15,1,2,3] : List Int) = l ++ r ∧ ([15,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([15,1,2,3] : List Int) ([15,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0361
theorem StreamProof.Omission.case_0362 : StreamQ.polarity false (∃ l z r, ([151,1,2,3,4] : List Int) = l ++ r ∧ ([151,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([151,1,2,3,4] : List Int) ([151,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0362
theorem StreamProof.Omission.case_0363 : StreamQ.polarity false (∃ l z r, ([152,1,2,1] : List Int) = l ++ r ∧ ([152,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([152,1,2,1] : List Int) ([152,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0363
theorem StreamProof.Omission.case_0364 : StreamQ.polarity false (∃ l z r, ([154,1,2] : List Int) = l ++ r ∧ ([154,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([154,1,2] : List Int) ([154,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0364
theorem StreamProof.Omission.case_0365 : StreamQ.polarity false (∃ l z r, ([158,1,47,1,2,1,3] : List Int) = l ++ r ∧ ([158,1,47,1,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,47,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0365
theorem StreamProof.Omission.case_0366 : StreamQ.polarity false (∃ l z r, ([158,1,47,1,2,1,3] : List Int) = l ++ r ∧ ([158,1,147,1,2,1,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,147,1,2,1,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0366
theorem StreamProof.Omission.case_0367 : StreamQ.polarity false (∃ l z r, ([158,1,47,1,2,1,3] : List Int) = l ++ r ∧ ([158,1,47,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([158,1,47,1,2,1,3] : List Int) ([158,1,47,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0367
theorem StreamProof.Omission.case_0368 : StreamQ.polarity false (∃ l z r, ([159,1,2,90,3,139] : List Int) = l ++ r ∧ ([159,1,2,90,3,139] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([159,1,2,90,3,139] : List Int) ([159,1,2,90,3,139] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0368
theorem StreamProof.Omission.case_0369 : StreamQ.polarity false (∃ l z r, ([16,1,2,1] : List Int) = l ++ r ∧ ([16,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,1,2,1] : List Int) ([16,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0369
theorem StreamProof.Omission.case_0370 : StreamQ.polarity true (∃ l z r, ([16,1,2,1] : List Int) = l ++ r ∧ ([16,1,2,1,10] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([16,1,2,1] : List Int) ([16,1,2,1,10] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0370
theorem StreamProof.Omission.case_0371 : StreamQ.polarity false (∃ l z r, ([162,1,2,3] : List Int) = l ++ r ∧ ([162,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([162,1,2,3] : List Int) ([162,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0371
theorem StreamProof.Omission.case_0372 : StreamQ.polarity false (∃ l z r, ([163,76,221,1] : List Int) = l ++ r ∧ ([163,76,221,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([163,76,221,1] : List Int) ([163,76,221,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0372
theorem StreamProof.Omission.case_0373 : StreamQ.polarity false (∃ l z r, ([163,76,221,1] : List Int) = l ++ r ∧ ([163,76,22,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([163,76,221,1] : List Int) ([163,76,22,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0373
theorem StreamProof.Omission.case_0374 : StreamQ.polarity false (∃ l z r, ([165,1,2,3,4,5,6] : List Int) = l ++ r ∧ ([165,1,2,3,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([165,1,2,3,4,5,6] : List Int) ([165,1,2,3,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0374
theorem StreamProof.Omission.case_0375 : StreamQ.polarity false (∃ l z r, ([168,1,2,3] : List Int) = l ++ r ∧ ([168,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([168,1,2,3] : List Int) ([168,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0375
theorem StreamProof.Omission.case_0376 : StreamQ.polarity false (∃ l z r, ([169,1,167,6,2,3] : List Int) = l ++ r ∧ ([169,1,167,6,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([169,1,167,6,2,3] : List Int) ([169,1,167,6,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0376
theorem StreamProof.Omission.case_0377 : StreamQ.polarity false (∃ l z r, ([170,167,168,169] : List Int) = l ++ r ∧ ([170,167,168,169] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([170,167,168,169] : List Int) ([170,167,168,169] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0377
theorem StreamProof.Omission.case_0378 : StreamQ.polarity false (∃ l z r, ([170,167,168,169] : List Int) = l ++ r ∧ ([170,168,169] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([170,167,168,169] : List Int) ([170,168,169] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0378
theorem StreamProof.Omission.case_0379 : StreamQ.polarity false (∃ l z r, ([172,1,2] : List Int) = l ++ r ∧ ([172,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([172,1,2] : List Int) ([172,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0379
theorem StreamProof.Omission.case_0380 : StreamQ.polarity true (∃ l z r, ([172,1,2] : List Int) = l ++ r ∧ ([172,1,110,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([172,1,2] : List Int) ([172,1,110,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0380
theorem StreamProof.Omission.case_0381 : StreamQ.polarity false (∃ l z r, ([174,1,2,3,4,5,6,7,8,2] : List Int) = l ++ r ∧ ([174,1,2,3,4,5,6,7,8,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([174,1,2,3,4,5,6,7,8,2] : List Int) ([174,1,2,3,4,5,6,7,8,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0381
theorem StreamProof.Omission.case_0382 : StreamQ.polarity false (∃ l z r, ([175,1,174,4,2] : List Int) = l ++ r ∧ ([175,1,174,4,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([175,1,174,4,2] : List Int) ([175,1,174,4,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0382
theorem StreamProof.Omission.case_0383 : StreamQ.polarity false (∃ l z r, ([176,1,12,70,2,3] : List Int) = l ++ r ∧ ([176,1,12,70,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([176,1,12,70,2,3] : List Int) ([176,1,12,70,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0383
theorem StreamProof.Omission.case_0384 : StreamQ.polarity false (∃ l z r, ([176,1,12,70,2,3] : List Int) = l ++ r ∧ ([176,1,70,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([176,1,12,70,2,3] : List Int) ([176,1,70,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0384
theorem StreamProof.Omission.case_0385 : StreamQ.polarity false (∃ l z r, ([177,1,2,3,1] : List Int) = l ++ r ∧ ([177,1,2,3,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([177,1,2,3,1] : List Int) ([177,1,2,3,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0385
theorem StreamProof.Omission.case_0386 : StreamQ.polarity false (∃ l z r, ([179,1,2,3,5,4,5,6,7] : List Int) = l ++ r ∧ ([179,1,2,3,5,4,5,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([179,1,2,3,5,4,5,6,7] : List Int) ([179,1,2,3,5,4,5,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0386
theorem StreamProof.Omission.case_0387 : StreamQ.polarity false (∃ l z r, ([181,1,2,3,4,5] : List Int) = l ++ r ∧ ([181,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([181,1,2,3,4,5] : List Int) ([181,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0387
theorem StreamProof.Omission.case_0388 : StreamQ.polarity false (∃ l z r, ([182,1,2,3,4,5] : List Int) = l ++ r ∧ ([182,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([182,1,2,3,4,5] : List Int) ([182,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0388
theorem StreamProof.Omission.case_0389 : StreamQ.polarity false (∃ l z r, ([184,1,2,3,4] : List Int) = l ++ r ∧ ([184,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([184,1,2,3,4] : List Int) ([184,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0389
theorem StreamProof.Omission.case_0390 : StreamQ.polarity false (∃ l z r, ([185,1,2,3,4] : List Int) = l ++ r ∧ ([185,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([185,1,2,3,4] : List Int) ([185,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0390
theorem StreamProof.Omission.case_0391 : StreamQ.polarity false (∃ l z r, ([186,1,2] : List Int) = l ++ r ∧ ([186,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([186,1,2] : List Int) ([186,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0391
theorem StreamProof.Omission.case_0392 : StreamQ.polarity false (∃ l z r, ([187,1,2,3] : List Int) = l ++ r ∧ ([187,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([187,1,2,3] : List Int) ([187,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0392
theorem StreamProof.Omission.case_0393 : StreamQ.polarity false (∃ l z r, ([190,1,2] : List Int) = l ++ r ∧ ([190,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([190,1,2] : List Int) ([190,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0393
theorem StreamProof.Omission.case_0394 : StreamQ.polarity false (∃ l z r, ([193,1,2,3,4,5,60,6,59,1] : List Int) = l ++ r ∧ ([193,1,2,3,4,5,60,6,59,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([193,1,2,3,4,5,60,6,59,1] : List Int) ([193,1,2,3,4,5,60,6,59,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0394
theorem StreamProof.Omission.case_0395 : StreamQ.polarity false (∃ l z r, ([194,1,2,3] : List Int) = l ++ r ∧ ([194,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([194,1,2,3] : List Int) ([194,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0395
theorem StreamProof.Omission.case_0396 : StreamQ.polarity false (∃ l z r, ([195,1,2,3,1,4,5,6] : List Int) = l ++ r ∧ ([195,1,2,3,1,4,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([195,1,2,3,1,4,5,6] : List Int) ([195,1,2,3,1,4,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0396
theorem StreamProof.Omission.case_0397 : StreamQ.polarity false (∃ l z r, ([197,1,2,3,4] : List Int) = l ++ r ∧ ([197,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([197,1,2,3,4] : List Int) ([197,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0397
theorem StreamProof.Omission.case_0398 : StreamQ.polarity false (∃ l z r, ([199,1,2,3,4,5,6,7,8] : List Int) = l ++ r ∧ ([199,1,2,3,4,5,6,7,8] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([199,1,2,3,4,5,6,7,8] : List Int) ([199,1,2,3,4,5,6,7,8] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0398
theorem StreamProof.Omission.case_0399 : StreamQ.polarity false (∃ l z r, ([200,1,2] : List Int) = l ++ r ∧ ([200,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([200,1,2] : List Int) ([200,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0399

theorem StreamProof.Omission.case_0400 : StreamQ.polarity false (∃ l z r, ([201,1,2,3,2,4,2,3] : List Int) = l ++ r ∧ ([201,1,2,3,2,4,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([201,1,2,3,2,4,2,3] : List Int) ([201,1,2,3,2,4,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0400
theorem StreamProof.Omission.case_0401 : StreamQ.polarity false (∃ l z r, ([202,1,2] : List Int) = l ++ r ∧ ([202,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([202,1,2] : List Int) ([202,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0401
theorem StreamProof.Omission.case_0402 : StreamQ.polarity false (∃ l z r, ([203,1,2,3] : List Int) = l ++ r ∧ ([203,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([203,1,2,3] : List Int) ([203,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0402
theorem StreamProof.Omission.case_0403 : StreamQ.polarity false (∃ l z r, ([205,1,2,3] : List Int) = l ++ r ∧ ([205,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([205,1,2,3] : List Int) ([205,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0403
theorem StreamProof.Omission.case_0404 : StreamQ.polarity false (∃ l z r, ([207,1,2,3,4,2,5,6] : List Int) = l ++ r ∧ ([207,1,2,3,4,2,5,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([207,1,2,3,4,2,5,6] : List Int) ([207,1,2,3,4,2,5,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0404
theorem StreamProof.Omission.case_0405 : StreamQ.polarity false (∃ l z r, ([209,1,2,1] : List Int) = l ++ r ∧ ([209,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([209,1,2,1] : List Int) ([209,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0405
theorem StreamProof.Omission.case_0406 : StreamQ.polarity false (∃ l z r, ([21,1,2,3,4] : List Int) = l ++ r ∧ ([21,1,2,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([21,1,2,3,4] : List Int) ([21,1,2,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0406
theorem StreamProof.Omission.case_0407 : StreamQ.polarity false (∃ l z r, ([217,1,2,1,3,2] : List Int) = l ++ r ∧ ([217,1,2,1,3,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([217,1,2,1,3,2] : List Int) ([217,1,2,1,3,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0407
theorem StreamProof.Omission.case_0408 : StreamQ.polarity false (∃ l z r, ([221,1,1,1,1,1,2,3] : List Int) = l ++ r ∧ ([221,1,1,1,1,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([221,1,1,1,1,1,2,3] : List Int) ([221,1,1,1,1,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0408
theorem StreamProof.Omission.case_0409 : StreamQ.polarity false (∃ l z r, ([224,1,2] : List Int) = l ++ r ∧ ([224,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([224,1,2] : List Int) ([224,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0409
theorem StreamProof.Omission.case_0410 : StreamQ.polarity false (∃ l z r, ([231,1,2,3,3,4,5] : List Int) = l ++ r ∧ ([231,1,2,3,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([231,1,2,3,3,4,5] : List Int) ([231,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0410
theorem StreamProof.Omission.case_0411 : StreamQ.polarity false (∃ l z r, ([242,7,243,6] : List Int) = l ++ r ∧ ([242,7,243,6] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([242,7,243,6] : List Int) ([242,7,243,6] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0411
theorem StreamProof.Omission.case_0412 : StreamQ.polarity false (∃ l z r, ([26,1,2,3] : List Int) = l ++ r ∧ ([26,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([26,1,2,3] : List Int) ([26,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0412
theorem StreamProof.Omission.case_0413 : StreamQ.polarity false (∃ l z r, ([27,1,2,3] : List Int) = l ++ r ∧ ([27,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([27,1,2,3] : List Int) ([27,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0413
theorem StreamProof.Omission.case_0414 : StreamQ.polarity false (∃ l z r, ([28,1,12,35,18,2,3,18] : List Int) = l ++ r ∧ ([28,1,12,35,18,2,3,18] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([28,1,12,35,18,2,3,18] : List Int) ([28,1,12,35,18,2,3,18] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0414
theorem StreamProof.Omission.case_0415 : StreamQ.polarity false (∃ l z r, ([29,1,2,3,4,3] : List Int) = l ++ r ∧ ([29,1,2,3,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([29,1,2,3,4,3] : List Int) ([29,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0415
theorem StreamProof.Omission.case_0416 : StreamQ.polarity false (∃ l z r, ([3,1,2,3] : List Int) = l ++ r ∧ ([3,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([3,1,2,3] : List Int) ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0416
theorem StreamProof.Omission.case_0417 : StreamQ.polarity false (∃ l z r, ([31,1,2,1] : List Int) = l ++ r ∧ ([31,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([31,1,2,1] : List Int) ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0417
theorem StreamProof.Omission.case_0418 : StreamQ.polarity false (∃ l z r, ([32,1,2] : List Int) = l ++ r ∧ ([32,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([32,1,2] : List Int) ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0418
theorem StreamProof.Omission.case_0419 : StreamQ.polarity false (∃ l z r, ([33,1,2,3,1,2] : List Int) = l ++ r ∧ ([33,1,2,3,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([33,1,2,3,1,2] : List Int) ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0419
theorem StreamProof.Omission.case_0420 : StreamQ.polarity false (∃ l z r, ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ r ∧ ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([35,1,48,48,48,2,3,4,5] : List Int) ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0420
theorem StreamProof.Omission.case_0421 : StreamQ.polarity false (∃ l z r, ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ r ∧ ([35,1,40,48,48,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([35,1,48,48,48,2,3,4,5] : List Int) ([35,1,40,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0421
theorem StreamProof.Omission.case_0422 : StreamQ.polarity false (∃ l z r, ([36,1,2,1] : List Int) = l ++ r ∧ ([36,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([36,1,2,1] : List Int) ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0422
theorem StreamProof.Omission.case_0423 : StreamQ.polarity false (∃ l z r, ([39,1,2,3] : List Int) = l ++ r ∧ ([39,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([39,1,2,3] : List Int) ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0423
theorem StreamProof.Omission.case_0424 : StreamQ.polarity false (∃ l z r, ([40,1,2] : List Int) = l ++ r ∧ ([40,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([40,1,2] : List Int) ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0424
theorem StreamProof.Omission.case_0425 : StreamQ.polarity false (∃ l z r, ([41,1,2,3,4,3] : List Int) = l ++ r ∧ ([41,1,2,3,4,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([41,1,2,3,4,3] : List Int) ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0425
theorem StreamProof.Omission.case_0426 : StreamQ.polarity false (∃ l z r, ([42,1,2,3,4,5,6,76,1,5] : List Int) = l ++ r ∧ ([42,1,2,3,4,5,6,76,1,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([42,1,2,3,4,5,6,76,1,5] : List Int) ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0426
theorem StreamProof.Omission.case_0427 : StreamQ.polarity false (∃ l z r, ([43,44,104,156] : List Int) = l ++ r ∧ ([43,44,104,156] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([43,44,104,156] : List Int) ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0427
theorem StreamProof.Omission.case_0428 : StreamQ.polarity true (∃ l z r, ([43,44,104,156] : List Int) = l ++ r ∧ ([43,1,44,104,156] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([43,44,104,156] : List Int) ([43,1,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0428
theorem StreamProof.Omission.case_0429 : StreamQ.polarity false (∃ l z r, ([45,1,74,75,2] : List Int) = l ++ r ∧ ([45,1,74,75,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([45,1,74,75,2] : List Int) ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0429
theorem StreamProof.Omission.case_0430 : StreamQ.polarity false (∃ l z r, ([46,1,350,400,18,2] : List Int) = l ++ r ∧ ([46,1,350,400,18,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([46,1,350,400,18,2] : List Int) ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0430
theorem StreamProof.Omission.case_0431 : StreamQ.polarity true (∃ l z r, ([46,1,350,400,18,2] : List Int) = l ++ r ∧ ([46,1,6,350,400,18,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([46,1,350,400,18,2] : List Int) ([46,1,6,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0431
theorem StreamProof.Omission.case_0432 : StreamQ.polarity false (∃ l z r, ([46,1,350,400,18,2] : List Int) = l ++ r ∧ ([46,1,350,4000,18,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([46,1,350,400,18,2] : List Int) ([46,1,350,4000,18,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0432
theorem StreamProof.Omission.case_0433 : StreamQ.polarity false (∃ l z r, ([47,1,12,2,1,3,4] : List Int) = l ++ r ∧ ([47,1,12,2,1,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([47,1,12,2,1,3,4] : List Int) ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0433
theorem StreamProof.Omission.case_0434 : StreamQ.polarity true (∃ l z r, ([47,1,12,2,1,3,4] : List Int) = l ++ r ∧ ([47,1,34,12,2,1,3,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([47,1,12,2,1,3,4] : List Int) ([47,1,34,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0434
theorem StreamProof.Omission.case_0435 : StreamQ.polarity false (∃ l z r, ([49,1,2,50,90,3,190,90,4] : List Int) = l ++ r ∧ ([49,1,2,50,90,3,190,90,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([49,1,2,50,90,3,190,90,4] : List Int) ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0435
theorem StreamProof.Omission.case_0436 : StreamQ.polarity false (∃ l z r, ([50,1,2,30] : List Int) = l ++ r ∧ ([50,1,2,30] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([50,1,2,30] : List Int) ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0436
theorem StreamProof.Omission.case_0437 : StreamQ.polarity false (∃ l z r, ([51,1,14,2,3] : List Int) = l ++ r ∧ ([51,1,14,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([51,1,14,2,3] : List Int) ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0437
theorem StreamProof.Omission.case_0438 : StreamQ.polarity false (∃ l z r, ([52,1,2,3,3,4,5] : List Int) = l ++ r ∧ ([52,1,2,3,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([52,1,2,3,3,4,5] : List Int) ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0438
theorem StreamProof.Omission.case_0439 : StreamQ.polarity true (∃ l z r, ([52,1,2,3,3,4,5] : List Int) = l ++ r ∧ ([52,1,2,36,3,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([52,1,2,3,3,4,5] : List Int) ([52,1,2,36,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0439
theorem StreamProof.Omission.case_0440 : StreamQ.polarity false (∃ l z r, ([53,1,2] : List Int) = l ++ r ∧ ([53,1,1,3,2,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([53,1,2] : List Int) ([53,1,1,3,2,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0440
theorem StreamProof.Omission.case_0441 : StreamQ.polarity false (∃ l z r, ([55,1,2] : List Int) = l ++ r ∧ ([55,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([55,1,2] : List Int) ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0441
theorem StreamProof.Omission.case_0442 : StreamQ.polarity false (∃ l z r, ([57,1,2] : List Int) = l ++ r ∧ ([57,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([57,1,2] : List Int) ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0442
theorem StreamProof.Omission.case_0443 : StreamQ.polarity false (∃ l z r, ([6,1,2,3,4,2,5] : List Int) = l ++ r ∧ ([6,1,2,3,4,2,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([6,1,2,3,4,2,5] : List Int) ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0443
theorem StreamProof.Omission.case_0444 : StreamQ.polarity false (∃ l z r, ([60,1,2,61,2,3] : List Int) = l ++ r ∧ ([60,1,2,61,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([60,1,2,61,2,3] : List Int) ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0444
theorem StreamProof.Omission.case_0445 : StreamQ.polarity false (∃ l z r, ([61,1,3,2,30,3,2,4] : List Int) = l ++ r ∧ ([61,1,3,2,30,3,2,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([61,1,3,2,30,3,2,4] : List Int) ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0445
theorem StreamProof.Omission.case_0446 : StreamQ.polarity false (∃ l z r, ([61,1,3,2,30,3,2,4] : List Int) = l ++ r ∧ ([61,1,3,2,30,2,2008,3,2,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([61,1,3,2,30,3,2,4] : List Int) ([61,1,3,2,30,2,2008,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0446
theorem StreamProof.Omission.case_0447 : StreamQ.polarity false (∃ l z r, ([62,1,2,3,4,5,6,2] : List Int) = l ++ r ∧ ([62,1,2,3,4,5,6,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([62,1,2,3,4,5,6,2] : List Int) ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0447
theorem StreamProof.Omission.case_0448 : StreamQ.polarity false (∃ l z r, ([63,1,2,3] : List Int) = l ++ r ∧ ([63,1,2,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([63,1,2,3] : List Int) ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0448
theorem StreamProof.Omission.case_0449 : StreamQ.polarity false (∃ l z r, ([64,1,2,3,4,5,3,6,7] : List Int) = l ++ r ∧ ([64,1,2,3,4,5,3,6,7] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([64,1,2,3,4,5,3,6,7] : List Int) ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0449
theorem StreamProof.Omission.case_0450 : StreamQ.polarity false (∃ l z r, ([65,1,2,1,2,76] : List Int) = l ++ r ∧ ([65,1,2,1,2,76] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([65,1,2,1,2,76] : List Int) ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0450
theorem StreamProof.Omission.case_0451 : StreamQ.polarity false (∃ l z r, ([66,1,2] : List Int) = l ++ r ∧ ([66,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([66,1,2] : List Int) ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0451
theorem StreamProof.Omission.case_0452 : StreamQ.polarity false (∃ l z r, ([68,4,76,3] : List Int) = l ++ r ∧ ([68,4,76,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([68,4,76,3] : List Int) ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0452
theorem StreamProof.Omission.case_0453 : StreamQ.polarity true (∃ l z r, ([68,4,76,3] : List Int) = l ++ r ∧ ([68,1,4,76,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([68,4,76,3] : List Int) ([68,1,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0453
theorem StreamProof.Omission.case_0454 : StreamQ.polarity false (∃ l z r, ([7,1,2,3,36] : List Int) = l ++ r ∧ ([7,1,2,3,36] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([7,1,2,3,36] : List Int) ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0454
theorem StreamProof.Omission.case_0455 : StreamQ.polarity false (∃ l z r, ([70,1,2,75] : List Int) = l ++ r ∧ ([70,1,2,75] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([70,1,2,75] : List Int) ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0455
theorem StreamProof.Omission.case_0456 : StreamQ.polarity false (∃ l z r, ([72,1,2] : List Int) = l ++ r ∧ ([72,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([72,1,2] : List Int) ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0456
theorem StreamProof.Omission.case_0457 : StreamQ.polarity false (∃ l z r, ([73,1,2,214,3,76,3,2,4,5] : List Int) = l ++ r ∧ ([73,1,2,214,3,76,3,2,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([73,1,2,214,3,76,3,2,4,5] : List Int) ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0457
theorem StreamProof.Omission.case_0458 : StreamQ.polarity false (∃ l z r, ([75,1,74,76,2,65] : List Int) = l ++ r ∧ ([75,1,74,76,2,65] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([75,1,74,76,2,65] : List Int) ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0458
theorem StreamProof.Omission.case_0459 : StreamQ.polarity false (∃ l z r, ([75,1,74,76,2,65] : List Int) = l ++ r ∧ ([75,1,74,75,2,65] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([75,1,74,76,2,65] : List Int) ([75,1,74,75,2,65] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0459
theorem StreamProof.Omission.case_0460 : StreamQ.polarity false (∃ l z r, ([78,1,2] : List Int) = l ++ r ∧ ([78,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([78,1,2] : List Int) ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0460
theorem StreamProof.Omission.case_0461 : StreamQ.polarity false (∃ l z r, ([8,1,2,3,2,36,1,4] : List Int) = l ++ r ∧ ([8,1,2,3,2,36,1,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([8,1,2,3,2,36,1,4] : List Int) ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0461
theorem StreamProof.Omission.case_0462 : StreamQ.polarity false (∃ l z r, ([80,1,2,30,3,1,4] : List Int) = l ++ r ∧ ([80,1,2,30,3,1,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([80,1,2,30,3,1,4] : List Int) ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0462
theorem StreamProof.Omission.case_0463 : StreamQ.polarity false (∃ l z r, ([84,1,2,24155,6,2002] : List Int) = l ++ r ∧ ([84,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([84,1,2,24155,6,2002] : List Int) ([84,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0463
theorem StreamProof.Omission.case_0464 : StreamQ.polarity false (∃ l z r, ([85,1,2] : List Int) = l ++ r ∧ ([85,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([85,1,2] : List Int) ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0464
theorem StreamProof.Omission.case_0465 : StreamQ.polarity false (∃ l z r, ([86,1,2,3,3,30] : List Int) = l ++ r ∧ ([86,1,2,3,3,30] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([86,1,2,3,3,30] : List Int) ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0465
theorem StreamProof.Omission.case_0466 : StreamQ.polarity false (∃ l z r, ([88,1,2] : List Int) = l ++ r ∧ ([88,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([88,1,2] : List Int) ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0466
theorem StreamProof.Omission.case_0467 : StreamQ.polarity false (∃ l z r, ([89,1,2,1] : List Int) = l ++ r ∧ ([89,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([89,1,2,1] : List Int) ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0467
theorem StreamProof.Omission.case_0468 : StreamQ.polarity true (∃ l z r, ([89,1,2,1] : List Int) = l ++ r ∧ ([89,1,2,62,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([89,1,2,1] : List Int) ([89,1,2,62,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0468
theorem StreamProof.Omission.case_0469 : StreamQ.polarity false (∃ l z r, ([9,1,2,3,4,3,5,3] : List Int) = l ++ r ∧ ([9,1,2,3,4,3,5,3] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([9,1,2,3,4,3,5,3] : List Int) ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0469
theorem StreamProof.Omission.case_0470 : StreamQ.polarity false (∃ l z r, ([90,1,2,3,2,4] : List Int) = l ++ r ∧ ([90,1,2,3,2,4] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([90,1,2,3,2,4] : List Int) ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0470
theorem StreamProof.Omission.case_0471 : StreamQ.polarity false (∃ l z r, ([91,1,2,3,4,5] : List Int) = l ++ r ∧ ([91,1,2,3,4,5] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([91,1,2,3,4,5] : List Int) ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0471
theorem StreamProof.Omission.case_0472 : StreamQ.polarity false (∃ l z r, ([93,1,2,1] : List Int) = l ++ r ∧ ([93,1,2,1] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([93,1,2,1] : List Int) ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0472
theorem StreamProof.Omission.case_0473 : StreamQ.polarity false (∃ l z r, ([96,1,2] : List Int) = l ++ r ∧ ([96,1,2] : List Int) = l ++ z :: r) :=
  StreamQ.certify (Juris.omission_spec ([96,1,2] : List Int) ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Omission.case_0473
