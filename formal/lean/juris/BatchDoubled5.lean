import Queue

theorem StreamProof.Doubled.case_0400 : StreamQ.polarity false (∃ l z r, ([3,1,2,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0400
theorem StreamProof.Doubled.case_0401 : StreamQ.polarity false (∃ l z r, ([31,1,2,1] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0401
theorem StreamProof.Doubled.case_0402 : StreamQ.polarity false (∃ l z r, ([32,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0402
theorem StreamProof.Doubled.case_0403 : StreamQ.polarity false (∃ l z r, ([33,1,2,3,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0403
theorem StreamProof.Doubled.case_0404 : StreamQ.polarity true (∃ l z r, ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0404
theorem StreamProof.Doubled.case_0405 : StreamQ.polarity false (∃ l z r, ([36,1,2,1] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0405
theorem StreamProof.Doubled.case_0406 : StreamQ.polarity false (∃ l z r, ([39,1,2,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0406
theorem StreamProof.Doubled.case_0407 : StreamQ.polarity false (∃ l z r, ([40,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0407
theorem StreamProof.Doubled.case_0408 : StreamQ.polarity false (∃ l z r, ([41,1,2,3,4,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0408
theorem StreamProof.Doubled.case_0409 : StreamQ.polarity false (∃ l z r, ([42,1,2,3,4,5,6,76,1,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0409
theorem StreamProof.Doubled.case_0410 : StreamQ.polarity false (∃ l z r, ([43,44,104,156] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0410
theorem StreamProof.Doubled.case_0411 : StreamQ.polarity false (∃ l z r, ([45,1,74,75,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0411
theorem StreamProof.Doubled.case_0412 : StreamQ.polarity false (∃ l z r, ([46,1,350,400,18,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0412
theorem StreamProof.Doubled.case_0413 : StreamQ.polarity false (∃ l z r, ([47,1,12,2,1,3,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0413
theorem StreamProof.Doubled.case_0414 : StreamQ.polarity false (∃ l z r, ([49,1,2,50,90,3,190,90,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0414
theorem StreamProof.Doubled.case_0415 : StreamQ.polarity false (∃ l z r, ([50,1,2,30] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0415
theorem StreamProof.Doubled.case_0416 : StreamQ.polarity false (∃ l z r, ([51,1,14,2,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0416
theorem StreamProof.Doubled.case_0417 : StreamQ.polarity true (∃ l z r, ([52,1,2,3,3,4,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0417
theorem StreamProof.Doubled.case_0418 : StreamQ.polarity false (∃ l z r, ([55,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0418
theorem StreamProof.Doubled.case_0419 : StreamQ.polarity false (∃ l z r, ([57,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0419
theorem StreamProof.Doubled.case_0420 : StreamQ.polarity false (∃ l z r, ([6,1,2,3,4,2,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0420
theorem StreamProof.Doubled.case_0421 : StreamQ.polarity false (∃ l z r, ([60,1,2,61,2,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0421
theorem StreamProof.Doubled.case_0422 : StreamQ.polarity false (∃ l z r, ([61,1,3,2,30,3,2,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0422
theorem StreamProof.Doubled.case_0423 : StreamQ.polarity false (∃ l z r, ([62,1,2,3,4,5,6,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0423
theorem StreamProof.Doubled.case_0424 : StreamQ.polarity false (∃ l z r, ([63,1,2,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0424
theorem StreamProof.Doubled.case_0425 : StreamQ.polarity false (∃ l z r, ([64,1,2,3,4,5,3,6,7] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0425
theorem StreamProof.Doubled.case_0426 : StreamQ.polarity false (∃ l z r, ([65,1,2,1,2,76] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0426
theorem StreamProof.Doubled.case_0427 : StreamQ.polarity false (∃ l z r, ([66,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0427
theorem StreamProof.Doubled.case_0428 : StreamQ.polarity false (∃ l z r, ([68,4,76,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0428
theorem StreamProof.Doubled.case_0429 : StreamQ.polarity false (∃ l z r, ([7,1,2,3,36] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0429
theorem StreamProof.Doubled.case_0430 : StreamQ.polarity false (∃ l z r, ([70,1,2,75] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0430
theorem StreamProof.Doubled.case_0431 : StreamQ.polarity false (∃ l z r, ([72,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0431
theorem StreamProof.Doubled.case_0432 : StreamQ.polarity false (∃ l z r, ([73,1,2,214,3,76,3,2,4,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0432
theorem StreamProof.Doubled.case_0433 : StreamQ.polarity false (∃ l z r, ([75,1,74,76,2,65] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0433
theorem StreamProof.Doubled.case_0434 : StreamQ.polarity false (∃ l z r, ([78,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0434
theorem StreamProof.Doubled.case_0435 : StreamQ.polarity false (∃ l z r, ([8,1,2,3,2,36,1,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0435
theorem StreamProof.Doubled.case_0436 : StreamQ.polarity false (∃ l z r, ([80,1,2,30,3,1,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0436
theorem StreamProof.Doubled.case_0437 : StreamQ.polarity false (∃ l z r, ([84,1,2,24155,6,2002] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([84,1,2,24155,6,2002] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0437
theorem StreamProof.Doubled.case_0438 : StreamQ.polarity false (∃ l z r, ([85,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0438
theorem StreamProof.Doubled.case_0439 : StreamQ.polarity true (∃ l z r, ([86,1,2,3,3,30] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0439
theorem StreamProof.Doubled.case_0440 : StreamQ.polarity false (∃ l z r, ([88,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0440
theorem StreamProof.Doubled.case_0441 : StreamQ.polarity false (∃ l z r, ([89,1,2,1] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0441
theorem StreamProof.Doubled.case_0442 : StreamQ.polarity false (∃ l z r, ([9,1,2,3,4,3,5,3] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0442
theorem StreamProof.Doubled.case_0443 : StreamQ.polarity false (∃ l z r, ([90,1,2,3,2,4] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0443
theorem StreamProof.Doubled.case_0444 : StreamQ.polarity false (∃ l z r, ([91,1,2,3,4,5] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0444
theorem StreamProof.Doubled.case_0445 : StreamQ.polarity false (∃ l z r, ([93,1,2,1] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0445
theorem StreamProof.Doubled.case_0446 : StreamQ.polarity false (∃ l z r, ([96,1,2] : List Int) = l ++ z :: z :: r) :=
  StreamQ.certify (Juris.doubled_spec ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Doubled.case_0446
