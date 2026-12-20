import Queue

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
