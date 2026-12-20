import Queue

theorem StreamProof.Duplicate.case_0400 : StreamQ.polarity true (¬ ([3,1,2,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([3,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0400
theorem StreamProof.Duplicate.case_0401 : StreamQ.polarity true (¬ ([31,1,2,1] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([31,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0401
theorem StreamProof.Duplicate.case_0402 : StreamQ.polarity false (¬ ([32,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([32,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0402
theorem StreamProof.Duplicate.case_0403 : StreamQ.polarity true (¬ ([33,1,2,3,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([33,1,2,3,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0403
theorem StreamProof.Duplicate.case_0404 : StreamQ.polarity true (¬ ([35,1,48,48,48,2,3,4,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([35,1,48,48,48,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0404
theorem StreamProof.Duplicate.case_0405 : StreamQ.polarity true (¬ ([36,1,2,1] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([36,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0405
theorem StreamProof.Duplicate.case_0406 : StreamQ.polarity false (¬ ([39,1,2,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([39,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0406
theorem StreamProof.Duplicate.case_0407 : StreamQ.polarity false (¬ ([40,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([40,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0407
theorem StreamProof.Duplicate.case_0408 : StreamQ.polarity true (¬ ([41,1,2,3,4,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([41,1,2,3,4,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0408
theorem StreamProof.Duplicate.case_0409 : StreamQ.polarity true (¬ ([42,1,2,3,4,5,6,76,1,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([42,1,2,3,4,5,6,76,1,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0409
theorem StreamProof.Duplicate.case_0410 : StreamQ.polarity false (¬ ([43,44,104,156] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([43,44,104,156] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0410
theorem StreamProof.Duplicate.case_0411 : StreamQ.polarity false (¬ ([45,1,74,75,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([45,1,74,75,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0411
theorem StreamProof.Duplicate.case_0412 : StreamQ.polarity false (¬ ([46,1,350,400,18,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([46,1,350,400,18,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0412
theorem StreamProof.Duplicate.case_0413 : StreamQ.polarity true (¬ ([47,1,12,2,1,3,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([47,1,12,2,1,3,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0413
theorem StreamProof.Duplicate.case_0414 : StreamQ.polarity true (¬ ([49,1,2,50,90,3,190,90,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([49,1,2,50,90,3,190,90,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0414
theorem StreamProof.Duplicate.case_0415 : StreamQ.polarity false (¬ ([50,1,2,30] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([50,1,2,30] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0415
theorem StreamProof.Duplicate.case_0416 : StreamQ.polarity false (¬ ([51,1,14,2,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([51,1,14,2,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0416
theorem StreamProof.Duplicate.case_0417 : StreamQ.polarity true (¬ ([52,1,2,3,3,4,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([52,1,2,3,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0417
theorem StreamProof.Duplicate.case_0418 : StreamQ.polarity false (¬ ([55,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([55,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0418
theorem StreamProof.Duplicate.case_0419 : StreamQ.polarity false (¬ ([57,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([57,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0419
theorem StreamProof.Duplicate.case_0420 : StreamQ.polarity true (¬ ([6,1,2,3,4,2,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([6,1,2,3,4,2,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0420
theorem StreamProof.Duplicate.case_0421 : StreamQ.polarity true (¬ ([60,1,2,61,2,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([60,1,2,61,2,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0421
theorem StreamProof.Duplicate.case_0422 : StreamQ.polarity true (¬ ([61,1,3,2,30,3,2,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([61,1,3,2,30,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0422
theorem StreamProof.Duplicate.case_0423 : StreamQ.polarity true (¬ ([62,1,2,3,4,5,6,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([62,1,2,3,4,5,6,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0423
theorem StreamProof.Duplicate.case_0424 : StreamQ.polarity false (¬ ([63,1,2,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([63,1,2,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0424
theorem StreamProof.Duplicate.case_0425 : StreamQ.polarity true (¬ ([64,1,2,3,4,5,3,6,7] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([64,1,2,3,4,5,3,6,7] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0425
theorem StreamProof.Duplicate.case_0426 : StreamQ.polarity true (¬ ([65,1,2,1,2,76] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([65,1,2,1,2,76] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0426
theorem StreamProof.Duplicate.case_0427 : StreamQ.polarity false (¬ ([66,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([66,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0427
theorem StreamProof.Duplicate.case_0428 : StreamQ.polarity false (¬ ([68,4,76,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([68,4,76,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0428
theorem StreamProof.Duplicate.case_0429 : StreamQ.polarity false (¬ ([7,1,2,3,36] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([7,1,2,3,36] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0429
theorem StreamProof.Duplicate.case_0430 : StreamQ.polarity false (¬ ([70,1,2,75] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([70,1,2,75] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0430
theorem StreamProof.Duplicate.case_0431 : StreamQ.polarity false (¬ ([72,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([72,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0431
theorem StreamProof.Duplicate.case_0432 : StreamQ.polarity true (¬ ([73,1,2,214,3,76,3,2,4,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([73,1,2,214,3,76,3,2,4,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0432
theorem StreamProof.Duplicate.case_0433 : StreamQ.polarity false (¬ ([75,1,74,76,2,65] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([75,1,74,76,2,65] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0433
theorem StreamProof.Duplicate.case_0434 : StreamQ.polarity false (¬ ([78,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([78,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0434
theorem StreamProof.Duplicate.case_0435 : StreamQ.polarity true (¬ ([8,1,2,3,2,36,1,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([8,1,2,3,2,36,1,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0435
theorem StreamProof.Duplicate.case_0436 : StreamQ.polarity true (¬ ([80,1,2,30,3,1,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([80,1,2,30,3,1,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0436
theorem StreamProof.Duplicate.case_0437 : StreamQ.polarity false (¬ ([84,1,2,24155,6,2002] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([84,1,2,24155,6,2002] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0437
theorem StreamProof.Duplicate.case_0438 : StreamQ.polarity false (¬ ([85,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([85,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0438
theorem StreamProof.Duplicate.case_0439 : StreamQ.polarity true (¬ ([86,1,2,3,3,30] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([86,1,2,3,3,30] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0439
theorem StreamProof.Duplicate.case_0440 : StreamQ.polarity false (¬ ([88,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([88,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0440
theorem StreamProof.Duplicate.case_0441 : StreamQ.polarity true (¬ ([89,1,2,1] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([89,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0441
theorem StreamProof.Duplicate.case_0442 : StreamQ.polarity true (¬ ([9,1,2,3,4,3,5,3] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([9,1,2,3,4,3,5,3] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0442
theorem StreamProof.Duplicate.case_0443 : StreamQ.polarity true (¬ ([90,1,2,3,2,4] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([90,1,2,3,2,4] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0443
theorem StreamProof.Duplicate.case_0444 : StreamQ.polarity false (¬ ([91,1,2,3,4,5] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([91,1,2,3,4,5] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0444
theorem StreamProof.Duplicate.case_0445 : StreamQ.polarity true (¬ ([93,1,2,1] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([93,1,2,1] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0445
theorem StreamProof.Duplicate.case_0446 : StreamQ.polarity false (¬ ([96,1,2] : List Int).Nodup) :=
  StreamQ.certify (Juris.duplicate_spec ([96,1,2] : List Int)) (by decide)
#print axioms StreamProof.Duplicate.case_0446
