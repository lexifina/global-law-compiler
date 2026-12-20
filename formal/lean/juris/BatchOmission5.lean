import Queue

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
