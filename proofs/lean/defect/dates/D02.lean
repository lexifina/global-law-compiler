-- proof-id: pf-7460665ea9f2
import Week
-- formal-yield 17 Dec 2026: defect theorems for confirmed errors found first by scripts (proved_by, never found_by).
-- Each states that the printed date words cannot be right, and follows from the proved general theorem `weekday` or `calendar`.
namespace FY.D02
-- key=2936d6a5e4d06f14089ed7381bae cc=fr act=2020/12/arrete-2020-12-18-730695 words="lundi 29 avril 2021"
theorem wd_b6c72e9e2866c520 : ¬ ((0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2021 4) ∧ (byYears (2021-1) + start 2021 4 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 4 29 0).mpr h) (by decide)
-- key=89ee87c56aded6a5fe05fd23b5c9 cc=it act=lr-2016-024 words="30 febbraio 2015"
theorem cal_bbd5d5fa76051209 : ¬ (0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2015 2) :=
  fun h => absurd ((calendar 2015 2 30).mpr h) (by decide)
-- key=c8cf3240e17b205c0c8dc3ee1148 cc=dj act=decrets/1999/99-0108-pre-decision-de-mettre-en-berne-le-drapeau-national words="mercredi 26 juillet 1999"
theorem wd_d5ac9f819b77dd7d : ¬ ((0 < 1999 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1999 7) ∧ (byYears (1999-1) + start 1999 7 + 26 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1999 7 26 2).mpr h) (by decide)
-- key=62bfcb4d4469989aad275a7a0cb3 cc=mg act=arretes/2003/163-2003-fixant-les-dates-des-examens-et-concours-relevant words="Vendredi 11 juin 2003"
theorem wd_7a0fa55f86f8c231 : ¬ ((0 < 2003 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2003 6) ∧ (byYears (2003-1) + start 2003 6 + 11 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 6 11 4).mpr h) (by decide)
-- key=a17e4fddd3de45c86720f938d814 cc=fr act=2000/12/arrete-2000-12-04-402699 words="31 septembre 1999"
theorem cal_89d857a1c4211a4a : ¬ (0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 9) :=
  fun h => absurd ((calendar 1999 9 31).mpr h) (by decide)
-- key=3e7b71b997b24eb154c2f120afbd cc=lr act=regulations/2016/regulations-on-payment-of-inbound-money-transfers words="WEDNESDAY, NOVEMBER 15, 2016"
theorem wd_2db444d47ca9b10a : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 15 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 11 15 2).mpr h) (by decide)
-- key=db3c52500c25bad148b2ecda31b9 cc=br act=federal/leis/1991/lei-8352-de-1991 words="31 de junho de 1992"
theorem cal_68c13d820de779f0 : ¬ (0 < 1992 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 6) :=
  fun h => absurd ((calendar 1992 6 31).mpr h) (by decide)
-- key=2350e233e2b3d3c850ff741c32eb cc=fr act=2014/12/arrete-2014-11-07-879258 words="mardi 6 mai 2015"
theorem wd_a3795ac58b27629c : ¬ ((0 < 2015 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2015 5) ∧ (byYears (2015-1) + start 2015 5 + 6 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 5 6 1).mpr h) (by decide)
-- key=b5a8e35f7a93ebee5f1d645f96c1 cc=fr act=2016/04/reglement-2016-04-19-425968 words="31 septembre 2016"
theorem cal_51bd6f6908c7a0ba : ¬ (0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 9) :=
  fun h => absurd ((calendar 2016 9 31).mpr h) (by decide)
-- key=66bb99cc984f1648fed9c219263e cc=in act=states/jharkhand/gazette/2015/07/30 words="Friday 24th June, 2015"
theorem wd_85f4d9478b9a7e51 : ¬ ((0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2015 6) ∧ (byYears (2015-1) + start 2015 6 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 6 24 4).mpr h) (by decide)
-- key=06554a76ff0894f7b72488e8035b cc=bj act=decrets/2009/2009-669-chargeant-monsieur-joseph-ahanhanzo-ministre-de words="Dimanche 10 août 2009"
theorem wd_bb926c9adcb58b31 : ¬ ((0 < 2009 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2009 8) ∧ (byYears (2009-1) + start 2009 8 + 10 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2009 8 10 6).mpr h) (by decide)
-- key=7ffe8f54268284055c985e1d98a0 cc=ml act=decrets/2007/2007-039-portant-convocation-du-college-electoral-et words="dimanche 09 juin 2007"
theorem wd_15690231e6b71e3d : ¬ ((0 < 2007 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2007 6) ∧ (byYears (2007-1) + start 2007 6 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2007 6 9 6).mpr h) (by decide)
-- key=dcf9806e7e0e28ca973060ee9bc2 cc=im act=statutory-documents/2008/sd-0294-temporary-imposition-of-20-mph-speed-limit-order-2oo8 words="Tuesday 28 April 2008"
theorem wd_b6dd149ad3c78319 : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 4 28 1).mpr h) (by decide)
-- key=81e3a3c66e6e9b9a7b9ad11cd989 cc=in act=central/gazette/2021/09/29 words="31 June 2021"
theorem cal_c81bf9a09e25764b : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=032f2bc00b76632e43b32ace7612 cc=br act=lei/1992/lei-8458-de-1992 words="31 de junho de 1992"
theorem cal_58995290aaba1c3d : ¬ (0 < 1992 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 6) :=
  fun h => absurd ((calendar 1992 6 31).mpr h) (by decide)
-- key=87015a488aaf589993c450d29cc1 cc=fr act=2014/06/arrete-2014-05-26-009944 words="mardi 2 juillet 2014"
theorem wd_f4d9f38a05062a1e : ¬ ((0 < 2014 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2014 7) ∧ (byYears (2014-1) + start 2014 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 7 2 1).mpr h) (by decide)
-- key=ba52318c68413d39559f8d9af586 cc=fr act=2003/06/arrete-2003-06-12-237843 words="dimanche 28 juillet 2003"
theorem wd_a035db6828c1cb26 : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 28 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2003 7 28 6).mpr h) (by decide)
-- key=29e416a394c220e898a373e3a8ce cc=ga act=arretes/2022/05/000196-mcpme-fixant-le-programme-et-les-modalites-des words="samedi 25 mai 2022"
theorem wd_833e7ad5a367b403 : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 25 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 5 25 5).mpr h) (by decide)
-- key=d43c70ba5d70dbc295ea320ca9ce cc=fr act=2023/12/arrete-2023-12-14-567339 words="mardi 9 octobre 2024"
theorem wd_0751b3ae47f8324d : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2024 10 9 1).mpr h) (by decide)
-- key=ea529c7d8179d0b20a799a40fcd3 cc=fr act=2001/11/arrete-2001-11-19-763904 words="jeudi 31 janvier 2001"
theorem wd_2b1ecca3e0c6bbc9 : ¬ ((0 < 2001 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 1) ∧ (byYears (2001-1) + start 2001 1 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2001 1 31 3).mpr h) (by decide)
-- key=ba5bcf5fae57bac76e2e9dfb7aac cc=fr act=1999/05/arrete-1999-05-28-198160 words="31 avril 1999"
theorem cal_9c2a18bce4d59ace : ¬ (0 < 1999 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 4) :=
  fun h => absurd ((calendar 1999 4 31).mpr h) (by decide)
-- key=5c45d678a197a7281585ec0f3be7 cc=mg act=arretes/2013/30181-2013-portant-ouverture-et-organisation-du-concours-d words="lundi 04 octobre 2013"
theorem wd_93ed4ec5d104440f : ¬ ((0 < 2013 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2013 10) ∧ (byYears (2013-1) + start 2013 10 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 10 4 0).mpr h) (by decide)
-- key=a0e49d7df073fbfa56c93b77cb0a cc=lu act=loi/2002/11/21/n3 words="31 juin 1996"
theorem cal_a5a3adf334e1525a : ¬ (0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1996 6) :=
  fun h => absurd ((calendar 1996 6 31).mpr h) (by decide)
-- key=28a47cc21f421755b39747834bce cc=mg act=arretes/2017/12869-2017-fixant-les-calendriers-scolaires-et-les-dates-des words="Vendredi 15 décembre 2018"
theorem wd_8492cad5399285f6 : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2018 12 15 4).mpr h) (by decide)
-- key=206248f1b540f580af489e804b28 cc=fr act=2004/08/arrete-2004-08-09-806417 words="vendredi 15 octobre 2005"
theorem wd_eda71422d57f980a : ¬ ((0 < 2005 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2005 10) ∧ (byYears (2005-1) + start 2005 10 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 10 15 4).mpr h) (by decide)
-- key=a8885c999d443b67ae5820a00677 cc=fr act=2021/06/arrete-2021-06-08-673113 words="lundi 16 mars 2022"
theorem wd_dea50fb4c23e4a0b : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 3 16 0).mpr h) (by decide)
-- key=9b1b3883457b211de242dbee00fa cc=at act=bundesgesetze/2001/fmabg words="31. April 2019"
theorem cal_0a0449c953730306 : ¬ (0 < 2019 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 4) :=
  fun h => absurd ((calendar 2019 4 31).mpr h) (by decide)
-- key=f2f95b0dc3097a098ea730f404b0 cc=fr act=2009/02/arrete-2009-02-10-301528 words="lundi 10 mars 2009"
theorem wd_0b3855f01994f945 : ¬ ((0 < 2009 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2009 3) ∧ (byYears (2009-1) + start 2009 3 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 3 10 0).mpr h) (by decide)
-- key=1fc9abc27cbcf6546785ee8e33fc cc=fr act=2004/08/arrete-2004-07-16-235460 words="31 février 1979"
theorem cal_b1cc976aa33e6c8d : ¬ (0 < 1979 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1979 2) :=
  fun h => absurd ((calendar 1979 2 31).mpr h) (by decide)
-- key=ad7713540ed0015fcc88eae69aab cc=fr act=2010/09/arrete-2010-09-23-862841 words="mercredi 28 septembre 2010"
theorem wd_42304a7be1475e6c : ¬ ((0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2010 9) ∧ (byYears (2010-1) + start 2010 9 + 28 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 9 28 2).mpr h) (by decide)
-- key=73ad6df7d9a5ead3d27714cc1abb cc=fr act=2012/12/arrete-2012-12-21-835957 words="Lundi 6 juin 2013"
theorem wd_707688c8f81f3be5 : ¬ ((0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2013 6) ∧ (byYears (2013-1) + start 2013 6 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 6 6 0).mpr h) (by decide)
-- key=a7b729d3d997ef59ffccf4cc2f54 cc=fr act=2020/11/arrete-2020-10-29-515889 words="dimanche 1er décembre 2020"
theorem wd_ac0b5c592ed82bd3 : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2020 12 1 6).mpr h) (by decide)
-- key=335641e6ffc79feaf253ac3631ae cc=mg act=decrets/2010/2010-814-declarant-chomee-et-payee-la-journee-du-mercredi words="jeudi 17 novembre 2010"
theorem wd_bd8e2d0cddde993f : ¬ ((0 < 2010 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2010 11) ∧ (byYears (2010-1) + start 2010 11 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2010 11 17 3).mpr h) (by decide)
-- key=b330aa8866a4104fb404cfaa4c67 cc=fr act=2005/09/arrete-2005-09-19-421113 words="vendredi 10 novembre 2005"
theorem wd_8763325d465155a3 : ¬ ((0 < 2005 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2005 11) ∧ (byYears (2005-1) + start 2005 11 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 11 10 4).mpr h) (by decide)
-- key=fd7b28de4bfe0f1d529c85592ca8 cc=fr act=2010/09/arrete-2010-07-23-783192 words="mardi 28 octobre 2010"
theorem wd_01d387ce18553d90 : ¬ ((0 < 2010 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2010 10) ∧ (byYears (2010-1) + start 2010 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 10 28 1).mpr h) (by decide)
-- key=6e8b556f72d19c620d1a29626826 cc=fr act=1998/01/arrete-1997-12-15-373450 words="jeudi 27 février 1998"
theorem wd_7918eba91df76672 : ¬ ((0 < 1998 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1998 2) ∧ (byYears (1998-1) + start 1998 2 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1998 2 27 3).mpr h) (by decide)
-- key=66bfff5ac18b369aa5b095cf5958 cc=fr act=2013/01/arrete-2013-01-09-929012 words="mercredi 5 mars 2013"
theorem wd_c822d7eddcd27c8e : ¬ ((0 < 2013 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2013 3) ∧ (byYears (2013-1) + start 2013 3 + 5 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 3 5 2).mpr h) (by decide)
-- key=33a0ef4a49900d500d09d9eb5d26 cc=ga act=arretes/2022/05/000196-mcpme-fixant-le-programme-et-les-modalites-des words="samedi 25 mai 2022"
theorem wd_366d0086b473bbad : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 25 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 5 25 5).mpr h) (by decide)
-- key=2c8341a7461ab3475a3b1004f183 cc=dj act=decrets/1994/94-0039-pr-mec-date-des-elections-consulaires-et-la-repartition words="jeudi 13 mars 1994"
theorem wd_551337930ab5d041 : ¬ ((0 < 1994 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 1994 3) ∧ (byYears (1994-1) + start 1994 3 + 13 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 3 13 3).mpr h) (by decide)
-- key=cd93a4a4c0a37f12c303d198a68e cc=fr act=textes/arrete/2021/arrete-2021-07-09-779800 words="vendredi 15 mars 2022"
theorem wd_60ed26c62bf1e3eb : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 3 15 4).mpr h) (by decide)
-- key=e04bd6204b0a77141d9cfc7ecdb5 cc=fr act=2023/10/arrete-2023-10-02-193114 words="samedi 1er novembre 2023"
theorem wd_4aaeaef6485ff6a3 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 11 1 5).mpr h) (by decide)
-- key=18232e200a50cd2c232c1f15415a cc=fr act=2019/01/arrete-2019-01-14-039912 words="jeudi 1er février 2019"
theorem wd_95f400a4b0d922b7 : ¬ ((0 < 2019 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2019 2) ∧ (byYears (2019-1) + start 2019 2 + 1 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 2 1 3).mpr h) (by decide)
-- key=f0582f19479be7baa5c4fc547f0d cc=gi act=subsidiary/2020/270-appropriation-business-grant-terms-covid-19-regulations words="31 September 2020"
theorem cal_25bfb3d9647714f9 : ¬ (0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 9) :=
  fun h => absurd ((calendar 2020 9 31).mpr h) (by decide)
-- key=5f41cbc10a76c9d43eac2c08fa47 cc=lu act=acts/rmin/1988/1988-09-20-n1 words="jeudi 2 novembre 1988"
theorem wd_74a6952b314e4c57 : ¬ ((0 < 1988 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 1988 11) ∧ (byYears (1988-1) + start 1988 11 + 2 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1988 11 2 3).mpr h) (by decide)
-- key=9e699c283e96d7dbba090dafd55c cc=dj act=decisions/1992/92-0439-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="dimanche 1er septembre 1993"
theorem wd_06a41c952c1a7f3e : ¬ ((0 < 1993 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1993 9) ∧ (byYears (1993-1) + start 1993 9 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1993 9 1 6).mpr h) (by decide)
-- key=2e46b818925eb72dd178ef78e660 cc=be act=arrete/wallonia-service/2024/2024011582 words="dimanche 12 janvier 2024"
theorem wd_8fa92d7f46789b32 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 12 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 1 12 6).mpr h) (by decide)
-- key=ed4491b20010e3115031d5b293e8 cc=fr act=2008/05/arrete-2008-04-29-771578 words="31 juin 2009"
theorem cal_e97a0ac569140307 : ¬ (0 < 2009 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 6) :=
  fun h => absurd ((calendar 2009 6 31).mpr h) (by decide)
-- key=02fe39fd119150c0ec6b37875fd4 cc=fr act=2025/02/arrete-2025-02-13-163628 words="lundi 3 mars 2005"
theorem wd_c475c0b4ef605af8 : ¬ ((0 < 2005 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2005 3) ∧ (byYears (2005-1) + start 2005 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 3 3 0).mpr h) (by decide)
-- key=03185d737483affb7b640f1cabd9 cc=mg act=arretes/2024/11929-2024-portant-ouverture-et-organisation-du-concours-d words="jeudi 14 octobre 2024"
theorem wd_8d8388714cf30627 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 10 14 3).mpr h) (by decide)
-- key=94043928580cbbfb52cdd0b6c740 cc=fr act=2023/10/arrete-2023-09-22-132994 words="jeudi 4 mars 2024"
theorem wd_dc3dff5aa62d324d : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 4 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 3 4 3).mpr h) (by decide)
-- key=3c383659522e25bb796070d47a28 cc=fr act=2024/07/arrete-2024-07-03-880784 words="lundi 27 septembre 2024"
theorem wd_3237679817e60c49 : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 27 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 9 27 0).mpr h) (by decide)
-- key=6a8b2065112d8803932c94866b68 cc=be act=arrete/wallonia-service/2017/2017202655 words="dimanche 9 septembre 2017"
theorem wd_b9a69b46939eb547 : ¬ ((0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2017 9) ∧ (byYears (2017-1) + start 2017 9 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2017 9 9 6).mpr h) (by decide)
-- key=d6aa89113e91886e088c7c4b5c25 cc=fr act=2014/02/decision-2013-019-588541 words="mardi 28 novembre 2012"
theorem wd_089718d1f3676d9f : ¬ ((0 < 2012 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2012 11) ∧ (byYears (2012-1) + start 2012 11 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 11 28 1).mpr h) (by decide)
-- key=32291e406287d63d1ede89b30882 cc=is act=stjornartidindi/reglugerdir/2021/0000-0999/0895-um-oryggiskrofur-fyrir-jardgong words="31. apríl 2006"
theorem cal_6df2f39abaea1b3c : ¬ (0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 4) :=
  fun h => absurd ((calendar 2006 4 31).mpr h) (by decide)
-- key=5cbda7bfd032b2a9c2111d4096bd cc=gb act=acts/uksi/2014/393 words="Tuesday 11th March 2015"
theorem wd_3a19fff0aa3e87b7 : ¬ ((0 < 2015 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2015 3) ∧ (byYears (2015-1) + start 2015 3 + 11 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 3 11 1).mpr h) (by decide)
-- key=eef76fc2d1d391278e1ddf11dbe2 cc=fr act=2024/12/arrete-2024-12-20-831001 words="lundi 19 mai 2024"
theorem wd_7b589c04efa2840e : ¬ ((0 < 2024 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2024 5) ∧ (byYears (2024-1) + start 2024 5 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 5 19 0).mpr h) (by decide)
-- key=ab26bab61918b08aad51ea0a5a0e cc=fr act=2008/01/arrete-2008-01-22-991210 words="mercredi 8 février 2008"
theorem wd_fc0826ae042e09a1 : ¬ ((0 < 2008 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2008 2) ∧ (byYears (2008-1) + start 2008 2 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 2 8 2).mpr h) (by decide)
-- key=5585f4cef3d06019fdaf3e5927ba cc=mg act=arretes/2002/002-2002-fixant-les-dates-des-examens-et-concours-relevant words="Vendredi 12 mai 2002"
theorem wd_07322cf4987635c9 : ¬ ((0 < 2002 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2002 5) ∧ (byYears (2002-1) + start 2002 5 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2002 5 12 4).mpr h) (by decide)
-- key=f8848f97a9207dc2d8db923f71a5 cc=bj act=decrets/2012/2012-570-chargeant-monsieur-alassane-soumanou-ministre-de words="jeudi 14 décembre 2012"
theorem wd_c79ec6874540e63b : ¬ ((0 < 2012 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2012 12) ∧ (byYears (2012-1) + start 2012 12 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 12 14 3).mpr h) (by decide)
-- key=2e74b5f41276e5c506f5b9fe69a7 cc=fr act=2025/09/arrete-2025-09-08-250404 words="lundi 3 février 2026"
theorem wd_0d42bfeccc6e1ff2 : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 2 3 0).mpr h) (by decide)
-- key=547d837acd0232e0dadb759329ca cc=fr act=2025/02/arrete-2025-02-21-235971 words="vendredi 27 septembre 2025"
theorem wd_40da5e7c4b827615 : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 9 27 4).mpr h) (by decide)
-- key=854c50e0a511fb09ba1ef4e22df5 cc=fr act=2015/06/arrete-2015-05-12-664157 words="mercredi 17 septembre 2015"
theorem wd_ac3af2c3907aec69 : ¬ ((0 < 2015 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2015 9) ∧ (byYears (2015-1) + start 2015 9 + 17 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2015 9 17 2).mpr h) (by decide)
-- key=e63b584a260e995d16f0b8949c96 cc=it act=lr-2011-018 words="31 giugno 2012"
theorem cal_a72d6731cdf96fdc : ¬ (0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 6) :=
  fun h => absurd ((calendar 2012 6 31).mpr h) (by decide)
-- key=9d9f84d06802e9e2d81ee99cbde3 cc=in act=acts words="THURSDAY, OCTOBER 31, 2012"
theorem wd_86369601a7b85887 : ¬ ((0 < 2012 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 10) ∧ (byYears (2012-1) + start 2012 10 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 10 31 3).mpr h) (by decide)
-- key=91b8f231f08504be2b923f224804 cc=im act=statutory-documents/2007/sd-0010-temporary-suspenston-of-parktng-places-order-2oo7 words="Thursday 18 January 2006"
theorem wd_9a1e39d95cc77a95 : ¬ ((0 < 2006 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 1) ∧ (byYears (2006-1) + start 2006 1 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 1 18 3).mpr h) (by decide)
-- key=cd53abb3b25fa953219eea79771e cc=be act=autre/securite-sociale/2021/2021032270 words="30 février 2017"
theorem wd_f76cdb2ce8958025 : ¬ ((0 < 2011 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 10) ∧ (byYears (2011-1) + start 2011 10 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2011 10 2 5).mpr h) (by decide)
-- key=3536f111a134a689eb74112b63f8 cc=zw act=subsidiary/2025/204-collective-bargaining-agreement-agricultural-industry-kapent words="Friday 26th September, 2024"
theorem wd_2513ca7cff9aa1ba : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 9 26 4).mpr h) (by decide)
-- key=29c24c0e66b82ef81f35de4576f5 cc=fr act=2020/12/arrete-2020-12-01-607861 words="lundi 14 janvier 2021"
theorem wd_a177373b453d50d1 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 1 14 0).mpr h) (by decide)
-- key=a10439ae4ee984aab9a8d3f2783c cc=dj act=arretes/1949/1168-ouverture-de-la-deuxieme-session-du-conseil-repr words="lundi 31 octobre 1948"
theorem wd_05a2accbdec86c9c : ¬ ((0 < 1948 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1948 10) ∧ (byYears (1948-1) + start 1948 10 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1948 10 31 0).mpr h) (by decide)
-- key=fb488349bf1eeeefc687367a7d29 cc=fr act=2014/10/arrete-2014-10-17-641442 words="mardi 24 septembre 2015"
theorem wd_0fd964fb4bb83672 : ¬ ((0 < 2015 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2015 9) ∧ (byYears (2015-1) + start 2015 9 + 24 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 9 24 1).mpr h) (by decide)
-- key=de189adf1ec45f29c3aa874f814d cc=fr act=2014/07/arrete-2014-06-20-190768 words="mercredi 20 janvier 2015"
theorem wd_7635003773a76428 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2015 1 20 2).mpr h) (by decide)
-- key=d6e4fe97c1c57e567c9894dce6b7 cc=tg act=decisions/1963/26-d-mf-autorisant-le-paiement-des-soldes-et-salaires-du-mois-de-jan words="31 juin 1963"
theorem cal_a18987ec7586b526 : ¬ (0 < 1963 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1963 6) :=
  fun h => absurd ((calendar 1963 6 31).mpr h) (by decide)
-- key=d9dc7a1d697fce6751f09c5e7c8a cc=fr act=2006/04/arrete-2006-03-29-637075 words="vendredi 22 mai 2006"
theorem wd_38426447521338f4 : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 5 22 4).mpr h) (by decide)
-- key=f68ea63f58ab69d37c8592f9a4f6 cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 22 janvier 2021"
theorem wd_8092c9b6cc4bcad5 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 22 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 1 22 3).mpr h) (by decide)
-- key=35651e53ba202a4d8f1fd085d01e cc=fr act=textes/arrete/2025/arrete-2025-05-30-685682 words="jeudi 8 juillet 2025"
theorem wd_14ecaeb70cc54e3c : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 8 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 7 8 3).mpr h) (by decide)
-- key=1aea5fe9de5414db7485315a24f3 cc=fr act=2024/09/arrete-2024-09-24-279520 words="lundi 13 février 2025"
theorem wd_24baccea3b8f8b27 : ¬ ((0 < 2025 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2025 2) ∧ (byYears (2025-1) + start 2025 2 + 13 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 2 13 0).mpr h) (by decide)
-- key=c96f88997ef7dd4f1ba50cc6dfd1 cc=fr act=2016/12/arrete-2016-12-14-623675 words="jeudi 9 juin 2017"
theorem wd_7eaa7747204a00e5 : ¬ ((0 < 2017 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2017 6) ∧ (byYears (2017-1) + start 2017 6 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 6 9 3).mpr h) (by decide)
-- key=922d7a02272d28e7a423810130d5 cc=fr act=2020/01/arrete-2019-12-26-799210 words="jeudi 17 novembre 2020"
theorem wd_582956f07bbfb1ad : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 17 3).mpr h) (by decide)
-- key=fbf2d3ac603f5e7b6f60063b7b9a cc=fr act=textes/arrete/2025/arrete-2025-09-08-252140 words="lundi 3 février 2026"
theorem wd_54122eef8786669a : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 2 3 0).mpr h) (by decide)
-- key=5aa6f4055a3751eae2a237286ef6 cc=bi act=ordonnances/2012/610/610-1951-revision-du-calendrier-academique-2011-2012-de words="Mercredi 14 août 2012"
theorem wd_4e2f4d3299a720bd : ¬ ((0 < 2012 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2012 8) ∧ (byYears (2012-1) + start 2012 8 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2012 8 14 2).mpr h) (by decide)
-- key=1e26fa7fef2d79b757668d72493d cc=fr act=2013/01/arrete-2013-01-11-972126 words="Jeudi 21 février 2012"
theorem wd_62221d06112a099b : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 2 21 3).mpr h) (by decide)
-- key=24cfd7c530bc8c5bdb62208e2806 cc=dj act=decrets/2020/2020-320-pre-mi-organisation-du-scrutin-presidentiel-du-09-avril words="MARDI 15 MARS 2021"
theorem wd_1063452de89537db : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 3 15 1).mpr h) (by decide)
-- key=623f4195683ded2df77072a90244 cc=fr act=1995/12/arrete-1995-12-05-738897 words="mardi 14 mai 1995"
theorem wd_8f8e962ba14875e4 : ¬ ((0 < 1995 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1995 5) ∧ (byYears (1995-1) + start 1995 5 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1995 5 14 1).mpr h) (by decide)
-- key=50b847fea1b3e2bd429c1e36aa34 cc=fr act=2014/02/arrete-2014-02-03-583112 words="jeudi 29 avril 2014"
theorem wd_db220bda531a1c8a : ¬ ((0 < 2014 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2014 4) ∧ (byYears (2014-1) + start 2014 4 + 29 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 4 29 3).mpr h) (by decide)
-- key=b9a9f64419c25390fb9182d14806 cc=fr act=2011/09/arrete-2011-08-29-524181 words="mardi 5 octobre 2011"
theorem wd_b9209ec11089354b : ¬ ((0 < 2011 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2011 10) ∧ (byYears (2011-1) + start 2011 10 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 10 5 1).mpr h) (by decide)
-- key=0bb84739711e04c6fc54c7302609 cc=gb act=acts/uksi/2015/1030 words="Wednesday 6th August 2016"
theorem wd_163690c182096694 : ¬ ((0 < 2016 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2016 8) ∧ (byYears (2016-1) + start 2016 8 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 8 6 2).mpr h) (by decide)
-- key=042a9fa6ee96cde3aae31fd90779 cc=gb act=acts/uksi/2013/2467 words="Saturday 1 November 2013"
theorem wd_e753dbfaf4af0fa1 : ¬ ((0 < 2013 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2013 11) ∧ (byYears (2013-1) + start 2013 11 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2013 11 1 5).mpr h) (by decide)
-- key=cc10eaa2ca381f9d6fd8bfae133b cc=be act=arrete/emploi-travail-concertation-sociale/2004/2004201780 words="29 février 1998"
theorem cal_4b9d44729d14a490 : ¬ (0 < 1998 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1998 2) :=
  fun h => absurd ((calendar 1998 2 29).mpr h) (by decide)
-- key=b755f32d417a17b64f3335c1d994 cc=tg act=decrets/1964/64-112-portant-creation-de-primes-de-rendement-au-profit-des-person words="30 février 1962"
theorem cal_8262626e1c858d98 : ¬ (0 < 1962 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1962 2) :=
  fun h => absurd ((calendar 1962 2 30).mpr h) (by decide)
-- key=c58900343270dcc7eba525974fb0 cc=fr act=2017/12/arrete-2017-12-12-203296 words="mardi 9 janvier 2017"
theorem wd_9307cafc5567711d : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 1 9 1).mpr h) (by decide)
-- key=34d0f450866664a54b1c34f5d0dd cc=fr act=2026/06/arrete-2026-06-04-208014 words="vendredi 20 juillet 2026"
theorem wd_5c79595f4dc79591 : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 7 20 4).mpr h) (by decide)
-- key=202862a79c0cac316c723fe14541 cc=dj act=arretes/1967/1199-autorisation-de-tombola words="mercredi 15 octobre 1967"
theorem wd_99bd3db5b97105aa : ¬ ((0 < 1967 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1967 10) ∧ (byYears (1967-1) + start 1967 10 + 15 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1967 10 15 2).mpr h) (by decide)
-- key=44e8838a992fa65b63d6e7268734 cc=br act=estados/acre/leis-complementares/2018/lei-complementar-350-de-2018 words="31 de junho de 2018"
theorem cal_c6e02c60ffe07e27 : ¬ (0 < 2018 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 6) :=
  fun h => absurd ((calendar 2018 6 31).mpr h) (by decide)
-- key=64cc82ab4e65665ad0411c12139d cc=fr act=2020/12/arrete-2020-12-01-607893 words="lundi 14 janvier 2021"
theorem wd_f55983e2d2397f14 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 1 14 0).mpr h) (by decide)
-- key=ce9c3f8a2aa8efbddfac942ef9c4 cc=bi act=ordonnances/2021/610/610-1189-calendrier-academique-2021-2022-de-l-universite words="Mardi 22 juin 2022"
theorem wd_616f7a8c70d8ce98 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 6 22 1).mpr h) (by decide)
-- key=1fc8e0d71d19657c5a5bd8c4262c cc=fr act=2019/08/arrete-2019-08-19-939959 words="samedi 31 août 2018"
theorem wd_55e463372de2db11 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2018 8 31 5).mpr h) (by decide)
-- key=eada84efffc2a9149569b7ab1e23 cc=im act=statutory-documents/2008/sd-0493-temporary-imposition-of-30-mph-speed-lrmrr-order-2008 words="Saturday 27 June 2008"
theorem wd_46e36c7e950da975 : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 27 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2008 6 27 5).mpr h) (by decide)
-- key=01ada9148a2545608ae93f10887f cc=fr act=2026/02/arrete-2026-02-25-580203 words="dimanche 1er juin 2026"
theorem wd_6580d71185ebcf9b : ¬ ((0 < 2026 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 6) ∧ (byYears (2026-1) + start 2026 6 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2026 6 1 6).mpr h) (by decide)
-- key=6e51c9935e7556c9047898e7f9f5 cc=ca act=acts/bylaw/2010/2010-165 words="Monday, June 16th 2010"
theorem wd_63a34e14e9ba5454 : ¬ ((0 < 2010 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2010 6) ∧ (byYears (2010-1) + start 2010 6 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 6 16 0).mpr h) (by decide)
-- key=b69cd870d4ea1c151b77b1006e35 cc=ne act=lois/1998/98-01-portant-amnistie words="dimanche 4 juillet 1998"
theorem wd_128cacbc8540d9ee : ¬ ((0 < 1998 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1998 7) ∧ (byYears (1998-1) + start 1998 7 + 4 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1998 7 4 6).mpr h) (by decide)
-- key=ad871da57e4acc429097225bcaf0 cc=fr act=2024/10/decision-2024-181-417157 words="31 avril 2024"
theorem cal_f26b49b3d028c3db : ¬ (0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 4) :=
  fun h => absurd ((calendar 2024 4 31).mpr h) (by decide)
-- key=552972b839fd5a02954fa82c557c cc=fr act=2025/10/arrete-2025-10-16-416018 words="mercredi 24 février 2026"
theorem wd_a74375e07a7d2574 : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2026 2 24 2).mpr h) (by decide)
-- key=1b9dc6f7802584590ae40c21cd17 cc=im act=statutory-documents/2006/sd-0178-temporary-footway-closure-order-2006 words="Sunday 1 April 2006"
theorem wd_5f44df53981eddbf : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 4 1 6).mpr h) (by decide)
-- key=e43e29317231849d2d24b8718ed1 cc=fr act=2003/12/arrete-2003-11-17-431924 words="vendredi 5 janvier 2004"
theorem wd_608cb0e2219f8459 : ¬ ((0 < 2004 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2004 1) ∧ (byYears (2004-1) + start 2004 1 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 1 5 4).mpr h) (by decide)
-- key=8bbdfef137c2bf155fcdcf86a3b6 cc=fr act=1999/07/arrete-1999-06-23-211602 words="vendredi 30 septembre 1999"
theorem wd_c3e5b55e25ccb01e : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=df0977497ac0b929eeb118620758 cc=fr act=2020/06/deliberation-2020-161-057217 words="31 juin 2021"
theorem cal_2b03c8bd32d0e61b : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=a6c9115109314441e2b7cb03097a cc=nl act=acts/s-gravenhage/regeling/undated/regeling-2026-CVDR758903 words="31 april 2029"
theorem cal_b012df86ddee7240 : ¬ (0 < 2029 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2029 4) :=
  fun h => absurd ((calendar 2029 4 31).mpr h) (by decide)
-- key=a08476cf64ea2adec94a65521437 cc=fr act=2024/05/decision-2024-423-584536 words="mardi 21 mai 2022"
theorem wd_afa4d1130b8ca13e : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 5 21 1).mpr h) (by decide)
-- key=91e9132308aa5260ab3603819dcd cc=br act=acts/decreto/2019/47946 words="31 de setembro de 2016"
theorem cal_07ce2d543654fb6a : ¬ (0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 9) :=
  fun h => absurd ((calendar 2016 9 31).mpr h) (by decide)
-- key=cbb3eadfb7c40ffcc6ff1150c071 cc=cr act=municipal/santa-barbara/2018/reglamento-para-la-atencion-de-denuncias-presentadas-ante-la words="29 de febrero del 2018"
theorem cal_e7a3ee5f92f7f525 : ¬ (0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2018 2) :=
  fun h => absurd ((calendar 2018 2 29).mpr h) (by decide)
-- key=4143f848a0d7ca061cf084ead9ef cc=ve act=leyes/1984/3404-ley-organica-de-los-territorios-federales words="31 de junio de 1940"
theorem cal_2969ea3bfb4605ea : ¬ (0 < 1940 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1940 6) :=
  fun h => absurd ((calendar 1940 6 31).mpr h) (by decide)
-- key=67b20c9d22f05d2db2fbcdf240ce cc=fr act=textes/arrete/2025/arrete-2025-04-22-509223 words="mardi 5 novembre 2025"
theorem wd_8be7707201d51df2 : ¬ ((0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 11) ∧ (byYears (2025-1) + start 2025 11 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 11 5 1).mpr h) (by decide)
-- key=c298b8ef3dd692eb8662f0f1ea5c cc=it act=normativa/dpr/1952/2595 words="31 febbraio 1952"
theorem cal_e8a84d45f661850b : ¬ (0 < 1952 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1952 2) :=
  fun h => absurd ((calendar 1952 2 31).mpr h) (by decide)
-- key=ce2c181a221e3971c1682d8a657e cc=cd act=arretes/1993/1993-10-29-application-reglementation-servitudes words="vendredi 21 août 1993"
theorem wd_2381ae1720832464 : ¬ ((0 < 1993 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1993 8) ∧ (byYears (1993-1) + start 1993 8 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1993 8 21 4).mpr h) (by decide)
-- key=59190c125fa023b989fc49c91d0c cc=fr act=2013/02/arrete-2013-01-16-090505 words="jeudi 28 mars 2012"
theorem wd_0c43982bc314dd83 : ¬ ((0 < 2012 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2012 3) ∧ (byYears (2012-1) + start 2012 3 + 28 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 3 28 3).mpr h) (by decide)
-- key=1b5ed7e4cedfaee1b59e393eb6d9 cc=it act=normativa/dpr/1975/772 words="31 novembre 1967"
theorem cal_c823bed4838a40de : ¬ (0 < 1967 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1967 11) :=
  fun h => absurd ((calendar 1967 11 31).mpr h) (by decide)
-- key=66f9ece3c90caecdf571b4b0ad81 cc=fr act=2019/08/arrete-2019-08-07-919093 words="31 février 2019"
theorem cal_505e8e3a986912eb : ¬ (0 < 2019 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 2) :=
  fun h => absurd ((calendar 2019 2 31).mpr h) (by decide)
-- key=36efc8bcc169bff564ba3dd473f0 cc=pt act=legislacao/decreto-lei/2003/72-h words="31 de Junho de 2004"
theorem cal_675cc43cc1b424c7 : ¬ (0 < 2004 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 6) :=
  fun h => absurd ((calendar 2004 6 31).mpr h) (by decide)
-- key=923ea440256568f8bc865cb7df72 cc=fr act=textes/arrete/2026/arrete-2026-11-06-106836 words="vendredi 26 avril 2027"
theorem wd_b6caca06e1aa7e16 : ¬ ((0 < 2027 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2027 4) ∧ (byYears (2027-1) + start 2027 4 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2027 4 26 4).mpr h) (by decide)
-- key=8984eb8c29d955f2be8dee3903ec cc=fr act=2015/12/arrete-2015-12-11-638405 words="vendredi 11 juin 2016"
theorem wd_43c319eb098cedb1 : ¬ ((0 < 2016 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2016 6) ∧ (byYears (2016-1) + start 2016 6 + 11 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 6 11 4).mpr h) (by decide)
-- key=061da2feef1b4e641738058d34ff cc=fr act=2017/09/arrete-2017-09-18-608461 words="lundi 29 mai 2018"
theorem wd_f9dc4611b68d6600 : ¬ ((0 < 2018 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2018 5) ∧ (byYears (2018-1) + start 2018 5 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 5 29 0).mpr h) (by decide)
-- key=dc3a0a032efcc8fd2c3f50011588 cc=cr act=municipal/sarapiqui/2018/reglamento-a-la-modalidad-de-teletrabajo-de-la-municipalidad words="31 de setiembre de 2008"
theorem cal_7c386e68b34dc24c : ¬ (0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 9) :=
  fun h => absurd ((calendar 2008 9 31).mpr h) (by decide)
-- key=93011e556aea5d5644c68bec7d72 cc=tt act=acts/order/1982/140 words="Saturday, 1st January, 1982"
theorem wd_f3b052051aa5aa5d : ¬ ((0 < 1982 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1982 1) ∧ (byYears (1982-1) + start 1982 1 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1982 1 1 5).mpr h) (by decide)
-- key=2663200138cf38267d7e0bee452f cc=in act=states/meghalaya/gazette/2010/12/23 words="31st September, 2010"
theorem cal_1856625af363a173 : ¬ (0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2010 9) :=
  fun h => absurd ((calendar 2010 9 31).mpr h) (by decide)
-- key=309506382cf5b2cae7f26e261f56 cc=be act=arrete/french-community/2000/2001029079 words="lundi 12 avril 2002"
theorem wd_b3ef50f19618874e : ¬ ((0 < 2002 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2002 4) ∧ (byYears (2002-1) + start 2002 4 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 4 12 0).mpr h) (by decide)
-- key=069dfc6a08b939066a4be0731926 cc=be act=arrete/securite-sociale/2007/2007023218 words="29 février 1982"
theorem cal_12d701f1efe8341a : ¬ (0 < 1982 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1982 2) :=
  fun h => absurd ((calendar 1982 2 29).mpr h) (by decide)
-- key=a665030dde1df80308c038c86b8c cc=ro act=lege/2014/7 words="31 iunie 2014"
theorem cal_87e0c8728b18dc21 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=baa0971e553888633e8cf29abf83 cc=be act=arrete/brussels-capital/2016/2016031724 words="mercredi 31 août 2017"
theorem wd_2740d2a054d70fca : ¬ ((0 < 2017 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 8) ∧ (byYears (2017-1) + start 2017 8 + 31 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 8 31 2).mpr h) (by decide)
-- key=74b052cda9db2d03261927d186a2 cc=fr act=2023/02/arrete-2023-02-06-100514 words="vendredi 25 août 2022"
theorem wd_016cc7e059c17b85 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 8 25 4).mpr h) (by decide)
-- key=74a790e638782e933e00d50e4473 cc=be act=arrete/emploi-travail/1999/1999012290 words="31 septembre 1999"
theorem cal_3ec2b2b858082828 : ¬ (0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 9) :=
  fun h => absurd ((calendar 1999 9 31).mpr h) (by decide)
-- key=310c0e8990f5259c487369d901de cc=mg act=arretes/2004/13877-2004-portant-organisation-du-concours-de-recrutement words="jeudi 25 octobre 2004"
theorem wd_7c5702df0bd3c391 : ¬ ((0 < 2004 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2004 10) ∧ (byYears (2004-1) + start 2004 10 + 25 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 10 25 3).mpr h) (by decide)
-- key=095872566d5b33c69d76d0983c85 cc=fr act=textes/arrete/2025/arrete-2025-12-03-996249 words="jeudi 5 mars 2025"
theorem wd_b3f6b609d0acaf7d : ¬ ((0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 3) ∧ (byYears (2025-1) + start 2025 3 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 3 5 3).mpr h) (by decide)
-- key=8cc7748db277412a717586ce8a6f cc=fr act=2025/12/arrete-2025-12-03-993561 words="jeudi 5 mars 2025"
theorem wd_ba13ce146e2aa4be : ¬ ((0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 3) ∧ (byYears (2025-1) + start 2025 3 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 3 5 3).mpr h) (by decide)
-- key=21c160cbe5968628184516272fc5 cc=pk act=acts/rules/2016/2016-bfd66dd3 words="MONDAY, 12TH JULY, 2016"
theorem wd_c8d8f2fac07f0436 : ¬ ((0 < 2016 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2016 7) ∧ (byYears (2016-1) + start 2016 7 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 7 12 0).mpr h) (by decide)
-- key=46f56b17547b268c671874148c67 cc=fr act=2017/12/arrete-2017-11-28-186271 words="mercredi 8 août 2017"
theorem wd_f5ec524bac6ebc28 : ¬ ((0 < 2017 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 8) ∧ (byYears (2017-1) + start 2017 8 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 8 8 2).mpr h) (by decide)
-- key=aba70201108e53aa3aa64f086254 cc=fr act=2013/08/arrete-2013-08-12-904821 words="mardi 22 janvier 2014"
theorem wd_78aebb611d565bd6 : ¬ ((0 < 2014 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2014 1) ∧ (byYears (2014-1) + start 2014 1 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 1 22 1).mpr h) (by decide)
-- key=88965cb67d16a5dbb24045a17144 cc=lr act=regulations/2016/regulation-no-cbl-rsd-ins-003-2016-concerning-financial-stat words="MONDAY, MARCH 23, 2016"
theorem wd_fead4da75ac6dd50 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 23 0).mpr h) (by decide)
-- key=c23b92d0628518c501fb7a73c3c9 cc=be act=decret/wallonia-service/2016/2016203973 words="31 septembre 2021"
theorem cal_1be2813182fd7023 : ¬ (0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 9) :=
  fun h => absurd ((calendar 2021 9 31).mpr h) (by decide)
-- key=f182dabccb548410a0974c5a12fb cc=fr act=2020/06/arrete-2020-06-24-046082 words="lundi 1er juillet 2020"
theorem wd_d20bac73f26ef71f : ¬ ((0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 7) ∧ (byYears (2020-1) + start 2020 7 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 7 1 0).mpr h) (by decide)
-- key=f326bd238f1043edcd7deb90cbf1 cc=mg act=decrets/2023/2023-1397-modifiant-et-completant-certaines-dispositions-du words="lundi 14 novembre 2023"
theorem wd_2e591a1f11ba0b95 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 11 14 0).mpr h) (by decide)
-- key=5542d7f8971998c0ac4294cbab03 cc=mc act=arretes-ministeriels/2026/2026-406-portant-reglementation-de-la-circulation-des words="samedi 28 août 2026"
theorem wd_55d197026cc2c3b5 : ¬ ((0 < 2026 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2026 8) ∧ (byYears (2026-1) + start 2026 8 + 28 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 8 28 5).mpr h) (by decide)
-- key=13b42e43d89179a91b5f68b9a8c4 cc=ga act=decrets/1997/01/69-pr-midsm-portant-ouverture-de-la-campagne-electorale-et words="lundi 26 janvier 1997"
theorem wd_3d2942766bffde23 : ¬ ((0 < 1997 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1997 1) ∧ (byYears (1997-1) + start 1997 1 + 26 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1997 1 26 0).mpr h) (by decide)
-- key=7d139d5e6812d9700b3c602b590a cc=be act=arrete/finances/2002/2002003334 words="31 septembre 2002"
theorem cal_fdda99d8a84cd52c : ¬ (0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 6) :=
  fun h => absurd ((calendar 2025 6 31).mpr h) (by decide)
-- key=6de4a4ce62a2fac576f1a9e2901a cc=ro act=ordin/cncan/2016/137 words="31 noiembrie 2017"
theorem cal_1b31af21382ea096 : ¬ (0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 11) :=
  fun h => absurd ((calendar 2017 11 31).mpr h) (by decide)
-- key=63c2f7ebe6d14e567597d8dbf267 cc=de act=ausfuehrungsgesetz-nrw-gluecksspielstaatsvertrag-ag-gluestv words="31. Juni 2026"
theorem cal_78d670d09a078899 : ¬ (0 < 2026 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 6) :=
  fun h => absurd ((calendar 2026 6 31).mpr h) (by decide)
-- key=1217199838d95bf06bec8a11c37c cc=fr act=2008/07/arrete-2008-07-18-233840 words="31 juin 2009"
theorem cal_de1a6e981d0afb44 : ¬ (0 < 2009 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 6) :=
  fun h => absurd ((calendar 2009 6 31).mpr h) (by decide)
-- key=984443fe4d8def0e24cd4e79b730 cc=sm act=leggi/2012/150-legge-21-dicembre-2012-n-150-bilanci-di-previsione-dello words="31 giugno 2013"
theorem cal_e7f81156cacc4c0d : ¬ (0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 6) :=
  fun h => absurd ((calendar 2013 6 31).mpr h) (by decide)
-- key=335e5f4f63b259b1a6dcfd68e785 cc=fr act=2023/12/arrete-2023-12-14-594994 words="jeudi 15 janvier 2024"
theorem wd_ba8c8aba90c27fe2 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 1 15 3).mpr h) (by decide)
-- key=d13723a5e4aa265e13c985e8a283 cc=sz act=subsidiary/2012/051-maximum-wholesale-and-retail-prices-of-petroleum-products-no words="Friday 31 March 2012"
theorem wd_caa1bcdad6d426f9 : ¬ ((0 < 2012 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 3) ∧ (byYears (2012-1) + start 2012 3 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2012 3 31 4).mpr h) (by decide)
-- key=a0b8215518472d0dbafc2eb03fea cc=br act=acts/decreto/2022/52178 words="31 de novembro de 2029"
theorem cal_f7c54bd1d28256c1 : ¬ (0 < 2029 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2029 11) :=
  fun h => absurd ((calendar 2029 11 31).mpr h) (by decide)
-- key=b47f0039d5aef725f3c48d33acbc cc=fr act=2025/02/arrete-2025-02-13-163639 words="lundi 3 mars 2005"
theorem wd_9e37030af37410ea : ¬ ((0 < 2005 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2005 3) ∧ (byYears (2005-1) + start 2005 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 3 3 0).mpr h) (by decide)
-- key=d63b4dbfc162247493dd45b455dc cc=fr act=2018/04/decision-2017-5263-5264-sen-775831 words="31 septembre 2017"
theorem cal_a53b6a1ff3620848 : ¬ (0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 9) :=
  fun h => absurd ((calendar 2017 9 31).mpr h) (by decide)
-- key=45205f460e6ecf0813f1fb15c9b9 cc=dj act=decisions/1973/73-686-sg-dates-de-la-deuxieme-session-1973-des-epreuves-a words="Mercredi 30 octobre 1973"
theorem wd_883da16bc1552408 : ¬ ((0 < 1973 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1973 10) ∧ (byYears (1973-1) + start 1973 10 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1973 10 30 2).mpr h) (by decide)
-- key=c8aeac4143fb43dae527882d8e77 cc=ga act=decrets/1991/03/197-pr-matcl-portant-convocation-du-college-electoral-pour-l words="samedi 3 mars 1991"
theorem wd_8547ef1c6be5dbc3 : ¬ ((0 < 1991 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1991 3) ∧ (byYears (1991-1) + start 1991 3 + 3 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1991 3 3 5).mpr h) (by decide)
-- key=2c449931f3e377b740ee6d4a13bf cc=dj act=decisions/1980/80-1506-sg-en-periodes-dinterruption-des-classes-pour-lannee-s words="Mardi 9 Mars 1981"
theorem wd_0fdeb52f03fe191e : ¬ ((0 < 1981 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 1981 3) ∧ (byYears (1981-1) + start 1981 3 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1981 3 9 1).mpr h) (by decide)
-- key=09bf7d37a235b6b8e6cfb663b55d cc=fr act=2018/04/arrete-2018-04-04-847854 words="vendredi 29 juin 2017"
theorem wd_4d78928d0e0d27ef : ¬ ((0 < 2017 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2017 6) ∧ (byYears (2017-1) + start 2017 6 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 6 29 4).mpr h) (by decide)
-- key=b6713aac9a75b2bf4c26eb5bfad4 cc=dj act=arretes/1986/86-1090-pr-fp-date-de-lelection-les-modalites-du-scrutin-la-co words="lundi 22 novembre 1986"
theorem wd_8cdcfac788ef295b : ¬ ((0 < 1986 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1986 11) ∧ (byYears (1986-1) + start 1986 11 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1986 11 22 0).mpr h) (by decide)
-- key=a6fed64c0ecaf285408c2bbee775 cc=fr act=2025/12/decision-2025-12-05-005142 words="vendredi 5 février 2026"
theorem wd_302bb699b3f4aef4 : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 2 5 4).mpr h) (by decide)
-- key=16c9fcea2cb12e7bbbf94fa62082 cc=pa act=leyes/1983/0017-le-entrega-directamente-trabajadores-sector-publico words="31 de abril de 1975"
theorem cal_8da180b3e5ea0902 : ¬ (0 < 1975 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1975 4) :=
  fun h => absurd ((calendar 1975 4 31).mpr h) (by decide)
-- key=6336a84922286161a8998328aebc cc=sn act=decrets/2010/decret-2010-799 words="29 février 1926"
theorem cal_936cad0e070d9371 : ¬ (0 < 1926 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1926 2) :=
  fun h => absurd ((calendar 1926 2 29).mpr h) (by decide)
-- key=83b6cfa879ccb7997a1776c6bc3d cc=dj act=arretes/1946/n-1177-pour-le-13-octobre-1946-la-date-du-referendum-a words="dimanche 15 octobre 1946"
theorem wd_883e3975d6f1919f : ¬ ((0 < 1946 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1946 10) ∧ (byYears (1946-1) + start 1946 10 + 15 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1946 10 15 6).mpr h) (by decide)
-- key=9fa3eb2d907e25132f4da47d4e07 cc=fr act=2011/01/arrete-2011-01-05-448493 words="mardi 21 avril 2011"
theorem wd_98e2b922a7c8e53d : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 4 21 1).mpr h) (by decide)
-- key=12431ce596e6d9ae8b1e3181cf3e cc=mg act=arretes/2006/18411-2006-portant-ouverture-d-un-concours-professionnel-et words="vendredi 04 Janvier 2007"
theorem wd_736e9325626553e2 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 1 4 4).mpr h) (by decide)
-- key=140949bdaf3b8d40c378afdad78a cc=bi act=ordonnances/2023/610/610-004-fixation-du-calendrier-academique-2022-2023-de-l words="jeudi 05 janvier 2022"
theorem wd_79dec1ae227ef6cf : ¬ ((0 < 2022 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 1) ∧ (byYears (2022-1) + start 2022 1 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 1 5 3).mpr h) (by decide)
-- key=85053db385c5c5a474365c594830 cc=fr act=2010/02/arrete-2010-01-28-809323 words="mardi 15 avril 2010"
theorem wd_fcae8b1599cf4db9 : ¬ ((0 < 2010 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2010 4) ∧ (byYears (2010-1) + start 2010 4 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 4 15 1).mpr h) (by decide)
-- key=523c93325dfe0d06008294ad446b cc=fr act=2006/02/arrete-2006-01-31-818746 words="vendredi 3 juin 2006"
theorem wd_2e566bfe7e03a362 : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 3 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 6 3 4).mpr h) (by decide)
-- key=949038b23ba41415901f022f81d0 cc=fr act=2008/02/arrete-2008-02-14-125327 words="mercredi 14 mars 2008"
theorem wd_a3f41a53eb9c9a48 : ¬ ((0 < 2008 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2008 3) ∧ (byYears (2008-1) + start 2008 3 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 3 14 2).mpr h) (by decide)
-- key=873603256a9e7a6de43495ccf1a6 cc=fr act=2013/02/arrete-2013-02-08-063741 words="mardi 18 juin 2012"
theorem wd_6c458b2a0714ccd3 : ¬ ((0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2012 6) ∧ (byYears (2012-1) + start 2012 6 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 6 18 1).mpr h) (by decide)
-- key=72147b2f822a78f859bd5986aad8 cc=fr act=2019/01/arrete-2019-01-18-052331 words="31 juin 2019"
theorem cal_8303cc538fc55c9f : ¬ (0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 6) :=
  fun h => absurd ((calendar 2019 6 31).mpr h) (by decide)
-- key=9b620aa7fb81aa2710940bd1704d cc=us act=local/minneapolis/code/00935-385-40-restrictions-regarding-certain-aspects-of-use-of-unman words="Tuesday July 16, 2018"
theorem wd_b7bdfb5b515caeca : ¬ ((0 < 2018 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2018 7) ∧ (byYears (2018-1) + start 2018 7 + 16 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2018 7 16 1).mpr h) (by decide)
-- key=006a7e5976fc24ea10e8cbc1f34f cc=co act=acts/decree/2021/decreto--1026-2021 words="31 de noviembre de 2021"
theorem cal_4bf50c6977bd117d : ¬ (0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 11) :=
  fun h => absurd ((calendar 2021 11 31).mpr h) (by decide)
-- key=255137a4574dd35b64ad6dc106b6 cc=mg act=arretes/2003/163-2003-fixant-les-dates-des-examens-et-concours-relevant words="Lundi 16 avril 2003"
theorem wd_aa8bb47963a908fa : ¬ ((0 < 2003 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2003 4) ∧ (byYears (2003-1) + start 2003 4 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 4 16 0).mpr h) (by decide)
-- key=54d029e7988a8b0be34a793d34d5 cc=md act=law/2023/113 words="31 iunie 2024"
theorem cal_b7da547fb7b72778 : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=966058936b15f3af85a093ee3c05 cc=mg act=decrets/2023/2023-865-fixant-les-modalites-d-organisation-de-l-election words="mercredi 02 novembre 2023"
theorem wd_464b2d7eaeea4cf9 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 2 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2023 11 2 2).mpr h) (by decide)
-- key=bff077c83988765a039822400cd8 cc=fr act=2009/11/arrete-2009-10-26-334478 words="mercredi 31 décembre 2009"
theorem wd_0048a293410d7fea : ¬ ((0 < 2009 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 12) ∧ (byYears (2009-1) + start 2009 12 + 31 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2009 12 31 2).mpr h) (by decide)
-- key=c881a6d57ffea54ccde167845ae9 cc=fr act=2001/03/arrete-2001-03-26-222396 words="vendredi 31 mai 2001"
theorem wd_e4e46dd627ebfd70 : ¬ ((0 < 2001 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 5) ∧ (byYears (2001-1) + start 2001 5 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2001 5 31 4).mpr h) (by decide)
-- key=f1e8fd1a4272020908880e941dc3 cc=br act=acts/decreto/2025/58024 words="31 de setembro de 2032"
theorem cal_34aa3aaef7eef46d : ¬ (0 < 2032 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2032 9) :=
  fun h => absurd ((calendar 2032 9 31).mpr h) (by decide)
-- key=aa62133fb33066e4a539451c176e cc=im act=statutory-documents/2005/sd-0017-temporary-prohtbttton-of-through-trafftc-order-200s words="Friday 18th January 2005"
theorem wd_dacb51e0e83bf749 : ¬ ((0 < 2005 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2005 1) ∧ (byYears (2005-1) + start 2005 1 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 1 18 4).mpr h) (by decide)
-- key=237aae333deed5f6bcfd23791d3d cc=fr act=2016/12/arrete-2016-12-07-623664 words="mercredi 8 mars 2016"
theorem wd_dec7fc489e2e5551 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 3 8 2).mpr h) (by decide)
-- key=79abed7ec4a03394e787e5f062b5 cc=fr act=1999/07/arrete-1999-06-21-577584 words="mercredi 25 novembre 1999"
theorem wd_3f9385330241674b : ¬ ((0 < 1999 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1999 11) ∧ (byYears (1999-1) + start 1999 11 + 25 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1999 11 25 2).mpr h) (by decide)
-- key=308eb792b6e34d8a1b1d8c602d5c cc=fr act=2022/08/arrete-2022-08-16-203427 words="vendredi 10 novembre 2022"
theorem wd_481d4dcb979ac0e8 : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 11 10 4).mpr h) (by decide)
-- key=3c79eea96f56a28b09e4c4707bb3 cc=ht act=lois/2016/05-04-remplacant-le-decret-du-16-fevrier-2005 words="mercredi 12 mai 2014"
theorem wd_ee3f467f86e0476c : ¬ ((0 < 2014 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2014 5) ∧ (byYears (2014-1) + start 2014 5 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 5 12 2).mpr h) (by decide)
-- key=739f9c82d85849e8f39e4878eed0 cc=mg act=arretes/2012/24920-2012-portant-ouverture-et-organisation-du-recrutement words="lundi 15 septembre 2012"
theorem wd_c8b4d0cbf1ff68dd : ¬ ((0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2012 9) ∧ (byYears (2012-1) + start 2012 9 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 9 15 0).mpr h) (by decide)
-- key=1eb135b47aead8838be86d549244 cc=fr act=2026/07/decret-2026-636-440907 words="29 février 2026"
theorem cal_592ffeb16a4a45cf : ¬ (0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2026 2) :=
  fun h => absurd ((calendar 2026 2 29).mpr h) (by decide)
-- key=61fc9861bb283b862e333e6276de cc=fr act=1996/11/arrete-1996-11-12-195891 words="jeudi 18 février 1997"
theorem wd_5b2cfa9f5fe399b4 : ¬ ((0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1997 2) ∧ (byYears (1997-1) + start 1997 2 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 2 18 3).mpr h) (by decide)
-- key=c24ff5fdd76fe287a8b0995af2bd cc=im act=statutory-documents/2009 words="Monday 12 March 2009"
theorem wd_c3d2433770f00e99 : ¬ ((0 < 2009 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2009 3) ∧ (byYears (2009-1) + start 2009 3 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 3 12 0).mpr h) (by decide)
-- key=90514ac4457b21fbe89af521f33c cc=fr act=2015/06/arrete-2015-05-12-666695 words="mercredi 1er octobre 2015"
theorem wd_1e47f54fbee50467 : ¬ ((0 < 2015 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2015 10) ∧ (byYears (2015-1) + start 2015 10 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2015 10 1 2).mpr h) (by decide)
-- key=40b3e92497c63e1e78712544f562 cc=us act=acts/ordinance/2025/2025-27 words="Wednesday, July 3, 2025"
theorem wd_20a8f8d8846334f5 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2025 7 3 2).mpr h) (by decide)
-- key=74ef8d4311e4bfe1fcbd23a4e52a cc=im act=statutory-documents/2007/sd-0423-temporary-closure-no-3-order-2oo7 words="Wednesday 30 May 2006"
theorem wd_274b57fd3a60b9aa : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 5 30 2).mpr h) (by decide)
-- key=70a9e135e3f920827f104abe007e cc=fr act=2003/04/arrete-2003-04-01-786810 words="mardi 30 avril 2003"
theorem wd_9d827dc3e0a6feca : ¬ ((0 < 2003 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2003 4) ∧ (byYears (2003-1) + start 2003 4 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 4 30 1).mpr h) (by decide)
-- key=2573a15aa279033897b6dbea14fc cc=mg act=decrets/2023/2023-1397-modifiant-et-completant-certaines-dispositions-du words="samedi 12 novembre 2023"
theorem wd_87119468a9e884d4 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 12 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 11 12 5).mpr h) (by decide)
-- key=18fbb5792c8afd76fecc63826918 cc=br act=acts/lei-ordinaria/2010/14028 words="31 de junho de 2011"
theorem cal_1a4a5ab49f3dcf36 : ¬ (0 < 2011 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2011 6) :=
  fun h => absurd ((calendar 2011 6 31).mpr h) (by decide)
-- key=d27fbbf2af1b768160eb38ac35f2 cc=im act=statutory-documents/2009 words="Monday 12 March 2009"
theorem wd_ac3b4f41227a56d0 : ¬ ((0 < 2009 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2009 3) ∧ (byYears (2009-1) + start 2009 3 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 3 12 0).mpr h) (by decide)
-- key=faae56f81116844cea442744381c cc=fr act=2000/09/decision-2000-471-766617 words="31 septembre 1999"
theorem cal_e6404c183c83902c : ¬ (0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 9) :=
  fun h => absurd ((calendar 1999 9 31).mpr h) (by decide)
-- key=0c81ff270573eae8c2ff3b3b90d9 cc=bj act=decrets/2017/2017-384-portant-agrement-de-la-societe-de-ciment-de words="mercredi 28 février 2017"
theorem wd_620f4bcb5d3eca9e : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 28 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 2 28 2).mpr h) (by decide)
-- key=adb22aeab6f3b62a39517996aadb cc=km act=lois/2001/accord-de-cogestion-des-pecheries-traditionnelles-et-ar words="31 septembre 2019"
theorem cal_7acc67c7c11568b1 : ¬ (0 < 2019 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 9) :=
  fun h => absurd ((calendar 2019 9 31).mpr h) (by decide)
-- key=29463e12b38375521d20b505f8e8 cc=bj act=decrets/2015/2015-655-portant-transmission-a-l-assemblee-nationale-pour words="jeudi 09 août 2015"
theorem wd_51f19883ed7f66b8 : ¬ ((0 < 2015 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2015 8) ∧ (byYears (2015-1) + start 2015 8 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2015 8 9 3).mpr h) (by decide)
-- key=1d877fdf9464ec83c07bffec2899 cc=tg act=arretes/1945/318-f-reorganisant-le-cadre-local-superieur-des-travaux-publics-du words="29 février 1909"
theorem cal_ba12587272178dec : ¬ (0 < 1909 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1909 2) :=
  fun h => absurd ((calendar 1909 2 29).mpr h) (by decide)
-- key=f66fded002d4add1cf01b7d91819 cc=br act=acts/decreto/2010/2455 words="29 de fevereiro de 2010"
theorem cal_b0e4d37465e0271f : ¬ (0 < 2010 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2010 2) :=
  fun h => absurd ((calendar 2010 2 29).mpr h) (by decide)
-- key=d91fc1cdf8119cd1ed5d9b991ff2 cc=fr act=2010/12/arrete-2010-12-01-161875 words="mardi 14 février 2011"
theorem wd_9776246d398698bb : ¬ ((0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2011 2) ∧ (byYears (2011-1) + start 2011 2 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 2 14 1).mpr h) (by decide)
-- key=b8642a2b119cf49d681e2be7b5a6 cc=mg act=arretes/2008/21528-2008-fixant-les-dates-des-examens-et-concours-relevant words="Vendredi 25 juin 2009"
theorem wd_f6e1e7ba01c5ddfb : ¬ ((0 < 2009 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2009 6) ∧ (byYears (2009-1) + start 2009 6 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2009 6 25 4).mpr h) (by decide)
-- key=5410fa5d4c3621996bfe9179d189 cc=nz act=green-land-claims-settlement-act-1870 words="30th February, 1840"
theorem cal_6d9907d06e008528 : ¬ (0 < 1840 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1840 2) :=
  fun h => absurd ((calendar 1840 2 30).mpr h) (by decide)
-- key=3e00666381202e3d86d0f4bd9229 cc=be act=arrete/sante-publique-securite-chaine-alimentaire-envir/2006/2006022499 words="31 juin 2006"
theorem cal_a875642fba380d6a : ¬ (0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 6) :=
  fun h => absurd ((calendar 2006 6 31).mpr h) (by decide)
-- key=a2b2d20157935227cc52a457635a cc=fr act=1992/11/arrete-1992-10-29-726283 words="mardi 2 décembre 1992"
theorem wd_7405f0310480a0a3 : ¬ ((0 < 1992 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 1992 12) ∧ (byYears (1992-1) + start 1992 12 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1992 12 2 1).mpr h) (by decide)
-- key=74d6de876f443692ad6bed0881c1 cc=fr act=2013/08/arrete-2013-07-23-842793 words="jeudi 14 novembre 2014"
theorem wd_12ac090fb4cb6ac6 : ¬ ((0 < 2014 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2014 11) ∧ (byYears (2014-1) + start 2014 11 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 11 14 3).mpr h) (by decide)
-- key=d3458922a81f5db8e0327e28e809 cc=fr act=2012/03/arrete-2012-03-08-491400 words="mardi 2 mai 2012"
theorem wd_32a115801863822d : ¬ ((0 < 2012 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2012 5) ∧ (byYears (2012-1) + start 2012 5 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 5 2 1).mpr h) (by decide)
-- key=ac9675438d7dc93b2b06e091ad36 cc=fr act=2001/05/arrete-2001-05-15-223256 words="mercredi 17 janvier 2002"
theorem wd_2d0139feaa69fa48 : ¬ ((0 < 2002 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2002 1) ∧ (byYears (2002-1) + start 2002 1 + 17 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2002 1 17 2).mpr h) (by decide)
-- key=7bc19086ef032eaf78380b5ea358 cc=fr act=2006/04/arrete-2006-04-07-240816 words="mercredi 18 avril 2006"
theorem wd_e6678f8b694d894c : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 4 18 2).mpr h) (by decide)
-- key=64ef7270af59d90840312026a554 cc=fr act=2007/02/decision-2006-898-423578 words="31 juin 2006"
theorem cal_2d9af3a544ebffe6 : ¬ (0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 6) :=
  fun h => absurd ((calendar 2006 6 31).mpr h) (by decide)
-- key=b8c65e8646ac2cf90f6e2651e113 cc=ml act=decrets/2008/2008-411-portant-repartition-des-contingents-honorifiques words="30 février 2005"
theorem cal_ec17be7210b1d2e4 : ¬ (0 < 2005 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2005 2) :=
  fun h => absurd ((calendar 2005 2 30).mpr h) (by decide)
-- key=33d5160fbdcdbd161ce226bc62cf cc=fr act=2017/10/arrete-2017-09-27-699342 words="31 septembre 2022"
theorem cal_0b63c2c85523111d : ¬ (0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 9) :=
  fun h => absurd ((calendar 2022 9 31).mpr h) (by decide)
-- key=e38a938f8d76070625f6bc783a5c cc=fr act=2012/10/arrete-2012-09-01-460630 words="31 septembre 2012"
theorem cal_b9573b461934a837 : ¬ (0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 9) :=
  fun h => absurd ((calendar 2012 9 31).mpr h) (by decide)
-- key=c2719ed9abf8b5b058c882271396 cc=in act=states/assam/gazette/2017/09/04 words="Tuesday, 6th September, 2017"
theorem wd_e9b869584cfc0215 : ¬ ((0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2017 9) ∧ (byYears (2017-1) + start 2017 9 + 6 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 9 6 1).mpr h) (by decide)
-- key=a93957a1cea705bd5038724097a4 cc=it act=normativa/dpr/1963/447 words="29 febbraio 1962"
theorem cal_62cfa06cf79feaac : ¬ (0 < 1962 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1962 2) :=
  fun h => absurd ((calendar 1962 2 29).mpr h) (by decide)
-- key=37f3e4e0d1b1c41421da8b1e1b6a cc=be act=arrete/mobilite-transports/2020/2020042496 words="29 février 2009"
theorem cal_3ebe909471bb670d : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=40089624046f283c36bdf429ba30 cc=be act=arrete/brussels-capital/2016/2016031724 words="vendredi 3 juillet 2017"
theorem wd_73cba1985838f1a1 : ¬ ((0 < 2017 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2017 7) ∧ (byYears (2017-1) + start 2017 7 + 3 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 7 3 4).mpr h) (by decide)
-- key=0887cdac4c77505a3c0a7acf37fd cc=fr act=textes/arrete/2021/arrete-2021-07-09-779800 words="mardi 3 mars 2022"
theorem wd_d3cf35b681e47a76 : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 3 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 3 3 1).mpr h) (by decide)
-- key=4ee7fe1c36924c147c6de4bd9654 cc=id act=peraturan-pemerintah/1958/028-penetapan-waktu-untuk-pemilihan-anggota-anggota-dewan words="31 Juni 1959"
theorem cal_75edaad1e2e32f44 : ¬ (0 < 1959 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1959 6) :=
  fun h => absurd ((calendar 1959 6 31).mpr h) (by decide)
-- key=8a20cd208cc3f90daa48b3d25449 cc=lr act=regulations/2016/regulation-concernig-reinsurance-arrangements-of-insurance-c words="MONDAY, MARCH 23, 2016"
theorem wd_1a384ac1a8cb8021 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 23 0).mpr h) (by decide)
-- key=f04bc9610bd04da3402560750a80 cc=bj act=decrets/2006/2006-693-chargeant-monsieur-albert-s-houngbo-ministre words="dimanche 18 décembre 2006"
theorem wd_fdf1e7e3e5dd30d2 : ¬ ((0 < 2006 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 12) ∧ (byYears (2006-1) + start 2006 12 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 12 18 6).mpr h) (by decide)
-- key=62638133c687ee4f65f793af2287 cc=fr act=2014/01/arrete-2013-12-20-429507 words="jeudi 20 février 2013"
theorem wd_aef35c4203cee399 : ¬ ((0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2013 2) ∧ (byYears (2013-1) + start 2013 2 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2013 2 20 3).mpr h) (by decide)
-- key=2e93d12ee8f49dfdc8147d9f4ca3 cc=fr act=2005/12/arrete-2005-12-21-634100 words="vendredi 7 janvier 2006"
theorem wd_e3d5fef3dfe488cd : ¬ ((0 < 2006 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2006 1) ∧ (byYears (2006-1) + start 2006 1 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 1 7 4).mpr h) (by decide)
-- key=1b3ddcb4cbeb302da7144803d6a2 cc=fr act=2006/06/arrete-2006-06-09-788823 words="lundi 12 septembre 2006"
theorem wd_48329b5207e221cf : ¬ ((0 < 2006 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2006 9) ∧ (byYears (2006-1) + start 2006 9 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 9 12 0).mpr h) (by decide)
-- key=dea50698153aef8f011c7d5a200a cc=be act=decret/french-community/1998/1999029351 words="31 novembre 1998"
theorem cal_3785e95c953d2a20 : ¬ (0 < 1998 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1998 11) :=
  fun h => absurd ((calendar 1998 11 31).mpr h) (by decide)
-- key=4a021bdb729d122ce885d47630b9 cc=fr act=1990/10/arrete-1990-09-27-352301 words="mercredi 11 avril 1991"
theorem wd_fb969dbca91ca0ca : ¬ ((0 < 1991 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 1991 4) ∧ (byYears (1991-1) + start 1991 4 + 11 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1991 4 11 2).mpr h) (by decide)
-- key=5f6287de7a3d42777d3d0039c9d3 cc=fr act=2021/05/arrete-2021-05-07-501371 words="lundi 1er juin 2021"
theorem wd_3f86f2f4cf424e15 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 6 1 0).mpr h) (by decide)
-- key=f50491c5e84d8bd54713133268d1 cc=fr act=2002/01/arrete-2001-12-27-769579 words="31 juin 2001"
theorem cal_9b7e3be3902ae07a : ¬ (0 < 2001 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 6) :=
  fun h => absurd ((calendar 2001 6 31).mpr h) (by decide)
-- key=2086143ce8b8de4982a7799e8df0 cc=fr act=2021/12/arrete-2021-12-02-401631 words="samedi 1er mai 2020"
theorem wd_f727f70d60a9d3be : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2020 5 1 5).mpr h) (by decide)
-- key=21cb6a29f05a6c193dc36d0ded95 cc=gb act=acts/nisr/2026/102 words="Saturday 4th July 2024"
theorem wd_7bd1a588e903e19e : ¬ ((0 < 2024 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2024 7) ∧ (byYears (2024-1) + start 2024 7 + 4 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2024 7 4 5).mpr h) (by decide)
-- key=54802ff1e52551d01e70fad19f0f cc=fr act=2013/02/arrete-2012-12-10-016748 words="mercredi 13 juin 2013"
theorem wd_2b4ad0a1383f90b3 : ¬ ((0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2013 6) ∧ (byYears (2013-1) + start 2013 6 + 13 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 6 13 2).mpr h) (by decide)
-- key=63580fddec08c5338143b6737a18 cc=in act=central/gazette/2023/10/26 words="31st April 2021"
theorem cal_d9358e9abca8bacf : ¬ (0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 4) :=
  fun h => absurd ((calendar 2021 4 31).mpr h) (by decide)
-- key=caa9beed438409c8793c81a65360 cc=fr act=2020/06/arrete-2020-06-26-056491 words="31 juin 2021"
theorem cal_8527655256b9c482 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=b91f13a6daefc6490f4e3f69e93b cc=cg act=decrets/2020/2022-370-portant-approbation-du-plan-de-resilience-sur-la words="jeudi 23 mai 2022"
theorem wd_59333c2e070dd21a : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 5 23 3).mpr h) (by decide)
-- key=a92c396d188e4d2480d739da091f cc=fr act=2013/03/arrete-2013-03-12-221975 words="lundi 10 décembre 2013"
theorem wd_f0fba80644d71ec8 : ¬ ((0 < 2013 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2013 12) ∧ (byYears (2013-1) + start 2013 12 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 12 10 0).mpr h) (by decide)
-- key=e1411d4e0f5310d3cda23962c4ac cc=fr act=2011/03/arrete-2011-03-01-679471 words="mercredi 26 avril 2011"
theorem wd_8c65896795389eb0 : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 26 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2011 4 26 2).mpr h) (by decide)
-- key=4311ac70c34b0d115b9d2262fe79 cc=bi act=ordonnances/2014/610/610-588-annulation-des-sanctions-prevues-par-l-ordonnance words="mercredi 12 mars 2013"
theorem wd_44c8e4708b526676 : ¬ ((0 < 2013 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2013 3) ∧ (byYears (2013-1) + start 2013 3 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 3 12 2).mpr h) (by decide)
-- key=e199b569a6aa21d61dc5f12403b7 cc=in act=acts/act/2024/2024-08-06-source-686e259748c6681b8a-p2-3 words="Wednesday, August 6, 2024"
theorem wd_5ef57c8b32d9f419 : ¬ ((0 < 2024 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2024 8) ∧ (byYears (2024-1) + start 2024 8 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 8 6 2).mpr h) (by decide)
-- key=835b09a4675df46eac9c6cb1dbf8 cc=fr act=2007/07/arrete-2007-07-10-425939 words="samedi 14 juillet 2006"
theorem wd_7d0a3a3cd133c6f8 : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2006 7 14 5).mpr h) (by decide)
-- key=5b4147ea0a0e4a73042c1454eddf cc=be act=arrete/brussels-capital/1997/1997031453 words="29 février 1997"
theorem cal_1d473bf33fe3f4ec : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=a794a2f9d135ed63e1104f0040f2 cc=be act=arrete/region-wallonne/2004/2004201351 words="31 septembre 2004"
theorem cal_e45e0a1323fac2ed : ¬ (0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 9) :=
  fun h => absurd ((calendar 2004 9 31).mpr h) (by decide)
-- key=a595f8bc35ac2ab587a4de7b7a32 cc=tz act=subsidiary/2020/orders/0288-the-namtumbo-water-supply-and-sanitation-authority words="31st April, 2020"
theorem cal_9006e2a0324cb681 : ¬ (0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 4) :=
  fun h => absurd ((calendar 2020 4 31).mpr h) (by decide)
-- key=acb2e370cb820eef733144bf4434 cc=lu act=acts/rmin/1994/1994-07-20-n1 words="lundi 23 avril 1995"
theorem wd_18d6e9df7761873b : ¬ ((0 < 1995 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1995 4) ∧ (byYears (1995-1) + start 1995 4 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1995 4 23 0).mpr h) (by decide)
-- key=af3a35e2ff7a17d95d9537ecbe69 cc=fr act=2020/11/arrete-2020-11-06-539913 words="31 septembre 2020"
theorem cal_dd0c78e9e33288e6 : ¬ (0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 9) :=
  fun h => absurd ((calendar 2020 9 31).mpr h) (by decide)
-- key=8efae622b1bd9e7a9561b27d7abd cc=fr act=2017/11/arrete-2017-11-06-062650 words="jeudi 15 juillet 2018"
theorem wd_405f601649120493 : ¬ ((0 < 2018 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2018 7) ∧ (byYears (2018-1) + start 2018 7 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 7 15 3).mpr h) (by decide)
-- key=d76d36eeddb5cba4bb1bd6de62f8 cc=ga act=decrets/2010/07/0474-pr-completant-le-decret-n-0256-pr-du-25-juin-2010 words="mercredi 20 juillet 2010"
theorem wd_84630db69cfbdfd5 : ¬ ((0 < 2010 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2010 7) ∧ (byYears (2010-1) + start 2010 7 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 7 20 2).mpr h) (by decide)
-- key=8781adde63390a2da7fd089173a5 cc=fr act=2016/03/arrete-2016-03-08-182572 words="mardi 28 avril 2016"
theorem wd_1ecd52755bd24b35 : ¬ ((0 < 2016 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2016 4) ∧ (byYears (2016-1) + start 2016 4 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2016 4 28 1).mpr h) (by decide)
-- key=e1f2ff4e16e7a7ac5b603ff8e11f cc=bi act=ordonnances/2012/610/610-1951-revision-du-calendrier-academique-2011-2012-de words="Lundi 18 décembre 2012"
theorem wd_81fd57f1e06c85c7 : ¬ ((0 < 2012 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2012 12) ∧ (byYears (2012-1) + start 2012 12 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 12 18 0).mpr h) (by decide)
-- key=2fbd1ff95d02132e51b2d020b024 cc=zw act=subsidiary/2024/050-collective-bargaining-agreement-food-and-allied-industries-b words="31st June, 2023"
theorem cal_4740331f39b0de71 : ¬ (0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 6) :=
  fun h => absurd ((calendar 2023 6 31).mpr h) (by decide)
-- key=de4ad2792d6362b6bb62671db1fb cc=fr act=2003/03/deliberation-2003-03-23-601466 words="mercredi 30 novembre 2002"
theorem wd_a37255bcda00cef5 : ¬ ((0 < 2002 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2002 11) ∧ (byYears (2002-1) + start 2002 11 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2002 11 30 2).mpr h) (by decide)
-- key=86e2ba293283d36cd68fc2633b0e cc=fr act=2015/02/arrete-2015-02-18-262219 words="mardi 2 avril 2015"
theorem wd_bbe8bacca68df7b6 : ¬ ((0 < 2015 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2015 4) ∧ (byYears (2015-1) + start 2015 4 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 4 2 1).mpr h) (by decide)
-- key=8a0fe0dc3cf7724bc6057e4aaba1 cc=lr act=regulations/2010/regulations-relating-to-fisheries-fishing-and-related-activi words="MONDAY, NOVEMBER 24, 2010"
theorem wd_5cda748b681cc87e : ¬ ((0 < 2010 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2010 11) ∧ (byYears (2010-1) + start 2010 11 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 11 24 0).mpr h) (by decide)
-- key=03f25c0310656ca8abcd9ad36930 cc=tg act=decisions/1938/554-fixant-la-valeur-des-index-entrant-dans-la-formule-de-reajus words="31 juin 1938"
theorem cal_dddba207817528cc : ¬ (0 < 1938 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1938 6) :=
  fun h => absurd ((calendar 1938 6 31).mpr h) (by decide)
-- key=38f438c18ea034c5226931336b61 cc=fr act=2004/08/arrete-2004-07-16-235460 words="30 février 1976"
theorem cal_09a4d4d4712bd714 : ¬ (0 < 1976 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1976 2) :=
  fun h => absurd ((calendar 1976 2 30).mpr h) (by decide)
-- key=dd52c7be2824517e078ed4a5d073 cc=fr act=2022/08/arrete-2022-07-28-160794 words="lundi 16 février 2023"
theorem wd_7f20caf143f7d914 : ¬ ((0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2023 2) ∧ (byYears (2023-1) + start 2023 2 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 2 16 0).mpr h) (by decide)
-- key=5031a3091e6a9b7dfab83bba5f01 cc=ga act=decrets/1997/01/75-pr-midsm-portant-convocation-du-college-electoral-pour-le words="dimanche 19 janvier 1996"
theorem wd_43714fa36d403eb6 : ¬ ((0 < 1996 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1996 1) ∧ (byYears (1996-1) + start 1996 1 + 19 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1996 1 19 6).mpr h) (by decide)
-- key=612e911a934ab26da9ea8d5d8e98 cc=fr act=2025/02/arrete-2025-01-30-132616 words="31 novembre 2025"
theorem cal_43ab050e574ba351 : ¬ (0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 11) :=
  fun h => absurd ((calendar 2025 11 31).mpr h) (by decide)
-- key=a22df98397976d8573a6aed9567c cc=fr act=textes/arrete/2026/arrete-2026-08-24-756105 words="jeudi 3 novembre 2026"
theorem wd_851f97b47fb67b0f : ¬ ((0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 11) ∧ (byYears (2026-1) + start 2026 11 + 3 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 11 3 3).mpr h) (by decide)
-- key=20d5d1a0bcef6aaae9dbf780340d cc=fr act=2022/02/arrete-2022-02-18-244888 words="lundi 18 octobre 2022"
theorem wd_fa160632d4728d76 : ¬ ((0 < 2022 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2022 10) ∧ (byYears (2022-1) + start 2022 10 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 10 18 0).mpr h) (by decide)
-- key=da5a67a67970611469560613bcb6 cc=fr act=2011/01/arrete-2011-01-05-448495 words="mardi 21 avril 2011"
theorem wd_68115c5b43dc92f6 : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 4 21 1).mpr h) (by decide)
-- key=a940d039a24b1215612185b23469 cc=ro act=norma/guvern/1995/749 words="31 aprilie 1996"
theorem cal_fc286067b01adb4d : ¬ (0 < 1996 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1996 4) :=
  fun h => absurd ((calendar 1996 4 31).mpr h) (by decide)
-- key=3d49b22aebfc83daf78dfcbec723 cc=fr act=2019/05/arrete-2019-05-07-456537 words="lundi 14 mai 2019"
theorem wd_20bf9f9132126490 : ¬ ((0 < 2019 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 5) ∧ (byYears (2019-1) + start 2019 5 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 5 14 0).mpr h) (by decide)
-- key=15f5b7b8c80fc5b1de54314123fd cc=fr act=2021/02/arrete-2021-02-19-179011 words="31 novembre 2021"
theorem cal_9203a85abbca3d99 : ¬ (0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 11) :=
  fun h => absurd ((calendar 2021 11 31).mpr h) (by decide)
-- key=8e739f52f7a01c4a2e5f8a88acc4 cc=be act=arrete/brussels-capital/2013/2013031844 words="vendredi 31 août 2015"
theorem wd_e82b5b905f4b222d : ¬ ((0 < 2015 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 8) ∧ (byYears (2015-1) + start 2015 8 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 8 31 4).mpr h) (by decide)
-- key=793675d88d0968f5fbee5c3f6107 cc=tg act=decisions/2025/123-25-anac-dg-portant-amendement-du-reglement-aeronautique-national-togola words="31 juin 2015"
theorem cal_da46a677214d316f : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=1c74dd288c73526bfc34072fc472 cc=be act=arrete/brussels-capital/2001/2001031351 words="lundi 12 avril 2002"
theorem wd_4b4719ed725d9e71 : ¬ ((0 < 2002 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2002 4) ∧ (byYears (2002-1) + start 2002 4 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 4 12 0).mpr h) (by decide)
-- key=a79f00066635beb132f07351633e cc=br act=acts/resolucao/1997/014 words="31 de novembro de 2017"
theorem cal_2c9c317e7b9289ce : ¬ (0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 11) :=
  fun h => absurd ((calendar 2017 11 31).mpr h) (by decide)
-- key=e10ee85beb3c19e32e704ae51e60 cc=br act=acts/decreto/2019/4535 words="31 de abril de 2014"
theorem cal_fd9b3ba8cf3812e2 : ¬ (0 < 2014 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 4) :=
  fun h => absurd ((calendar 2014 4 31).mpr h) (by decide)
-- key=e899ae26513371ce4c8907fdef1d cc=ga act=arretes/1991/11/4352-pr-portant-ouverture-d-un-concours-pour-le words="vendredi 25 novembre 1991"
theorem wd_77b8bd2686a32f65 : ¬ ((0 < 1991 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1991 11) ∧ (byYears (1991-1) + start 1991 11 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1991 11 25 4).mpr h) (by decide)
-- key=382c20117d1b6e84da9f9f8256c5 cc=fr act=2022/10/arrete-2022-10-06-432215 words="jeudi 31 mars 2023"
theorem wd_3cac54a2f22d1fca : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 3 31 3).mpr h) (by decide)
-- key=6eb8ba203abbb3bbda16bc33a615 cc=fr act=2012/12/arrete-2012-12-21-835957 words="Lundi 7 mai 2013"
theorem wd_454f911094a3ade2 : ¬ ((0 < 2013 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2013 5) ∧ (byYears (2013-1) + start 2013 5 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 5 7 0).mpr h) (by decide)
-- key=a5235fafdb4bfd0e15952b61d270 cc=ca act=acts/regulation/2017/ns-reg-114-2017-24cbad2e words="Wednesday, December 14, 2017"
theorem wd_5ff94d1cc730db7d : ¬ ((0 < 2017 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2017 12) ∧ (byYears (2017-1) + start 2017 12 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 12 14 2).mpr h) (by decide)
-- key=b02cb6e5614bf4ea7c54cf6cbc60 cc=tg act=arretes/1963/16-mf-portant-prorogation-des-credits-exercice-1962 words="31 juin 1963"
theorem cal_a8d497e21ca1a5b0 : ¬ (0 < 1963 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1963 6) :=
  fun h => absurd ((calendar 1963 6 31).mpr h) (by decide)
-- key=58dd052e10675d2e24550a52e455 cc=tg act=decisions/2025/125-25-anac-dg-portant-amendement-du-reglement-aeronautique-national-togola words="31 juin 2015"
theorem cal_7148921a9f7d16ae : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=3f33aa42decd784ebc71bab65283 cc=ar act=ordenanza/2024/7973 words="31 de junio de 2024"
theorem cal_4001d966fc48714d : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=1a597018811b9a86a4d5538a3ac0 cc=it act=normativa/dpr/1951/1626 words="31 giugno 1951"
theorem cal_b6c702f470825550 : ¬ (0 < 1951 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1951 6) :=
  fun h => absurd ((calendar 1951 6 31).mpr h) (by decide)
-- key=58c9d9a445690a0a288897d99b71 cc=be act=arrete/interieur/1999/1999000280 words="mardi 13 avril 1994"
theorem wd_a974763fe982319b : ¬ ((0 < 1994 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 1994 4) ∧ (byYears (1994-1) + start 1994 4 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1994 4 13 1).mpr h) (by decide)
-- key=021d61bc56b4a4cc6794eba70e78 cc=fr act=2026/01/arrete-2026-01-02-346095 words="vendredi 25 avril 2026"
theorem wd_ce4c602e86d76acb : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 25 4).mpr h) (by decide)
-- key=025537e225c345911b46af6e4282 cc=bz act=si/2021/21 words="31 February 2021"
theorem cal_2b2f25b9df9046e3 : ¬ (0 < 2021 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 2) :=
  fun h => absurd ((calendar 2021 2 31).mpr h) (by decide)
-- key=0d4cbc08d0ea1537dca85b5b0a21 cc=mc act=arretes-ministeriels/2026/2026-406-portant-reglementation-de-la-circulation-des words="samedi 28 août 2026"
theorem wd_f2c14c2a8d2e05c8 : ¬ ((0 < 2026 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2026 8) ∧ (byYears (2026-1) + start 2026 8 + 28 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 8 28 5).mpr h) (by decide)
-- key=c64665ed730f11abbb87e2246e25 cc=ga act=decrets/1992/12/2139-pr-portant-ouverture-et-cloture-d-une-session words="vendredi 19 décembre 1992"
theorem wd_c5425cd468e94fbd : ¬ ((0 < 1992 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1992 12) ∧ (byYears (1992-1) + start 1992 12 + 19 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1992 12 19 4).mpr h) (by decide)
-- key=112f3930188691d547c493dc1e71 cc=fr act=2015/12/arrete-2015-10-06-629776 words="31 juin 2014"
theorem cal_84898e7fdf8ead03 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=dffae0946fd2b01eee708ceba149 cc=pt act=acts/municipio-lajes-das-flores/2025/regulamento-773-2025 words="29 de fevereiro de 2009"
theorem cal_732c1896db16f59c : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=b758f278243761b6416ccba58c3e cc=ga act=decrets/2018/07/000168-ter-pr-misddl-du-04-07-2018-portant-ouverture-de-la words="mercredi 24 juillet 2018"
theorem wd_cd7b55e5fd0fa9a3 : ¬ ((0 < 2018 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2018 7) ∧ (byYears (2018-1) + start 2018 7 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2018 7 24 2).mpr h) (by decide)
-- key=a63e08db0b398d995d7ba60d72de cc=it act=acts/legge-regionale/1992/14 words="31 giugno 1992"
theorem cal_3d328510b0cc77b3 : ¬ (0 < 1992 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 6) :=
  fun h => absurd ((calendar 1992 6 31).mpr h) (by decide)
-- key=4fceb42e2f43af868f67ba87cf15 cc=mg act=arretes/2009/49084-2009-portant-ouverture-et-organisation-du-concours-d words="Samedi 05 décembre 2008"
theorem wd_a498b3b85446f156 : ¬ ((0 < 2008 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2008 12) ∧ (byYears (2008-1) + start 2008 12 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2008 12 5 5).mpr h) (by decide)
-- key=1bedbfba5b808c3ceaaf4c1f1678 cc=be act=arrete/french-community/2006/2006203371 words="lundi 13 avril 2007"
theorem wd_fe669f41b72dbb9c : ¬ ((0 < 2007 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2007 4) ∧ (byYears (2007-1) + start 2007 4 + 13 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 4 13 0).mpr h) (by decide)
-- key=9846cfd0367150d68aa52670a626 cc=fr act=2009/08/arrete-2009-07-30-963548 words="jeudi 7 octobre 2009"
theorem wd_ae7154aa7a72fc82 : ¬ ((0 < 2009 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2009 10) ∧ (byYears (2009-1) + start 2009 10 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2009 10 7 3).mpr h) (by decide)
-- key=758376a015728b53047d60de1ff6 cc=bi act=ordonnances/2021/530/530-658-retrait-d-agrement-d-une-societe-privee-de words="30 février 2015"
theorem cal_f9da9812d6a8a37c : ¬ (0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2015 2) :=
  fun h => absurd ((calendar 2015 2 30).mpr h) (by decide)
-- key=545e4eac175eb066495cce7263f2 cc=tg act=decisions/1964/1-d-mer-ag-fixant-pour-l-exercice-1965-les-dates-de-concours-agricole-d words="lundi 15 janvier 1964"
theorem wd_b61f71b5da3e8de6 : ¬ ((0 < 1964 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1964 1) ∧ (byYears (1964-1) + start 1964 1 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1964 1 15 0).mpr h) (by decide)
-- key=16cff5066d6013fad7538abb1524 cc=be act=arrete/securite-sociale/2022/2022033605 words="31 juin 2023"
theorem cal_348a3d4e4967ec30 : ¬ (0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 6) :=
  fun h => absurd ((calendar 2023 6 31).mpr h) (by decide)
-- key=0e0a206108880561ba8a487ec8ab cc=ml act=arretes/2018/2018-2540-mspc-sg-portant-creation-de-postes-de-secours-routiers words="jeudi 07 Septembre 2018"
theorem wd_4bd8ca0f9f68734a : ¬ ((0 < 2018 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2018 9) ∧ (byYears (2018-1) + start 2018 9 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 9 7 3).mpr h) (by decide)
-- key=1a3f09b583aa9cf8c4301e94855c cc=it act=normativa/dpr/1988/177 words="29 febbraio 1979"
theorem cal_79488dc533192da2 : ¬ (0 < 1979 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1979 2) :=
  fun h => absurd ((calendar 1979 2 29).mpr h) (by decide)
-- key=421c47ff1b26ef2eb22ffd5a1ed7 cc=bj act=decrets/2014/2014-793-portant-attribution-d-un-permis-d-exploration-sur words="vendredi 24 aoÛt 2013"
theorem wd_135d10078acdb1fc : ¬ ((0 < 2013 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2013 8) ∧ (byYears (2013-1) + start 2013 8 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 8 24 4).mpr h) (by decide)
-- key=35346b3ee1943c139f183c777459 cc=mg act=decrets/1997/97-231-fixant-les-attributions-du-ministre-de-la words="29 Février 1997"
theorem cal_13b2db1f0a7c0352 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=88fb303eb59e4897876d3c190947 cc=im act=statutory-documents/2007/sd-0203-borough-of-douglas-ridgeway-street-disc-zone-temporary-am words="Monday 3 March 2007"
theorem wd_3bdaf066591e8b20 : ¬ ((0 < 2007 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2007 3) ∧ (byYears (2007-1) + start 2007 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 3 3 0).mpr h) (by decide)
-- key=c9e78a42f1f5d872c4b952cb6aef cc=gb act=acts/wsi/2021/399 words="31 April 2021"
theorem cal_4ca74090865ff160 : ¬ (0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 4) :=
  fun h => absurd ((calendar 2021 4 31).mpr h) (by decide)
-- key=ce586313c36a1fb2aea49cc3c756 cc=dj act=arretes/1974/15-25-sg-iam-autorisation-de-loterie-au-profit-de-la-croix-ro words="samedi 17 mai 1974"
theorem wd_3f81b6f58f2a9be7 : ¬ ((0 < 1974 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 1974 5) ∧ (byYears (1974-1) + start 1974 5 + 17 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1974 5 17 5).mpr h) (by decide)
-- key=4a8bb0057dc02dd54af51aa678d3 cc=bj act=decrets/2006/2006-306-chargeant-monsieur-emmanuel-tiando-ministre-du words="vendredi 05 juillet 2006"
theorem wd_97181097fa2c0609 : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 7 5 4).mpr h) (by decide)
-- key=1a3dee78a9046d499f1be7db8abb cc=fr act=2006/10/arrete-2006-09-26-241106 words="lundi 12 octobre 2006"
theorem wd_9f657d738d3d278f : ¬ ((0 < 2006 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2006 10) ∧ (byYears (2006-1) + start 2006 10 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 10 12 0).mpr h) (by decide)
-- key=11aceda61ecb656ba618e3ff5bf0 cc=it act=acts/legge-provinciale/2000/13 words="29 febbraio 1993"
theorem cal_91c478c540221b84 : ¬ (0 < 1993 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1993 2) :=
  fun h => absurd ((calendar 1993 2 29).mpr h) (by decide)
-- key=b124f197556d7e34a8b35533fc46 cc=be act=autre/region-wallonne/2005/2005203375 words="jeudi 30 juin 2006"
theorem wd_99cc9c8b8ff563aa : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 6 30 3).mpr h) (by decide)
-- key=009802fea3c61e099e6025a67618 cc=fr act=textes/decret/1985/decret-85-1018 words="31 juin 1959"
theorem cal_2b7794ad7a0ef1e8 : ¬ (0 < 1959 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1959 6) :=
  fun h => absurd ((calendar 1959 6 31).mpr h) (by decide)
-- key=f308a6b1464e42f22079a4ac1468 cc=fr act=2021/04/arrete-2021-03-26-360147 words="lundi 1er mai 2021"
theorem wd_7fd9d3bc54e6a656 : ¬ ((0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2021 5) ∧ (byYears (2021-1) + start 2021 5 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 5 1 0).mpr h) (by decide)
-- key=226468b07bcc571a4562bf757ccd cc=fr act=2005/06/decret-2005-06-17-630303 words="29 février 1998"
theorem cal_5bbcfc23ffc3ab7f : ¬ (0 < 1998 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1998 2) :=
  fun h => absurd ((calendar 1998 2 29).mpr h) (by decide)
-- key=59cbf292cd463dbd2531c8982b25 cc=fr act=2012/07/arrete-2012-06-27-166770 words="jeudi 7 novembre 2012"
theorem wd_752f7919c2de237e : ¬ ((0 < 2012 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2012 11) ∧ (byYears (2012-1) + start 2012 11 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 11 7 3).mpr h) (by decide)
-- key=b1fd84111e2848d00019cbd6d8d0 cc=fr act=textes/arrete/2022/arrete-2022-02-08-071960 words="vendredi 5 mars 2022"
theorem wd_94afc3b9310f0d69 : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 3 5 4).mpr h) (by decide)
-- key=00d8aa07b1a20c3499374c6d892d cc=fr act=2022/06/arrete-2022-06-14-924924 words="jeudi 17 juin 2022"
theorem wd_ef46d68137d4803f : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 6 17 3).mpr h) (by decide)
-- key=b3b0d77f961a6dfc281685b759d2 cc=mg act=arretes/2006/18410-2006-portant-ouverture-d-n-concours-professionnel-et-d words="vendredi 04 Janvier 2007"
theorem wd_47f21fdaec79108a : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 1 4 4).mpr h) (by decide)
-- key=5b2e2a98cb4d55d218a8cdb812af cc=be act=arrete/french-community/2001/2001029571 words="31 septembre 2003"
theorem cal_15dace4442619121 : ¬ (0 < 2003 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 9) :=
  fun h => absurd ((calendar 2003 9 31).mpr h) (by decide)
-- key=f5cfcda7f7126b6b801e79e9b12a cc=fr act=2025/09/arrete-2025-09-08-250239 words="samedi 5 décembre 2025"
theorem wd_be8db773f19b1f22 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 12 5 5).mpr h) (by decide)
-- key=53d647166abedc95b29a65d17c91 cc=tg act=arretes/1969/48-pr-mdn-portant-creation-des-brigades-de-gendarmerie-nationale words="31 avril 1967"
theorem cal_67684ac332d1f406 : ¬ (0 < 1967 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1967 4) :=
  fun h => absurd ((calendar 1967 4 31).mpr h) (by decide)
-- key=294b6c35fb6bea00aec077b7fac3 cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 10 mars 2021"
theorem wd_72c53652d7fc3594 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 10 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 3 10 3).mpr h) (by decide)
-- key=1c4ed18049253dda4e11259f2b30 cc=mg act=arretes/2006/18410-2006-portant-ouverture-d-n-concours-professionnel-et-d words="Samedi 05 Janvier 2007"
theorem wd_6084daa56feeb379 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2007 1 5 5).mpr h) (by decide)
-- key=e8abe8f231ef5259c9faf3d3d8be cc=no act=for-2012-04-30-375 words="31. november 2012"
theorem cal_2f948f62260f87f5 : ¬ (0 < 2012 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 11) :=
  fun h => absurd ((calendar 2012 11 31).mpr h) (by decide)
-- key=7f9fb2502a4f3e672d941918e069 cc=fr act=1998/01/arrete-1997-12-15-738174 words="jeudi 5 mars 1997"
theorem wd_3c7caf0892c599a1 : ¬ ((0 < 1997 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1997 3) ∧ (byYears (1997-1) + start 1997 3 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 3 5 3).mpr h) (by decide)
-- key=f91f5a45f1a82b5aea68198972a0 cc=fr act=2004/11/arrete-2004-10-26-445619 words="mardi 2 février 2005"
theorem wd_588971908108d5d5 : ¬ ((0 < 2005 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2005 2) ∧ (byYears (2005-1) + start 2005 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2005 2 2 1).mpr h) (by decide)
-- key=52d4d603409a2442075fbf160e46 cc=fr act=2019/09/arrete-2019-09-18-130935 words="lundi 4 juin 2020"
theorem wd_015ce17dbd121a10 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 6 4 0).mpr h) (by decide)
-- key=e60bf04fa32c6cce5b0988003212 cc=fr act=2014/11/arrete-2014-11-12-762734 words="mercredi 25 février 2014"
theorem wd_5762ce7962190ce2 : ¬ ((0 < 2014 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2014 2) ∧ (byYears (2014-1) + start 2014 2 + 25 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 2 25 2).mpr h) (by decide)
-- key=f8387fa1fad52372e9ce4f00045f cc=sn act=arretes/2006/arrete-ministeriel-6751-2006-10-05 words="31 juin 2001"
theorem cal_92dfbdb929e8a337 : ¬ (0 < 2001 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 6) :=
  fun h => absurd ((calendar 2001 6 31).mpr h) (by decide)
-- key=ec1ab200859d6e8d5b422f90eac6 cc=be act=arrete/autorite-flamande/2019/2019015907 words="lundi 21 janvier 2020"
theorem wd_b17f2d7cdf863096 : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 1 21 0).mpr h) (by decide)
-- key=2b7ca0d8ee88483b0ea9efbcba98 cc=br act=acts/lei/1953/721 words="31 de setembro de 1951"
theorem cal_2fdcba05b6b9be3c : ¬ (0 < 1951 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1951 9) :=
  fun h => absurd ((calendar 1951 9 31).mpr h) (by decide)
-- key=16db14ceafd82f15c220ceb83501 cc=fr act=2010/02/arrete-2010-01-28-801701 words="mardi 22 mars 2010"
theorem wd_1a30c8641121e30e : ¬ ((0 < 2010 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2010 3) ∧ (byYears (2010-1) + start 2010 3 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 3 22 1).mpr h) (by decide)
-- key=ac95f1df54c1f03d3aaf75574a31 cc=fr act=2024/01/arrete-2024-01-08-911101 words="lundi 2 avril 2024"
theorem wd_34d376d1a6023de1 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 4 2 0).mpr h) (by decide)
-- key=d8467a56efecf4f435f31159d7f6 cc=fr act=1991/10/arrete-1991-09-19-345303 words="lundi 19 novembre 1991"
theorem wd_2b06ef7bbf47b9f4 : ¬ ((0 < 1991 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1991 11) ∧ (byYears (1991-1) + start 1991 11 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1991 11 19 0).mpr h) (by decide)
-- key=22558029645f214f12bd9e0a1f53 cc=fr act=textes/arrete/2026/arrete-2026-06-04-211449 words="vendredi 20 juillet 2026"
theorem wd_fc4928ae2b60252c : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 7 20 4).mpr h) (by decide)
-- key=1ef86de0eaa27c4cf662ed682789 cc=fr act=2013/01/arrete-2013-01-11-954705 words="31 septembre 2013"
theorem cal_0b727c4de1a7127d : ¬ (0 < 2013 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 9) :=
  fun h => absurd ((calendar 2013 9 31).mpr h) (by decide)
-- key=63c421b66e85ea9e72ad7605fdf6 cc=fr act=2002/12/arrete-2002-11-27-416523 words="mardi 7 juillet 2003"
theorem wd_8f0950b6c795cc80 : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 7 7 1).mpr h) (by decide)
-- key=5f9833cb1d725703670b77f33b51 cc=fr act=2004/07/arrete-2004-07-09-441441 words="samedi 17 juillet 2003"
theorem wd_08346f8ddc7bbb4c : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 17 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2003 7 17 5).mpr h) (by decide)
-- key=26258fc1eb65845b2298b6abea5a cc=fr act=2017/01/arrete-2016-12-22-825724 words="jeudi 19 avril 2017"
theorem wd_e0d71b6daf0adb88 : ¬ ((0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2017 4) ∧ (byYears (2017-1) + start 2017 4 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 4 19 3).mpr h) (by decide)
-- key=18e0b86bb36a807b724988c523fa cc=fr act=2013/12/arrete-2013-12-17-379347 words="jeudi 27 mars 2013"
theorem wd_6b79cb9db2674fb8 : ¬ ((0 < 2013 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2013 3) ∧ (byYears (2013-1) + start 2013 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2013 3 27 3).mpr h) (by decide)
-- key=314f42be2bd9144facb7627dfe21 cc=mg act=arretes/2007/7996-2007-portant-ouverture-et-organisation-du-concours-d words="lundi 17 mai 2007"
theorem wd_e0b186afe10292d4 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 5 17 0).mpr h) (by decide)
-- key=1237a68d933788d7927c98af0537 cc=fr act=2009/03/arrete-2009-02-05-337608 words="lundi 4 mai 2008"
theorem wd_831967062c69c550 : ¬ ((0 < 2008 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2008 5) ∧ (byYears (2008-1) + start 2008 5 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 5 4 0).mpr h) (by decide)
-- key=e8b9a6cd73aa341b8420a6cdb197 cc=fr act=textes/arrete/2025/arrete-2025-10-22-422875 words="vendredi 29 avril 2026"
theorem wd_41ffc88d01cf4404 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 29 4).mpr h) (by decide)
-- key=2cb618cfab02fbcf01659dc16f80 cc=fr act=1996/01/arrete-1996-01-09-190930 words="mardi 22 mai 1996"
theorem wd_fee3a84cd25257f9 : ¬ ((0 < 1996 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1996 5) ∧ (byYears (1996-1) + start 1996 5 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1996 5 22 1).mpr h) (by decide)
-- key=d15b7b078fb3c2b960d38d5efd28 cc=fr act=2019/01/arrete-2019-01-18-052360 words="31 juin 2019"
theorem cal_ad77f1121bc9cf8f : ¬ (0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 6) :=
  fun h => absurd ((calendar 2019 6 31).mpr h) (by decide)
-- key=3d87d2825e79938e33ef4bc32ae4 cc=mg act=decrets/2013/2013-155-fixant-les-conditions-d-application-de-la-loi words="jeudi 05 avril 2013"
theorem wd_dc33cd1abf89de12 : ¬ ((0 < 2013 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2013 4) ∧ (byYears (2013-1) + start 2013 4 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2013 4 5 3).mpr h) (by decide)
-- key=a52e23bf93684bb96fce3f240a88 cc=br act=acts/decreto/2025/58024 words="31 de setembro de 2024"
theorem cal_46fc65b1d251ca74 : ¬ (0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 9) :=
  fun h => absurd ((calendar 2024 9 31).mpr h) (by decide)
-- key=e4b5e336d10ce0e5b415dd789617 cc=it act=normativa/dpr/1949/688 words="31 febbraio 1895"
theorem cal_cef31eeb75f5389d : ¬ (0 < 1895 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1895 2) :=
  fun h => absurd ((calendar 1895 2 31).mpr h) (by decide)
-- key=098cffb1603ade427bbca5063c87 cc=fr act=2019/06/arrete-2019-06-03-566630 words="mercredi 1er juillet 2019"
theorem wd_b7669a9aa799668e : ¬ ((0 < 2019 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2019 7) ∧ (byYears (2019-1) + start 2019 7 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2019 7 1 2).mpr h) (by decide)
-- key=ab394f8e84f8889941df1d14acde cc=tg act=arretes/1927/567-organisant-le-cadre-du-personnel-des-conducteurs-des-travaux words="29 février 1909"
theorem cal_d6e32adca89e15fb : ¬ (0 < 1909 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1909 2) :=
  fun h => absurd ((calendar 1909 2 29).mpr h) (by decide)
-- key=eb26e2508c888da5a52e1109aa19 cc=ro act=ordin/transporturi/2012/1359 words="31 iunie 1999"
theorem cal_f1f06aa2a0d667c0 : ¬ (0 < 1999 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 6) :=
  fun h => absurd ((calendar 1999 6 31).mpr h) (by decide)
-- key=38a06cd82394fc524b6ed08e9515 cc=fr act=2016/01/arrete-2015-12-08-886099 words="mercredi 29 septembre 2016"
theorem wd_37664fc06c606feb : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 29 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 9 29 2).mpr h) (by decide)
-- key=4ce84f7c259273068dd6aab6b5d2 cc=ht act=lois/1954/06-17-toute-personne-sans-avoir-reuni-conditions words="lundi 16 Octobre 1952"
theorem wd_b606fd3931d9ad27 : ¬ ((0 < 1952 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 1952 10) ∧ (byYears (1952-1) + start 1952 10 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1952 10 16 0).mpr h) (by decide)
-- key=8a43c7f049c0426ec17aeb920cd0 cc=fr act=2020/12/arrete-2020-11-23-580422 words="lundi 1er juin 2021"
theorem wd_978e93240de4334f : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 6 1 0).mpr h) (by decide)
-- key=209f3653c84225278b86e8121954 cc=be act=arrete/french-community/2002/2002029545 words="lundi 23 février 2003"
theorem wd_dd4e404898b8deb5 : ¬ ((0 < 2003 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2003 2) ∧ (byYears (2003-1) + start 2003 2 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 2 23 0).mpr h) (by decide)
-- key=c78d877357335fc5ce2d0ce56642 cc=mg act=arretes/2018/25702-2018-portant-ouverture-et-organisation-du-concours-d words="lundi 16 novembre 2018"
theorem wd_3d9bc9956b1652f8 : ¬ ((0 < 2018 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2018 11) ∧ (byYears (2018-1) + start 2018 11 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 11 16 0).mpr h) (by decide)
-- key=9c4df3b42656ff4a1a3f5199ba00 cc=it act=normativa/dpr/1950/703 words="31 aprile 1950"
theorem cal_05cc08f8c7e768ad : ¬ (0 < 1950 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1950 4) :=
  fun h => absurd ((calendar 1950 4 31).mpr h) (by decide)
-- key=0ff148c4df8b437385c4cb919ff0 cc=fr act=2021/01/arrete-2021-01-14-046342 words="jeudi 2 septembre 2022"
theorem wd_a72e73bc8db6ecb8 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 2 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 2 3).mpr h) (by decide)
-- key=cf72b6912f438d19106fa06e6127 cc=fr act=2020/05/arrete-2020-05-02-842208 words="dimanche 30 mai 2020"
theorem wd_3219b3b540d7b882 : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2020 5 30 6).mpr h) (by decide)
-- key=70cb768ff2cc62e01b8d3decfd4d cc=fr act=2001/10/arrete-2001-10-22-591355 words="vendredi 22 novembre 2001"
theorem wd_d4f62290682b3d8e : ¬ ((0 < 2001 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2001 11) ∧ (byYears (2001-1) + start 2001 11 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2001 11 22 4).mpr h) (by decide)
-- key=319faf8945341a66f8855c59e63d cc=be act=arrete/wallonia-service/2009/2009200253 words="31 avril 2009"
theorem cal_bd71cfec50635e30 : ¬ (0 < 2009 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 4) :=
  fun h => absurd ((calendar 2009 4 31).mpr h) (by decide)
-- key=fdd953c63bf0fe01d1cd7f8cb770 cc=fr act=textes/arrete/2025/arrete-2025-08-28-171768 words="vendredi 7 février 2026"
theorem wd_f0df3ba6a02b10bd : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 2 7 4).mpr h) (by decide)
-- key=49d2df7c34f104f0a0941683eee4 cc=ro act=ordin/finante/1998/1290 words="joi, 9 septembrie 1998"
theorem wd_ca00bbb58cbee28c : ¬ ((0 < 1998 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 1998 9) ∧ (byYears (1998-1) + start 1998 9 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1998 9 9 3).mpr h) (by decide)
-- key=25d80e80c621c7e4e4d6801b7a5f cc=it act=normativa/legge/1961/1500 words="31 novembre 1961"
theorem cal_4921da03dfe85b22 : ¬ (0 < 1961 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1961 11) :=
  fun h => absurd ((calendar 1961 11 31).mpr h) (by decide)
-- key=d325a0676a04032f8e83f3635b73 cc=fr act=2016/10/decret-2016-10-27-317071 words="29 février 2017"
theorem cal_7ebc90904487ea8d : ¬ (0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2017 2) :=
  fun h => absurd ((calendar 2017 2 29).mpr h) (by decide)
-- key=c4d13b98d2c9705f99f852334948 cc=bj act=decrets/2003/2003-338-chargeant-monsieur-gregoire-laourou-ministre-des words="samedi 31 août 2003"
theorem wd_3542a2d9e06c5315 : ¬ ((0 < 2003 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 8) ∧ (byYears (2003-1) + start 2003 8 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2003 8 31 5).mpr h) (by decide)
-- key=d438eee4a2fe89a834df012462ae cc=cr act=municipal/bagaces/2022/reglamento-de-teletrabajo-en-la-municipalidad-de-bagaces words="31 de setiembre del 2008"
theorem cal_c392d54eac96e462 : ¬ (0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 9) :=
  fun h => absurd ((calendar 2008 9 31).mpr h) (by decide)
-- key=d9fe72b1a2a39e37ed0b28c64f19 cc=fr act=2009/08/arrete-2009-07-20-987467 words="Vendredi 4 juillet 2013"
theorem wd_57fdb95e4e7c9828 : ¬ ((0 < 2013 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2013 7) ∧ (byYears (2013-1) + start 2013 7 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 7 4 4).mpr h) (by decide)
-- key=d9c934b6a9f4c3a1d1cbd07e4cae cc=dj act=arretes/1966/1511-23-septembre-1966 words="vendredi 23 septembre 1900"
theorem wd_c9387b49eb60e10b : ¬ ((0 < 1900 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1900 9) ∧ (byYears (1900-1) + start 1900 9 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1900 9 23 4).mpr h) (by decide)
-- key=3b56282c0dea8ba1e16070fd33b5 cc=fr act=2021/10/arrete-2021-10-22-271716 words="mardi 18 mai 2022"
theorem wd_e08ca0366389213b : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 5 18 1).mpr h) (by decide)
-- key=2697d8e8a070f7149d8da8603aa3 cc=fr act=2013/08/arrete-2013-07-23-842795 words="jeudi 14 novembre 2014"
theorem wd_840f3c1e4c93d694 : ¬ ((0 < 2014 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2014 11) ∧ (byYears (2014-1) + start 2014 11 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 11 14 3).mpr h) (by decide)
-- key=3487c56d65a0359b93ac41391c12 cc=fr act=2002/01/arrete-2001-10-22-225672 words="jeudi 15 février 2002"
theorem wd_eba20f7b861c406e : ¬ ((0 < 2002 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2002 2) ∧ (byYears (2002-1) + start 2002 2 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2002 2 15 3).mpr h) (by decide)
-- key=82a82059071aa2037c4f2633b738 cc=tt act=acts/order/1994/17 words="SATURDAY, 6TH FEBRUARY, 1994"
theorem wd_dfb532f64ba6ad9d : ¬ ((0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1994 2) ∧ (byYears (1994-1) + start 1994 2 + 6 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1994 2 6 5).mpr h) (by decide)
-- key=dfba60748df93271c568ba932a38 cc=fr act=2024/09/arrete-2024-09-24-279541 words="vendredi 7 novembre 2024"
theorem wd_862fbb2bc749e7ad : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 11 7 4).mpr h) (by decide)
-- key=1ee2fec2428cc7bd590b12762d5b cc=dj act=arretes/1950/463-date-douverture-de-la-session-ordinaire-du-conse words="vendredi 23 avril 1950"
theorem wd_f735258aa4ce6d7c : ¬ ((0 < 1950 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1950 4) ∧ (byYears (1950-1) + start 1950 4 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1950 4 23 4).mpr h) (by decide)
-- key=02c4cda19be7dc652bfec788ed24 cc=fr act=2002/07/arrete-2002-07-04-779542 words="lundi 3 décembre 2002"
theorem wd_50cd9cbf16986e3c : ¬ ((0 < 2002 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2002 12) ∧ (byYears (2002-1) + start 2002 12 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 12 3 0).mpr h) (by decide)
-- key=6fc7de9a712708732440728a907d cc=fr act=2008/10/arrete-2008-10-03-672631 words="lundi 2 janvier 2009"
theorem wd_4c54cab2c87f845f : ¬ ((0 < 2009 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2009 1) ∧ (byYears (2009-1) + start 2009 1 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 1 2 0).mpr h) (by decide)
-- key=55ec0d88d0abe580863c38d8112e cc=ga act=decrets/2012/06/0257-pr-mecit-reglementant-les-cessions-et-les-locations-des words="29 février 2011"
theorem cal_40f75776067ee611 : ¬ (0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2011 2) :=
  fun h => absurd ((calendar 2011 2 29).mpr h) (by decide)
-- key=be460edf12d467fa7efb38b66c9f cc=fr act=2011/01/arrete-2011-01-17-470801 words="vendredi 4 mars 2010"
theorem wd_09e3a7a44afdda55 : ¬ ((0 < 2010 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2010 3) ∧ (byYears (2010-1) + start 2010 3 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2010 3 4 4).mpr h) (by decide)
-- key=72ea4e18fc423d28e3438644bef5 cc=fr act=textes/arrete/2026/arrete-2026-04-17-926858 words="jeudi 30 novembre 2026"
theorem wd_06c3351627d9d1f9 : ¬ ((0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2026 11) ∧ (byYears (2026-1) + start 2026 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 11 30 3).mpr h) (by decide)
-- key=6df339cb8b1de31ade804bce7276 cc=br act=acts/decreto/2011/37466 words="31 de novembro de 2027"
theorem cal_2cf900722343a9c4 : ¬ (0 < 2027 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2027 11) :=
  fun h => absurd ((calendar 2027 11 31).mpr h) (by decide)
-- key=81432f7ddcfd56cf97d128faaec9 cc=fr act=2004/05/arrete-2004-04-29-614746 words="lundi 9 septembre 2004"
theorem wd_d3e1855435a72b00 : ¬ ((0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2004 9) ∧ (byYears (2004-1) + start 2004 9 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2004 9 9 0).mpr h) (by decide)
-- key=8ff0aa5792a481f008339a10c63e cc=be act=arrete/brussels-capital/1997/1997031534 words="31 septembre 1995"
theorem cal_c8167abc5cb2ce7d : ¬ (0 < 1995 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1995 9) :=
  fun h => absurd ((calendar 1995 9 31).mpr h) (by decide)
-- key=e196d3b96a10ed264dac7240e5b8 cc=mc act=arretes-ministeriels/2025/2025-193-reglementant-la-circulation-des-pietons-le words="lundi 25 mai 2025"
theorem wd_14b33ecea7a1683d : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 5 25 0).mpr h) (by decide)
-- key=6695016fdbdcaf64230d566c5768 cc=fr act=textes/arrete/2025/arrete-2025-02-21-238132 words="vendredi 27 septembre 2025"
theorem wd_f58cc3f8df27bc4e : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 9 27 4).mpr h) (by decide)
-- key=b29064c97b75e2bc1b558c72806f cc=br act=acts/decreto/2008/32669 words="31 de junho de 2032"
theorem cal_83de19376d50ba5f : ¬ (0 < 2032 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2032 6) :=
  fun h => absurd ((calendar 2032 6 31).mpr h) (by decide)
-- key=18309749266b9f2a4d7b7e1278a8 cc=gi act=subsidiary/2020/426-employment-self-isolation-pay-order words="31 September 2021"
theorem cal_d58ca90fcf338a16 : ¬ (0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 9) :=
  fun h => absurd ((calendar 2021 9 31).mpr h) (by decide)
-- key=730574368a3b4c862097215a4b8a cc=fr act=2025/06/arrete-2025-05-30-684766 words="jeudi 8 juillet 2025"
theorem wd_d83c6a6e71c5adfe : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 8 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 7 8 3).mpr h) (by decide)
-- key=73482b8afe536689a4eec45acb26 cc=in act=states/assam/gazette/2017/09/04 words="Tuesday, 6th September, 2017"
theorem wd_007b60cab5d827dd : ¬ ((0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2017 9) ∧ (byYears (2017-1) + start 2017 9 + 6 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 9 6 1).mpr h) (by decide)
-- key=0e697dea6808b12b930a7858bb30 cc=in act=states/maharashtra/gazette/2024/12/26 words="Wednesday, 2nd January 2026"
theorem wd_2e61d10c3dca0a20 : ¬ ((0 < 2026 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2026 1) ∧ (byYears (2026-1) + start 2026 1 + 2 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2026 1 2 2).mpr h) (by decide)
-- key=7d61767ed52177c82956ace3e7f3 cc=zw act=subsidiary/2026/080-collective-bargaining-agreement-national-employment-council words="31st April, 2023"
theorem cal_bbfdde3db0f727c7 : ¬ (0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 4) :=
  fun h => absurd ((calendar 2023 4 31).mpr h) (by decide)
-- key=a95f64928937c7f9cfd644d48a94 cc=in act=union-territories/lakshadweep/gazette/2021/03/03/lakshadweep-2021030321 words="WEDNESDAY, 19th JANUARY, 2021"
theorem wd_7e2d76eea4c53e85 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 1 19 2).mpr h) (by decide)
-- key=f70b63b383b1303f82e4e380a666 cc=cd act=arretes/2023/2023-05-12-creation-parcelle-terre-usage-agricole-n-35-067-plan words="31 novembre 2022"
theorem cal_535a3e90dc78f353 : ¬ (0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 11) :=
  fun h => absurd ((calendar 2022 11 31).mpr h) (by decide)
-- key=0a622bc1bfa882f3ea40f0a035db cc=ml act=arretes/2013/2013-1634-mlafu-sg-fixant-la-date-d-achevement-des-travaux words="31 juin 2013"
theorem cal_e311415f5c687b8a : ¬ (0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 6) :=
  fun h => absurd ((calendar 2013 6 31).mpr h) (by decide)
-- key=e533a2c4cb55cf0ff480fbaef4b8 cc=fr act=2018/02/arrete-2018-01-29-564573 words="mercredi 6 février 2018"
theorem wd_31d305bdde5d52e3 : ¬ ((0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2018 2) ∧ (byYears (2018-1) + start 2018 2 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2018 2 6 2).mpr h) (by decide)
-- key=1ee11ffb70d6781fdb998fdeae23 cc=fr act=2015/11/arrete-2015-10-28-421340 words="lundi 11 janvier 2015"
theorem wd_880906934f1a8dcd : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 11 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2015 1 11 0).mpr h) (by decide)
-- key=b441906ea8410ae638c45cdae405 cc=it act=normativa/dpr/1960/2011 words="31 aprile 1947"
theorem cal_571d195e0d04e30c : ¬ (0 < 1947 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1947 4) :=
  fun h => absurd ((calendar 1947 4 31).mpr h) (by decide)
-- key=4b34619c702732ccecf51c7f9230 cc=it act=lr-2010-012 words="31 settembre 2011"
theorem cal_d342fcc6538a9963 : ¬ (0 < 2011 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2011 9) :=
  fun h => absurd ((calendar 2011 9 31).mpr h) (by decide)
-- key=7c8a5369e6bfa41fecd5d2d2ab8a cc=pt act=legislacao/decreto-lei/2007/206 words="31 de Junho de 2007"
theorem cal_533dc47cb476d8da : ¬ (0 < 2007 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2007 6) :=
  fun h => absurd ((calendar 2007 6 31).mpr h) (by decide)
-- key=5884034ffaa06d9f0127ba7d7b8f cc=in act=states/goa/gazette/2006/11/15 words="29th February, 2007"
theorem cal_45b0d3b362f97a75 : ¬ (0 < 2007 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2007 2) :=
  fun h => absurd ((calendar 2007 2 29).mpr h) (by decide)
-- key=b8d070d006f415d02fb3fc3df4c3 cc=br act=acts/lei-ordinaria/2010/3578 words="31 de setembro de 2009"
theorem cal_0441a04ae6b88a42 : ¬ (0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 9) :=
  fun h => absurd ((calendar 2009 9 31).mpr h) (by decide)
-- key=1bffe3ea966b7ced864ddd211fa4 cc=fr act=2019/02/arrete-2019-02-18-143932 words="mercredi 21 mars 2019"
theorem wd_9e3d5cb480e171ab : ¬ ((0 < 2019 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2019 3) ∧ (byYears (2019-1) + start 2019 3 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2019 3 21 2).mpr h) (by decide)
-- key=dbd4e6e99d179cf08e7558068d49 cc=gb act=acts/uksi/2013/1550 words="Friday 7 September 2013"
theorem wd_d13f0e6fecb3eaee : ¬ ((0 < 2013 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2013 9) ∧ (byYears (2013-1) + start 2013 9 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 9 7 4).mpr h) (by decide)
-- key=aacf44913920fadb87d73c5b8613 cc=fr act=2009/07/arrete-2009-07-10-876356 words="vendredi 31 août 2009"
theorem wd_4f0248d7b71de011 : ¬ ((0 < 2009 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 8) ∧ (byYears (2009-1) + start 2009 8 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2009 8 31 4).mpr h) (by decide)
-- key=e6ac81f5948d78653e689b5f8822 cc=br act=lei-complementar/2025/lei-complementar-214-de-2025 words="31 de junho de 2026"
theorem cal_22d7b1ddf3ff9b00 : ¬ (0 < 2026 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 6) :=
  fun h => absurd ((calendar 2026 6 31).mpr h) (by decide)
-- key=c2a021d7e6daac33ad926e5f9af1 cc=dj act=decisions/2003/2003-0818-pr-menesup-periodes-dinterruption-des-classes-pour-lannee-2 words="Samedi 10 Avril 2003"
theorem wd_33b498dc155dddb4 : ¬ ((0 < 2003 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2003 4) ∧ (byYears (2003-1) + start 2003 4 + 10 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2003 4 10 5).mpr h) (by decide)
-- key=e6307119352fc41a7290fbdcbfef cc=fr act=2014/12/arrete-2014-12-19-964768 words="vendredi 27 février 2014"
theorem wd_92fbab19e2be7566 : ¬ ((0 < 2014 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2014 2) ∧ (byYears (2014-1) + start 2014 2 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2014 2 27 4).mpr h) (by decide)
-- key=13672397b352b341a4fe22b6692b cc=gb act=acts/nisr/1994/431 words="31st September 1994"
theorem cal_5beffc25ac80e128 : ¬ (0 < 1994 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1994 9) :=
  fun h => absurd ((calendar 1994 9 31).mpr h) (by decide)
end FY.D02
