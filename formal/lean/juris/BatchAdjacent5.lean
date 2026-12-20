import Queue

theorem StreamProof.Adjacent.case_0400 : StreamQ.polarity true (∃ l i j r, ([3,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0400
theorem StreamProof.Adjacent.case_0401 : StreamQ.polarity true (∃ l i j r, ([31,1,2,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0401
theorem StreamProof.Adjacent.case_0402 : StreamQ.polarity true (∃ l i j r, ([32,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0402
theorem StreamProof.Adjacent.case_0403 : StreamQ.polarity true (∃ l i j r, ([33,1,2,3,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0403
theorem StreamProof.Adjacent.case_0404 : StreamQ.polarity true (∃ l i j r, ([35,1,48,48,48,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0404
theorem StreamProof.Adjacent.case_0405 : StreamQ.polarity true (∃ l i j r, ([36,1,2,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0405
theorem StreamProof.Adjacent.case_0406 : StreamQ.polarity true (∃ l i j r, ([39,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0406
theorem StreamProof.Adjacent.case_0407 : StreamQ.polarity true (∃ l i j r, ([40,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0407
theorem StreamProof.Adjacent.case_0408 : StreamQ.polarity true (∃ l i j r, ([41,1,2,3,4,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0408
theorem StreamProof.Adjacent.case_0409 : StreamQ.polarity true (∃ l i j r, ([42,1,2,3,4,5,6,76,1,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0409
theorem StreamProof.Adjacent.case_0410 : StreamQ.polarity false (∃ l i j r, ([43,44,104,156] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0410
theorem StreamProof.Adjacent.case_0411 : StreamQ.polarity true (∃ l i j r, ([45,1,74,75,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0411
theorem StreamProof.Adjacent.case_0412 : StreamQ.polarity true (∃ l i j r, ([46,1,350,400,18,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0412
theorem StreamProof.Adjacent.case_0413 : StreamQ.polarity true (∃ l i j r, ([47,1,12,2,1,3,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0413
theorem StreamProof.Adjacent.case_0414 : StreamQ.polarity true (∃ l i j r, ([49,1,2,50,90,3,190,90,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0414
theorem StreamProof.Adjacent.case_0415 : StreamQ.polarity true (∃ l i j r, ([50,1,2,30] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0415
theorem StreamProof.Adjacent.case_0416 : StreamQ.polarity true (∃ l i j r, ([51,1,14,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0416
theorem StreamProof.Adjacent.case_0417 : StreamQ.polarity true (∃ l i j r, ([52,1,2,3,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0417
theorem StreamProof.Adjacent.case_0418 : StreamQ.polarity true (∃ l i j r, ([55,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0418
theorem StreamProof.Adjacent.case_0419 : StreamQ.polarity true (∃ l i j r, ([57,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0419
theorem StreamProof.Adjacent.case_0420 : StreamQ.polarity true (∃ l i j r, ([6,1,2,3,4,2,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0420
theorem StreamProof.Adjacent.case_0421 : StreamQ.polarity true (∃ l i j r, ([60,1,2,61,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0421
theorem StreamProof.Adjacent.case_0422 : StreamQ.polarity true (∃ l i j r, ([61,1,3,2,30,3,2,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0422
theorem StreamProof.Adjacent.case_0423 : StreamQ.polarity true (∃ l i j r, ([62,1,2,3,4,5,6,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0423
theorem StreamProof.Adjacent.case_0424 : StreamQ.polarity true (∃ l i j r, ([63,1,2,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0424
theorem StreamProof.Adjacent.case_0425 : StreamQ.polarity true (∃ l i j r, ([64,1,2,3,4,5,3,6,7] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0425
theorem StreamProof.Adjacent.case_0426 : StreamQ.polarity true (∃ l i j r, ([65,1,2,1,2,76] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0426
theorem StreamProof.Adjacent.case_0427 : StreamQ.polarity true (∃ l i j r, ([66,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0427
theorem StreamProof.Adjacent.case_0428 : StreamQ.polarity true (∃ l i j r, ([68,4,76,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0428
theorem StreamProof.Adjacent.case_0429 : StreamQ.polarity true (∃ l i j r, ([7,1,2,3,36] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0429
theorem StreamProof.Adjacent.case_0430 : StreamQ.polarity true (∃ l i j r, ([70,1,2,75] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0430
theorem StreamProof.Adjacent.case_0431 : StreamQ.polarity true (∃ l i j r, ([72,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0431
theorem StreamProof.Adjacent.case_0432 : StreamQ.polarity true (∃ l i j r, ([73,1,2,214,3,76,3,2,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0432
theorem StreamProof.Adjacent.case_0433 : StreamQ.polarity true (∃ l i j r, ([75,1,74,76,2,65] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0433
theorem StreamProof.Adjacent.case_0434 : StreamQ.polarity true (∃ l i j r, ([78,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0434
theorem StreamProof.Adjacent.case_0435 : StreamQ.polarity true (∃ l i j r, ([8,1,2,3,2,36,1,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0435
theorem StreamProof.Adjacent.case_0436 : StreamQ.polarity true (∃ l i j r, ([80,1,2,30,3,1,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0436
theorem StreamProof.Adjacent.case_0437 : StreamQ.polarity true (∃ l i j r, ([84,1,2,24155,6,2002] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([84,1,2,24155,6,2002] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0437
theorem StreamProof.Adjacent.case_0438 : StreamQ.polarity true (∃ l i j r, ([85,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0438
theorem StreamProof.Adjacent.case_0439 : StreamQ.polarity true (∃ l i j r, ([86,1,2,3,3,30] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0439
theorem StreamProof.Adjacent.case_0440 : StreamQ.polarity true (∃ l i j r, ([88,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0440
theorem StreamProof.Adjacent.case_0441 : StreamQ.polarity true (∃ l i j r, ([89,1,2,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0441
theorem StreamProof.Adjacent.case_0442 : StreamQ.polarity true (∃ l i j r, ([9,1,2,3,4,3,5,3] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0442
theorem StreamProof.Adjacent.case_0443 : StreamQ.polarity true (∃ l i j r, ([90,1,2,3,2,4] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0443
theorem StreamProof.Adjacent.case_0444 : StreamQ.polarity true (∃ l i j r, ([91,1,2,3,4,5] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0444
theorem StreamProof.Adjacent.case_0445 : StreamQ.polarity true (∃ l i j r, ([93,1,2,1] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0445
theorem StreamProof.Adjacent.case_0446 : StreamQ.polarity true (∃ l i j r, ([96,1,2] : List Int) = l ++ i :: j :: r ∧ StreamQ.drop i j = true) :=
  StreamQ.certify (Juris.adjacent_spec StreamQ.drop ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Adjacent.case_0446
