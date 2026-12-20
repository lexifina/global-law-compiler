-- proof-id: pf-3af154011f67
import Week
-- formal-yield 17 Dec 2026: defect theorems for scan candidates found by the compiled proved weekday check.
namespace FY.Scan
-- fy-wd-f69410523abf cc=be prov=arrete/autorite-flamande/1999/1999035616#text words="dinsdag 2 maart 1998"
theorem wd_f69410523abf : ¬ ((0 < 1998 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 1998 3) ∧ (byYears (1998-1) + start 1998 3 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1998 3 2 1).mpr h) (by decide)
-- fy-wd-1f3398ae5bb0 cc=be prov=arrete/autorite-flamande/2016/2016036070#pre words="vrijdag 2 maart 2016"
theorem wd_1f3398ae5bb0 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 3 2 4).mpr h) (by decide)
-- fy-wd-c4b29e8acb85 cc=be prov=circulaire/personnel-organisation/2002/2002002208#art:6 words="vendredi 1er septembre 2002"
theorem wd_c4b29e8acb85 : ¬ ((0 < 2002 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2002 9) ∧ (byYears (2002-1) + start 2002 9 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2002 9 1 4).mpr h) (by decide)
-- fy-wd-607cd9922c9e cc=be prov=circulaire/strategie-appui/2018/2018011684#text words="jeudi 11 mai 2018"
theorem wd_607cd9922c9e : ¬ ((0 < 2018 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2018 5) ∧ (byYears (2018-1) + start 2018 5 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 5 11 3).mpr h) (by decide)
-- fy-wd-497aa55c650c cc=us prov=2009/e9-25972#text words="wednesday, october 3, 2008"
theorem wd_497aa55c650c : ¬ ((0 < 2008 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2008 10) ∧ (byYears (2008-1) + start 2008 10 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 10 3 2).mpr h) (by decide)
-- fy-wd-c19545e13aed cc=cr prov=circulares/2005/22#art:1 words="lunes 13 de julio del 2005"
theorem wd_c19545e13aed : ¬ ((0 < 2005 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2005 7) ∧ (byYears (2005-1) + start 2005 7 + 13 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 7 13 0).mpr h) (by decide)
-- fy-wd-3c712de5e355 cc=cr prov=circulares/2020/11-2020-12-18#art:1 words="lunes 04 de enero de 2020"
theorem wd_3c712de5e355 : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 1 4 0).mpr h) (by decide)
-- fy-wd-096968d5ea94 cc=us prov=statutes-at-large/vol-132/plaw-132-0015#text words="friday, february 19, 1945"
theorem wd_096968d5ea94 : ¬ ((0 < 1945 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1945 2) ∧ (byYears (1945-1) + start 1945 2 + 19 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1945 2 19 4).mpr h) (by decide)
-- fy-wd-e5bd7e120ab8 cc=us prov=2024/2024-12590#text words="monday, april 18, 2024"
theorem wd_e5bd7e120ab8 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 4 18 0).mpr h) (by decide)
-- fy-wd-f04c28ca9a2d cc=us prov=local/oklahoma-city/ordinances/2026#ord:28052 words="jueves, 24 de marzo, 2026"
theorem wd_f04c28ca9a2d : ¬ ((0 < 2026 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2026 3) ∧ (byYears (2026-1) + start 2026 3 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 3 24 3).mpr h) (by decide)
-- fy-wd-b2742a8d27ee cc=us prov=local/chicago/ordinances/2017/o2017-6252#pre words="wednesday, september 6, 2016"
theorem wd_b2742a8d27ee : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 9 6 2).mpr h) (by decide)
-- fy-wd-7a0a6a082f50 cc=us prov=local/chicago/ordinances/2017/o2017-6253#pre words="wednesday, september 6, 2016"
theorem wd_7a0a6a082f50 : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 9 6 2).mpr h) (by decide)
-- fy-wd-67143168083b cc=us prov=local/chicago/ordinances/2017/o2017-7858#text words="wednesday, november 7, 2017"
theorem wd_67143168083b : ¬ ((0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2017 11) ∧ (byYears (2017-1) + start 2017 11 + 7 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 11 7 2).mpr h) (by decide)
-- fy-wd-2ec6f73246f0 cc=us prov=local/chicago/ordinances/2017/o2017-89#text words="wednesday, january 18, 2016"
theorem wd_2ec6f73246f0 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 1 18 2).mpr h) (by decide)
-- fy-wd-5f96c2193b3d cc=us prov=local/chicago/ordinances/2017/o2017-90#text words="wednesday, january 18, 2016"
theorem wd_5f96c2193b3d : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 1 18 2).mpr h) (by decide)
-- fy-wd-7099c3389f50 cc=us prov=local/chicago/ordinances/2017/o2017-91#text words="wednesday, january 18, 2016"
theorem wd_7099c3389f50 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 1 18 2).mpr h) (by decide)
-- fy-wd-4143d5399b2d cc=us prov=local/chicago/ordinances/2017/o2017-92#pre words="wednesday, january 18, 2016"
theorem wd_4143d5399b2d : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 1 18 2).mpr h) (by decide)
-- fy-wd-b80e9a2c56d8 cc=us prov=local/chicago/ordinances/2017/o2017-94#text words="wednesday, january 18, 2016"
theorem wd_b80e9a2c56d8 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 1 18 2).mpr h) (by decide)
-- fy-wd-a28dedf787b1 cc=nl prov=acts/bergen-nh/regeling/2021/regeling-2021-CVDR672000#art:11 words="donderdag 30 november 2021"
theorem wd_a28dedf787b1 : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 11 30 3).mpr h) (by decide)
-- fy-wd-c1e1784631d9 cc=nl prov=acts/bronckhorst/regeling/undated/regeling-2026-CVDR443426#pre words="donderdag 8 februari 2017"
theorem wd_c1e1784631d9 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 8 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 2 8 3).mpr h) (by decide)
-- fy-wd-2cab82af1ab9 cc=nl prov=acts/dordrecht/regeling/2026/regeling-2026-CVDR756780#pre words="dinsdag 18 december 2025"
theorem wd_2cab82af1ab9 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 12 18 1).mpr h) (by decide)
-- fy-wd-c2cadba3e43a cc=nl prov=acts/echt-susteren/regeling/2018/regeling-2018-CVDR618209#art:5 words="donderdag 19 december 2018"
theorem wd_c2cadba3e43a : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 12 19 3).mpr h) (by decide)
-- fy-wd-03b59f05cc20 cc=nl prov=acts/echt-susteren/regeling/2018/regeling-2018-CVDR618209#art:6 words="donderdag 19 december 2018"
theorem wd_03b59f05cc20 : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 12 19 3).mpr h) (by decide)
-- fy-wd-19010c4fe3ea cc=nl prov=acts/heiloo/regeling/undated/regeling-2026-CVDR648766#art:19 words="dinsdag 7 december 2020"
theorem wd_19010c4fe3ea : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 12 7 1).mpr h) (by decide)
-- fy-wd-d86fc91adc52 cc=nl prov=acts/heiloo/regeling/undated/regeling-2026-CVDR658710#art:7 words="maandag 27 mei 2021"
theorem wd_d86fc91adc52 : ¬ ((0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2021 5) ∧ (byYears (2021-1) + start 2021 5 + 27 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 5 27 0).mpr h) (by decide)
-- fy-wd-b77d0f15d29d cc=lnts prov=acts/lnts-2413#art:19 words="domingo, 30\nde enero de 1929"
theorem wd_b77d0f15d29d : ¬ ((0 < 1929 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1929 1) ∧ (byYears (1929-1) + start 1929 1 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1929 1 30 6).mpr h) (by decide)
-- fy-wd-43932df59170 cc=lnts prov=acts/lnts-2414#art:12~2 words="domingo, febrero 21, 1929"
theorem wd_43932df59170 : ¬ ((0 < 1929 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1929 2) ∧ (byYears (1929-1) + start 1929 2 + 21 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1929 2 21 6).mpr h) (by decide)
-- fy-wd-ec8c98d2a75f cc=it prov=acts/delibera/2012/34-12-csp#text words="sabato 30 giugno 2011"
theorem wd_ec8c98d2a75f : ¬ ((0 < 2011 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2011 6) ∧ (byYears (2011-1) + start 2011 6 + 30 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2011 6 30 5).mpr h) (by decide)
-- fy-wd-32a9736fc892 cc=it prov=acts/provvedimento/2021/28604#text words="domenica 5\ngennaio 2019"
theorem wd_32a9736fc892 : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 5 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2019 1 5 6).mpr h) (by decide)
-- fy-wd-edac64e2bb3e cc=mx prov=acts/DOF-5688765#text words="martes 15 de marzo de 2023"
theorem wd_edac64e2bb3e : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 3 15 1).mpr h) (by decide)
-- fy-wd-6b8a631f9792 cc=mx prov=acts/DOF-5692885#text words="martes 31 de marzo de 2023"
theorem wd_6b8a631f9792 : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 3 31 1).mpr h) (by decide)
-- fy-wd-7216a1d23250 cc=spain prov=acts/BOE-A-1992-16416#ann:i words="martes 14 julio 1991"
theorem wd_7216a1d23250 : ¬ ((0 < 1991 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1991 7) ∧ (byYears (1991-1) + start 1991 7 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1991 7 14 1).mpr h) (by decide)
-- fy-wd-c1bc3ddd362a cc=spain prov=acts/BOE-A-1993-2037#art:3 words="jueves 26 enero 1993"
theorem wd_c1bc3ddd362a : ¬ ((0 < 1993 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1993 1) ∧ (byYears (1993-1) + start 1993 1 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1993 1 26 3).mpr h) (by decide)
-- fy-wd-766fd50dbd66 cc=spain prov=acts/BOE-A-1995-18485#art:vi words="martes 1 agosto 1996"
theorem wd_766fd50dbd66 : ¬ ((0 < 1996 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1996 8) ∧ (byYears (1996-1) + start 1996 8 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1996 8 1 1).mpr h) (by decide)
-- fy-wd-3f45ca585463 cc=spain prov=acts/BOE-A-1997-14014#art:3 words="jueves 26 junio 1991"
theorem wd_3f45ca585463 : ¬ ((0 < 1991 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1991 6) ∧ (byYears (1991-1) + start 1991 6 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1991 6 26 3).mpr h) (by decide)
-- fy-wd-64f3691f155d cc=spain prov=acts/BOE-A-1997-21711#ann:i words="martes 14 octubre 1991"
theorem wd_64f3691f155d : ¬ ((0 < 1991 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1991 10) ∧ (byYears (1991-1) + start 1991 10 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1991 10 14 1).mpr h) (by decide)
-- fy-wd-7391a2631be9 cc=brazil prov=acts/9592#text words="domingo,\n\n14 de novembro de 1981"
theorem wd_7391a2631be9 : ¬ ((0 < 1981 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1981 11) ∧ (byYears (1981-1) + start 1981 11 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1981 11 14 6).mpr h) (by decide)
-- fy-wd-5a15d9a4a656 cc=lk prov=acts/gazette-iv-b/2022/lk-gz-2022-02-04-IVB-E#text words="friday, february 03, 2022"
theorem wd_5a15d9a4a656 : ¬ ((0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2022 2) ∧ (byYears (2022-1) + start 2022 2 + 3 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 2 3 4).mpr h) (by decide)
-- fy-wd-deb4d38d2032 cc=lk prov=acts/gazette-iv-b/2023/lk-gz-2023-04-07-IVB-E#text words="thursday, april 04, 2023"
theorem wd_deb4d38d2032 : ¬ ((0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2023 4) ∧ (byYears (2023-1) + start 2023 4 + 4 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 4 4 3).mpr h) (by decide)
-- fy-wd-294eea44d1bb cc=lk prov=acts/gazette-iv-b/2024/lk-gz-2024-11-08-IVB-E#sch:ii~3 words="friday 25th june, 2024"
theorem wd_294eea44d1bb : ¬ ((0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2024 6) ∧ (byYears (2024-1) + start 2024 6 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 6 25 4).mpr h) (by decide)
-- fy-wd-3091f20f5b24 cc=id prov=acts/pergub/2022/40#art:110 words="rabu, 29 april 2021"
theorem wd_3091f20f5b24 : ¬ ((0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2021 4) ∧ (byYears (2021-1) + start 2021 4 + 29 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 4 29 2).mpr h) (by decide)
-- fy-wd-f4fbd0a70a48 cc=lu prov=avis/conseil-etat/2013/06/50-149-avis-du-18-06-2013#art:2 words="jeudi 15\nseptembre 2014"
theorem wd_f4fbd0a70a48 : ¬ ((0 < 2014 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2014 9) ∧ (byYears (2014-1) + start 2014 9 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 9 15 3).mpr h) (by decide)
-- fy-wd-5a049e31cf3d cc=bn prov=acts/gazette-s/1984#sec:47-1984 words="saturday 29th. november, 1984"
theorem wd_5a049e31cf3d : ¬ ((0 < 1984 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1984 11) ∧ (byYears (1984-1) + start 1984 11 + 29 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1984 11 29 5).mpr h) (by decide)
-- fy-wd-00dda885f8e8 cc=ar prov=acts/decreto-concejos/2015/decreto-concejo-2015-43549#pre words="martes 2 de mayo de 2005"
theorem wd_00dda885f8e8 : ¬ ((0 < 2005 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2005 5) ∧ (byYears (2005-1) + start 2005 5 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2005 5 2 1).mpr h) (by decide)
-- fy-wd-f3058a7b4954 cc=pa prov=decretos-de-gabinete/1991/0021-reforma-articulo-7-decreto-gabinete-n#art:1 words="lunes 9 de julio de 1991"
theorem wd_f3058a7b4954 : ¬ ((0 < 1991 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 1991 7) ∧ (byYears (1991-1) + start 1991 7 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1991 7 9 0).mpr h) (by decide)
-- fy-wd-72e1c7bea96c cc=es prov=acts/BOE-A-2021-18890#text words="viernes 9 de julio de 2020"
theorem wd_72e1c7bea96c : ¬ ((0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2020 7) ∧ (byYears (2020-1) + start 2020 7 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 7 9 4).mpr h) (by decide)
-- fy-wd-2d23de996fa6 cc=lu prov=acts/rc/1926/1926-12-03-n1#pre words="samstag, 8. januar 1926"
theorem wd_2d23de996fa6 : ¬ ((0 < 1926 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1926 1) ∧ (byYears (1926-1) + start 1926 1 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1926 1 8 5).mpr h) (by decide)
-- fy-wd-53df704b1c01 cc=lu prov=acts/rc/1926/1926-12-18-n1#pre words="samstag, 8. januar 1926"
theorem wd_53df704b1c01 : ¬ ((0 < 1926 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1926 1) ∧ (byYears (1926-1) + start 1926 1 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1926 1 8 5).mpr h) (by decide)
-- fy-wd-c4cdf0c32ed2 cc=lu prov=acts/rc/1931/1931-08-29-n2#pre words="montag, 22. februar 1933"
theorem wd_c4cdf0c32ed2 : ¬ ((0 < 1933 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1933 2) ∧ (byYears (1933-1) + start 1933 2 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1933 2 22 0).mpr h) (by decide)
-- fy-wd-f81b926c038a cc=lu prov=acts/rc/1931/1931-10-28-n1#pre words="montag, 22. februar 1933"
theorem wd_f81b926c038a : ¬ ((0 < 1933 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1933 2) ∧ (byYears (1933-1) + start 1933 2 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1933 2 22 0).mpr h) (by decide)
-- fy-wd-7f209c21b8d9 cc=lu prov=acts/rc/1931/1931-11-10-n2#pre words="montag, 22. februar 1933"
theorem wd_7f209c21b8d9 : ¬ ((0 < 1933 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1933 2) ∧ (byYears (1933-1) + start 1933 2 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1933 2 22 0).mpr h) (by decide)
-- fy-wd-14ce31465e11 cc=lu prov=acts/rc/1934/1934-07-14-n1#pre words="samedi, 8 octobre 1934"
theorem wd_14ce31465e11 : ¬ ((0 < 1934 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1934 10) ∧ (byYears (1934-1) + start 1934 10 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1934 10 8 5).mpr h) (by decide)
-- fy-wd-6f1255bab1da cc=qa prov=الأحكام/محكمة-قطر-الدولية/2023/qic-f-033#text words="monday 4 july 2023"
theorem wd_6f1255bab1da : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 7 4 0).mpr h) (by decide)
-- fy-wd-806ad0db5f16 cc=qa prov=الأحكام/محكمة-قطر-الدولية/2023/qic-f-037#text words="monday 4 july 2023"
theorem wd_806ad0db5f16 : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 7 4 0).mpr h) (by decide)
-- fy-wd-c0e247ca0843 cc=qa prov=الأحكام/محكمة-قطر-الدولية/2024/qic-c-009#text words="tuesday 1 april 2024"
theorem wd_c0e247ca0843 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2024 4 1 1).mpr h) (by decide)
-- fy-wd-c8d0356d043e cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="mardi 23 mai 1971"
theorem wd_c8d0356d043e : ¬ ((0 < 1971 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1971 5) ∧ (byYears (1971-1) + start 1971 5 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1971 5 23 1).mpr h) (by decide)
-- fy-wd-6eb3981699c7 cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="samedi 29 septembre 1971"
theorem wd_6eb3981699c7 : ¬ ((0 < 1971 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1971 9) ∧ (byYears (1971-1) + start 1971 9 + 29 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1971 9 29 5).mpr h) (by decide)
-- fy-wd-b495d68c091c cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="samedi 18 juin 1971"
theorem wd_b495d68c091c : ¬ ((0 < 1971 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1971 6) ∧ (byYears (1971-1) + start 1971 6 + 18 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1971 6 18 5).mpr h) (by decide)
-- fy-wd-4ba331fb631b cc=ga prov=autres/1970/decision-00927-men-fixant-le-calendrier-ds-examens-et-concours-de-l#art:1 words="mardi 21 juin 1971"
theorem wd_4ba331fb631b : ¬ ((0 < 1971 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1971 6) ∧ (byYears (1971-1) + start 1971 6 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1971 6 21 1).mpr h) (by decide)
-- fy-wd-9a9ca8609f8c cc=ga prov=autres/1974/decision-227-menrs-sg-ung-enset-portant-organisation-du-concours-d-admission-au#art:1 words="mardi 18 novembre 1974"
theorem wd_9a9ca8609f8c : ¬ ((0 < 1974 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1974 11) ∧ (byYears (1974-1) + start 1974 11 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1974 11 18 1).mpr h) (by decide)
-- fy-wd-139a472bac68 cc=ga prov=autres/1974/decision-227-menrs-sg-ung-enset-portant-organisation-du-concours-d-admission-au#art:1 words="mercredi 19 novembre 1974"
theorem wd_139a472bac68 : ¬ ((0 < 1974 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1974 11) ∧ (byYears (1974-1) + start 1974 11 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1974 11 19 2).mpr h) (by decide)
-- fy-wd-c1f49aad665b cc=ga prov=autres/1975/decision-41-menrs-sg-de2d-ex-portant-modification-du-calendrier-des-examens-et#art:2 words="vendredi 4 juin 1975"
theorem wd_c1f49aad665b : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1975 6 4 4).mpr h) (by decide)
-- fy-wd-d4032c029761 cc=ga prov=autres/1975/decision-48-menrs-sg-de1d-ex-portant-organisation-de-l-examen-du-c-e-p-e#art:1 words="lundi 19 juin 1975"
theorem wd_d4032c029761 : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 19 0).mpr h) (by decide)
-- fy-wd-5e17df0c784e cc=ga prov=autres/1975/decision-67-men-sg-de1-ex-portant-modification-de-la-decision-n-48-menrs-sg#art:1 words="lundi 19 juin 1975"
theorem wd_5e17df0c784e : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 19 0).mpr h) (by decide)
-- fy-wd-a358c17450e1 cc=ga prov=autres/1975/decision-95-men-sg-de1-ex-portant-organisation-du-concours-d-admission-a-l#art:1 words="mercredi 12 juin 1975"
theorem wd_a358c17450e1 : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1975 6 12 2).mpr h) (by decide)
-- fy-wd-4795288364f2 cc=ga prov=autres/1976/decision-100-men-sg-de2-detp-bet-portant-modification-de-la-decision-n-44-men-sg#art:1 words="lundi 16 juin 1976"
theorem wd_4795288364f2 : ¬ ((0 < 1976 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 1976 6) ∧ (byYears (1976-1) + start 1976 6 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1976 6 16 0).mpr h) (by decide)
-- fy-wd-23682be13ca3 cc=ga prov=autres/1976/decision-99-men-sg-detp-de2-bet-organisant-le-concours-d-admission-en-seconde#art:1 words="mardi 14 juin 1976"
theorem wd_23682be13ca3 : ¬ ((0 < 1976 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1976 6) ∧ (byYears (1976-1) + start 1976 6 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1976 6 14 1).mpr h) (by decide)
-- fy-wd-a9d0e3ecc78d cc=ga prov=autres/1977/decision-2389-men-dgaesup-dei-ex-portant-organisation-de-l-examen-de-sortie-du#art:1 words="lundi 21 juin 1977"
theorem wd_a9d0e3ecc78d : ¬ ((0 < 1977 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1977 6) ∧ (byYears (1977-1) + start 1977 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1977 6 21 0).mpr h) (by decide)
-- fy-wd-d0fc18993bfb cc=ga prov=autres/1980/decision-38-menjsl-dg-dgaesp-portant-organisation-de-l-examen-de-fin-d-etudes#art:1 words="mardi 31 juillet 1980"
theorem wd_d0fc18993bfb : ¬ ((0 < 1980 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1980 7) ∧ (byYears (1980-1) + start 1980 7 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1980 7 31 1).mpr h) (by decide)
-- fy-wd-d8ca2397fa42 cc=ga prov=autres/1980/decision-39-menjsl-dg-sdgesp-dei-ex-du-28-01-1980-portant-organisation-du-brevet-d#art:1 words="mardi 31 juillet 1980"
theorem wd_d8ca2397fa42 : ¬ ((0 < 1980 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1980 7) ∧ (byYears (1980-1) + start 1980 7 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1980 7 31 1).mpr h) (by decide)
-- fy-wd-9ef02ea1eb22 cc=ga prov=autres/2007/decision-00019-cnc-declarant-l-incompetence-du-conseil-national-de#art:2 words="jeudi 18 septembre 2007"
theorem wd_9ef02ea1eb22 : ¬ ((0 < 2007 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2007 9) ∧ (byYears (2007-1) + start 2007 9 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2007 9 18 3).mpr h) (by decide)
-- fy-wd-f439c2a35469 cc=lu prov=acts/amin/1947/1947-05-29-n1#pre words="mardi, 25 juin 1947"
theorem wd_f439c2a35469 : ¬ ((0 < 1947 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1947 6) ∧ (byYears (1947-1) + start 1947 6 + 25 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1947 6 25 1).mpr h) (by decide)
-- fy-wd-4b8f6cd026f6 cc=mexico prov=acts/mx-scjn-11206#pre words="lunes 10 de mayo 1968"
theorem wd_4b8f6cd026f6 : ¬ ((0 < 1968 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 1968 5) ∧ (byYears (1968-1) + start 1968 5 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1968 5 10 0).mpr h) (by decide)
-- fy-wd-b4712f3f9351 cc=mexico prov=acts/mx-scjn-16293#art:35o words="jueves 5 de marzo de 1991"
theorem wd_b4712f3f9351 : ¬ ((0 < 1991 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1991 3) ∧ (byYears (1991-1) + start 1991 3 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1991 3 5 3).mpr h) (by decide)
-- fy-wd-366475cc2ab5 cc=mexico prov=acts/mx-scjn-171911#pre words="viernes 12 de abril de 2023"
theorem wd_366475cc2ab5 : ¬ ((0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2023 4) ∧ (byYears (2023-1) + start 2023 4 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 4 12 4).mpr h) (by decide)
-- fy-wd-109dc51acf74 cc=mexico prov=acts/mx-scjn-17343#text words="viernes 4 de junio de 2012"
theorem wd_109dc51acf74 : ¬ ((0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2012 6) ∧ (byYears (2012-1) + start 2012 6 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2012 6 4 4).mpr h) (by decide)
-- fy-wd-8b356ec3877f cc=mexico prov=acts/mx-scjn-18891#text words="martes 20 de septiembre de 1936"
theorem wd_8b356ec3877f : ¬ ((0 < 1936 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1936 9) ∧ (byYears (1936-1) + start 1936 9 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1936 9 20 1).mpr h) (by decide)
-- fy-wd-c19def082ea4 cc=mexico prov=acts/mx-scjn-23796#art:xiv words="martes 27 de junio de 1937"
theorem wd_c19def082ea4 : ¬ ((0 < 1937 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1937 6) ∧ (byYears (1937-1) + start 1937 6 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1937 6 27 1).mpr h) (by decide)
-- fy-wd-b87f57f5d37d cc=mexico prov=acts/mx-scjn-23796#art:xiv words="martes 27 de junio de 1987"
theorem wd_b87f57f5d37d : ¬ ((0 < 1987 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1987 6) ∧ (byYears (1987-1) + start 1987 6 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1987 6 27 1).mpr h) (by decide)
-- fy-wd-c235773a84d8 cc=mexico prov=acts/mx-scjn-26623#pre words="viernes 28 de enero de 2003"
theorem wd_c235773a84d8 : ¬ ((0 < 2003 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2003 1) ∧ (byYears (2003-1) + start 2003 1 + 28 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 1 28 4).mpr h) (by decide)
-- fy-wd-67ea6be0f36d cc=mexico prov=acts/mx-scjn-35780#pre words="viernes 6 de mayo de 2004"
theorem wd_67ea6be0f36d : ¬ ((0 < 2004 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2004 5) ∧ (byYears (2004-1) + start 2004 5 + 6 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 5 6 4).mpr h) (by decide)
-- fy-wd-4ad7c2e2afe0 cc=mexico prov=acts/mx-scjn-44407#art:22 words="lunes   3 de octubre de 1930"
theorem wd_4ad7c2e2afe0 : ¬ ((0 < 1930 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1930 10) ∧ (byYears (1930-1) + start 1930 10 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1930 10 3 0).mpr h) (by decide)
-- fy-wd-a039b057abc4 cc=mexico prov=acts/mx-scjn-44407#art:21~2 words="lunes 12 de octubre de 1930"
theorem wd_a039b057abc4 : ¬ ((0 < 1930 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1930 10) ∧ (byYears (1930-1) + start 1930 10 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1930 10 12 0).mpr h) (by decide)
-- fy-wd-fb7ba3f21f2f cc=mexico prov=acts/mx-scjn-89247#pre words="martes 20 de diciembre de 2020"
theorem wd_fb7ba3f21f2f : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 12 20 1).mpr h) (by decide)
-- fy-wd-0a451c35d248 cc=ar prov=acts/ordenanza/2009/ordenanza-2009-1995-cm#pre words="martes\n14 de enero de 2009"
theorem wd_0a451c35d248 : ¬ ((0 < 2009 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2009 1) ∧ (byYears (2009-1) + start 2009 1 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2009 1 14 1).mpr h) (by decide)
-- fy-wd-2f33e8a5386d cc=ar prov=acts/decretos/2010/decreto-2010-431#art:1 words="lunes 15 de julio de 2010"
theorem wd_2f33e8a5386d : ¬ ((0 < 2010 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2010 7) ∧ (byYears (2010-1) + start 2010 7 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 7 15 0).mpr h) (by decide)
-- fy-wd-6efd7033b3c0 cc=mx prov=ley/2025/ley-de-ingresos-del-municipio-de-asientos-aguascalientes-par#pre words="jueves 26 de diciembre de 2025"
theorem wd_6efd7033b3c0 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 12 26 3).mpr h) (by decide)
-- fy-wd-f202d2ea31d5 cc=caricom prov=acts/ccj-2019-3-oj#text words="friday 15 december 2018"
theorem wd_f202d2ea31d5 : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2018 12 15 4).mpr h) (by decide)
-- fy-wd-d0e642b8071b cc=caricom prov=acts/ccj-2022-12-aj#text words="wednesday, 19 november 2019"
theorem wd_d0e642b8071b : ¬ ((0 < 2019 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2019 11) ∧ (byYears (2019-1) + start 2019 11 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2019 11 19 2).mpr h) (by decide)
-- fy-wd-3ed6b535b786 cc=caricom prov=acts/ccj-2022-12-aj#text words="sunday, 14 may 2018"
theorem wd_3ed6b535b786 : ¬ ((0 < 2018 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2018 5) ∧ (byYears (2018-1) + start 2018 5 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2018 5 14 6).mpr h) (by decide)
-- fy-wd-2dd125d1e95b cc=caricom prov=acts/ccj-2025-12-aj#text words="thursday february 21st, 2018"
theorem wd_2dd125d1e95b : ¬ ((0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2018 2) ∧ (byYears (2018-1) + start 2018 2 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 2 21 3).mpr h) (by decide)
-- fy-wd-0927b416b928 cc=ar prov=acts/decretos/2012/decreto-2012-3193#art:1~2 words="jueves 14 de setiembre de 2012"
theorem wd_0927b416b928 : ¬ ((0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2012 9) ∧ (byYears (2012-1) + start 2012 9 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 9 14 3).mpr h) (by decide)
-- fy-wd-913a777180db cc=id prov=acts/perwali/2025/84#art:4 words="friday, june 12,\n1958"
theorem wd_913a777180db : ¬ ((0 < 1958 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1958 6) ∧ (byYears (1958-1) + start 1958 6 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1958 6 12 4).mpr h) (by decide)
-- fy-wd-c438f628cc1a cc=id prov=acts/perwali/2025/84#art:4 words="sunday, may 03,\n1985"
theorem wd_c438f628cc1a : ¬ ((0 < 1985 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1985 5) ∧ (byYears (1985-1) + start 1985 5 + 3 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1985 5 3 6).mpr h) (by decide)
-- fy-wd-862fc8ad22fc cc=in prov=instruments#rule:f499/ead:678a-8 words="thursday, august 21, 1998"
theorem wd_862fc8ad22fc : ¬ ((0 < 1998 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1998 8) ∧ (byYears (1998-1) + start 1998 8 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1998 8 21 3).mpr h) (by decide)
-- fy-wd-6e13be6bbe32 cc=mx prov=ley/2025/ley-de-ingresos-del-municipio-de-san-jose-teacalco-para-el-e#pre words="jueves 18 de noviembre de 2025"
theorem wd_6e13be6bbe32 : ¬ ((0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2025 11) ∧ (byYears (2025-1) + start 2025 11 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 11 18 3).mpr h) (by decide)
-- fy-wd-487ff01c4e50 cc=mx prov=ley/2025/ley-de-ingresos-del-municipio-de-tocatlan-para-el-ejercicio#pre words="jueves 18 de noviembre de 2025"
theorem wd_487ff01c4e50 : ¬ ((0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2025 11) ∧ (byYears (2025-1) + start 2025 11 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 11 18 3).mpr h) (by decide)
-- fy-wd-359a5a30033d cc=mx prov=ley/2025/468#pre words="martes 30 de diciembre de 2026"
theorem wd_359a5a30033d : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2026 12 30 1).mpr h) (by decide)
-- fy-wd-237a70fbb470 cc=lk prov=acts/gazette-iv-a/2011/lk-gz-2011-06-24-IVA-E#text words="friday\n21st april, 2011"
theorem wd_237a70fbb470 : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 4 21 4).mpr h) (by decide)
-- fy-wd-40d73ff99e94 cc=lk prov=acts/gazette-iv-a/2017/lk-gz-2017-02-10-IVA-E#text words="friday, february 09, 2017"
theorem wd_40d73ff99e94 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 2 9 4).mpr h) (by decide)
-- fy-wd-72c97f5de42c cc=pe prov=acts/ordenanza/2021/ordenanza-2413-2021#pre words="jueves 10 de octubre del 2020"
theorem wd_72c97f5de42c : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 10 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 10 10 3).mpr h) (by decide)
-- fy-wd-ca7f512e81e3 cc=gb prov=acts/conservation_area_document/2024/gb-pdgov-conservation-area-document-6304881#text words="wednesday 18th may 2007"
theorem wd_ca7f512e81e3 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2007 5 18 2).mpr h) (by decide)
-- fy-wd-d747d6568690 cc=gb prov=acts/conservation_area_document/2024/gb-pdgov-conservation-area-document-6304903#text words="monday 26 july 2011"
theorem wd_d747d6568690 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 26 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2011 7 26 0).mpr h) (by decide)
-- fy-wd-9ac76dd03de0 cc=nl prov=acts/regeling/2018/regeling-2018-CVDR610851#art:9~2 words="vrijdag 17 augustus 2017"
theorem wd_9ac76dd03de0 : ¬ ((0 < 2017 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2017 8) ∧ (byYears (2017-1) + start 2017 8 + 17 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 8 17 4).mpr h) (by decide)
-- fy-wd-7a19c780e18a cc=nl prov=acts/regeling/2019/regeling-2019-CVDR624521#art:8~2 words="vrijdag 13 augustus 2019"
theorem wd_7a19c780e18a : ¬ ((0 < 2019 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2019 8) ∧ (byYears (2019-1) + start 2019 8 + 13 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 8 13 4).mpr h) (by decide)
-- fy-wd-f07652edfc30 cc=pe prov=acts/decreto-de-alcaldia/2016/decreto-de-alcaldia-002-2016-mm#text words="jueves 7 de setiembre del 2016"
theorem wd_f07652edfc30 : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2016 9 7 3).mpr h) (by decide)
-- fy-wd-73a2fa1ef5b7 cc=nl prov=acts/regeling/undated/regeling-2026-CVDR770539#art:15 words="maandag 1 december 2026"
theorem wd_73a2fa1ef5b7 : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 12 1 0).mpr h) (by decide)
-- fy-wd-ebb233476f8a cc=in prov=acts#notifications-ffad:9ff-9d-29a words="friday, august 18, 2015"
theorem wd_ebb233476f8a : ¬ ((0 < 2015 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2015 8) ∧ (byYears (2015-1) + start 2015 8 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 8 18 4).mpr h) (by decide)
-- fy-wd-8dd843c858b5 cc=pe prov=acts/ordenanza/2016/ordenanza-01-2016-mpc#text words="viernes, 27 de julio de 2016"
theorem wd_8dd843c858b5 : ¬ ((0 < 2016 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2016 7) ∧ (byYears (2016-1) + start 2016 7 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 7 27 4).mpr h) (by decide)
-- fy-wd-2f1bff37fadb cc=pe prov=acts/ordenanza/2016/ordenanza-03-2016-mpc#text words="viernes, 31 de agosto de 2016"
theorem wd_2f1bff37fadb : ¬ ((0 < 2016 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 8) ∧ (byYears (2016-1) + start 2016 8 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 8 31 4).mpr h) (by decide)
-- fy-wd-6ad2b9d2aa3f cc=pe prov=acts/ordenanza/2016/ordenanza-049-2016-mpc#text words="jueves, 30 de junio de 2017"
theorem wd_6ad2b9d2aa3f : ¬ ((0 < 2017 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2017 6) ∧ (byYears (2017-1) + start 2017 6 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 6 30 3).mpr h) (by decide)
-- fy-wd-c15a24fcb19e cc=pe prov=acts/ordenanza/2017/ordenanza-048-2017-mpc#text words="viernes, 28 de marzo de 2018"
theorem wd_c15a24fcb19e : ¬ ((0 < 2018 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2018 3) ∧ (byYears (2018-1) + start 2018 3 + 28 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2018 3 28 4).mpr h) (by decide)
-- fy-wd-fd6663ac9968 cc=pe prov=acts/ordenanza/2019/ordenanza-032-2019-mpc#text words="lunes 31 de julio de 2018"
theorem wd_fd6663ac9968 : ¬ ((0 < 2018 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 7) ∧ (byYears (2018-1) + start 2018 7 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 7 31 0).mpr h) (by decide)
-- fy-wd-8c5c61a4c35d cc=pe prov=acts/ordenanza/2020/ordenanza-05-2020-mpc#art:2 words="viernes, 28 de enero de 2020"
theorem wd_8c5c61a4c35d : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 28 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 1 28 4).mpr h) (by decide)
-- fy-wd-11f9edb610f1 cc=pe prov=acts/ordenanza/2020/ordenanza-29-2020-mpc#art:2 words="jueves, 30 de abril de 2021"
theorem wd_11f9edb610f1 : ¬ ((0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2021 4) ∧ (byYears (2021-1) + start 2021 4 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 4 30 3).mpr h) (by decide)
-- fy-wd-3175da2733bb cc=pe prov=acts/ordenanza/2021/ordenanza-07-2021-pmc#art:1 words="jueves, 30 de abril de 2021"
theorem wd_3175da2733bb : ¬ ((0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2021 4) ∧ (byYears (2021-1) + start 2021 4 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 4 30 3).mpr h) (by decide)
-- fy-wd-88466f89257b cc=pa prov=acts/circular/2009/60-2009#text words="lunes 4 de enero de 2009"
theorem wd_88466f89257b : ¬ ((0 < 2009 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2009 1) ∧ (byYears (2009-1) + start 2009 1 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 1 4 0).mpr h) (by decide)
-- fy-wd-83ac62e52de4 cc=pe prov=acts/decreto-de-alcaldia/2017/decreto-de-alcaldia-000011-2017-mdi#text words="martes, 25 de octubre del 2017"
theorem wd_83ac62e52de4 : ¬ ((0 < 2017 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2017 10) ∧ (byYears (2017-1) + start 2017 10 + 25 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 10 25 1).mpr h) (by decide)
-- fy-wd-3baa1a967a46 cc=pe prov=acts/decreto-de-alcaldia/2021/decreto-de-alcaldia-007-2021-mdsmp#text words="lunes 07 de marzo del 2021"
theorem wd_3baa1a967a46 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 3 7 0).mpr h) (by decide)
-- fy-wd-2c1672af36ed cc=pe prov=acts/decreto-de-alcaldia/2021/decreto-de-alcaldia-012-2021-mdmsp#text words="lunes 07 de marzo del 2021"
theorem wd_2c1672af36ed : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 3 7 0).mpr h) (by decide)
-- fy-wd-a4c2f9d0e33a cc=pe prov=acts/decreto-de-alcaldia/2010/decreto-de-alcaldia-011#text words="viernes 15 de setiembre del 2010"
theorem wd_a4c2f9d0e33a : ¬ ((0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2010 9) ∧ (byYears (2010-1) + start 2010 9 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2010 9 15 4).mpr h) (by decide)
-- fy-wd-f777a0f2cbcf cc=pe prov=acts/decreto-de-alcaldia/2022/decreto-de-alcaldia-004-2022-a-mdsjl#text words="lunes, 31 de mayo de 2022"
theorem wd_f777a0f2cbcf : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 5 31 0).mpr h) (by decide)
-- fy-wd-ffb757b9503a cc=be prov=acts/police-regulation/2024/2024-07-15-f3cb78c0#art:2 words="zaterdag 8 september 2024"
theorem wd_ffb757b9503a : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2024 9 8 5).mpr h) (by decide)
-- fy-wd-b91b1fcecbb7 cc=be prov=acts/police-regulation/2025/2025-04-14-2b2f30dc#art:2 words="dinsdag 14 mei 2025"
theorem wd_b91b1fcecbb7 : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 5 14 1).mpr h) (by decide)
-- fy-wd-ebae6fe486e7 cc=be prov=acts/police-regulation/2025/2025-04-14-2b2f30dc#art:2 words="zondag 19 mei 2025"
theorem wd_ebae6fe486e7 : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 19 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2025 5 19 6).mpr h) (by decide)
-- fy-wd-af39e93342cc cc=be prov=acts/regulation/2021/2021-02-25-ec7fa4b0#art:8.2 words="vrijdag 2 april 2020"
theorem wd_af39e93342cc : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 4 2 4).mpr h) (by decide)
-- fy-wd-99de365a95a8 cc=pe prov=acts/decreto-de-alcaldia/2021/decreto-de-alcaldia-004-2021-mdr#text words="lunes 01 de abril de 2021"
theorem wd_99de365a95a8 : ¬ ((0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2021 4) ∧ (byYears (2021-1) + start 2021 4 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 4 1 0).mpr h) (by decide)
-- fy-wd-2f36010804d0 cc=lu prov=acts/rc/1993/1993-02-19-n1#ann:i words="vendredi, 7 septembre 1993"
theorem wd_2f36010804d0 : ¬ ((0 < 1993 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1993 9) ∧ (byYears (1993-1) + start 1993 9 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1993 9 7 4).mpr h) (by decide)
-- fy-wd-058e2f98918c cc=lu prov=acts/rc/1993/1993-04-14-n2#art:3~4 words="jeudi 24 juin 1994"
theorem wd_058e2f98918c : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 6 24 3).mpr h) (by decide)
-- fy-wd-f4e02549eb13 cc=lu prov=acts/rc/1993/1993-05-27-n2#art:3~4 words="jeudi 24 juin 1994"
theorem wd_f4e02549eb13 : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 6 24 3).mpr h) (by decide)
-- fy-wd-0da48cf38841 cc=lu prov=acts/rc/1993/1993-06-24-n1#art:3~4 words="jeudi 24 juin 1994"
theorem wd_0da48cf38841 : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 6 24 3).mpr h) (by decide)
-- fy-wd-cbeeb4d49b9f cc=lu prov=acts/rc/1993/1993-07-09-n1#art:3~4 words="jeudi 24 juin 1994"
theorem wd_cbeeb4d49b9f : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 6 24 3).mpr h) (by decide)
-- fy-wd-6247aba55833 cc=pe prov=acts/decreto-de-alcaldia/2020/decreto-de-alcaldia-005-2020-mdb#text words="domingo 30 de junio de 2020"
theorem wd_6247aba55833 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2020 6 30 6).mpr h) (by decide)
-- fy-wd-932772910b78 cc=pe prov=acts/decreto-de-alcaldia/2020/decreto-de-alcaldia-008-2020-mdb#text words="domingo 30 de junio de 2020"
theorem wd_932772910b78 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2020 6 30 6).mpr h) (by decide)
-- fy-wd-3af4ca302002 cc=pe prov=acts/ordenanza/2016/ordenanza-447-mdb#text words="lunes 10 de enero de 2016"
theorem wd_3af4ca302002 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 10 0).mpr h) (by decide)
-- fy-wd-c7761c5db5ca cc=pe prov=acts/ordenanza/2016/ordenanza-459-mdb#text words="viernes 19 de setiembre de 2016"
theorem wd_c7761c5db5ca : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 19 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 9 19 4).mpr h) (by decide)
-- fy-wd-60e91223b51e cc=pe prov=acts/ordenanza/2018/ordenanza-495-mdb#text words="lunes 10 de enero de 2018"
theorem wd_60e91223b51e : ¬ ((0 < 2018 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2018 1) ∧ (byYears (2018-1) + start 2018 1 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 1 10 0).mpr h) (by decide)
-- fy-wd-782bc4163836 cc=pe prov=acts/acuerdo-de-concejo/2017/acuerdo-de-concejo-022-2017-mpc#pre words="jueves 27 de enero del 2017"
theorem wd_782bc4163836 : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 1 27 3).mpr h) (by decide)
-- fy-wd-5d1e565a37ee cc=pe prov=acts/acuerdo-de-concejo/2018/acuerdo-de-concejo-098-2018-mpc#art:1 words="viernes 21 de diciembre de 2013"
theorem wd_5d1e565a37ee : ¬ ((0 < 2013 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2013 12) ∧ (byYears (2013-1) + start 2013 12 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 12 21 4).mpr h) (by decide)
-- fy-wd-8b117b189a69 cc=pe prov=acts/acuerdo-de-concejo/2025/acuerdo-de-concejo-132-2025-mpc#pre words="jueves 24 de setiembre del 2025"
theorem wd_8b117b189a69 : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 9 24 3).mpr h) (by decide)
-- fy-wd-79997142c798 cc=pe prov=acts/acuerdo-de-concejo/2025/acuerdo-de-concejo-144-2025-mpc#text words="martes, 22 de setiembre del 2025"
theorem wd_79997142c798 : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 9 22 1).mpr h) (by decide)
-- fy-wd-9f205a087a83 cc=be prov=acts/police-regulation/2023/2023-06-26-e73d5b00#pre words="donderdag 20 augustus 2023"
theorem wd_9f205a087a83 : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 8 20 3).mpr h) (by decide)
-- fy-wd-8dd9dad20a64 cc=pe prov=acts/decreto-de-alcaldia/2023/decreto-de-alcaldia-005-2023-mdch#text words="martes 31 de mayo de 2023"
theorem wd_8dd9dad20a64 : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 5 31 1).mpr h) (by decide)
-- fy-wd-b12532d38503 cc=be prov=acts/fee-regulation/2022/2022-06-28-11dc2870#pre words="vrijdag 24 augustus 2022"
theorem wd_b12532d38503 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 8 24 4).mpr h) (by decide)
-- fy-wd-28063d330707 cc=be prov=acts/police-regulation/2022/2022-07-19-284d8cc0#text words="zondag 8 augustus 2022"
theorem wd_28063d330707 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 8 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 8 8 6).mpr h) (by decide)
-- fy-wd-b3b3bd65527e cc=be prov=acts/police-regulation/2022/2022-08-09-129c6b30#text words="zaterdag 18 september 2022"
theorem wd_b3b3bd65527e : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 18 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 9 18 5).mpr h) (by decide)
-- fy-wd-512ef1558870 cc=be prov=acts/police-regulation/2023/2023-03-07-1a7feb60#text words="vrijdag 23 juni 2022"
theorem wd_512ef1558870 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 6 23 4).mpr h) (by decide)
-- fy-wd-5451b2a5a7d8 cc=be prov=acts/police-regulation/2023/2023-12-05-218085a0#text words="maandag 26 augustus 2023"
theorem wd_5451b2a5a7d8 : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 26 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 8 26 0).mpr h) (by decide)
-- fy-wd-ce727f62cc41 cc=be prov=acts/police-regulation/2024/2024-03-05-1e159540#text words="donderdag 15 april 2024"
theorem wd_ce727f62cc41 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 4 15 3).mpr h) (by decide)
-- fy-wd-b2da77adc5b1 cc=be prov=acts/police-regulation/2024/2024-06-04-15763f20#text words="zaterdag 13 augustus 2024"
theorem wd_b2da77adc5b1 : ¬ ((0 < 2024 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2024 8) ∧ (byYears (2024-1) + start 2024 8 + 13 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2024 8 13 5).mpr h) (by decide)
-- fy-wd-cec45339e6d9 cc=be prov=acts/police-regulation/2024/2024-06-11-19585b50#text words="dinsdag 24 juni 2024"
theorem wd_cec45339e6d9 : ¬ ((0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2024 6) ∧ (byYears (2024-1) + start 2024 6 + 24 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2024 6 24 1).mpr h) (by decide)
-- fy-wd-87fc289d4e47 cc=be prov=acts/police-regulation/2024/2024-08-06-1fbf9bc0#text words="vrijdag 7 september 2024"
theorem wd_87fc289d4e47 : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 9 7 4).mpr h) (by decide)
-- fy-wd-4e6fe501b37b cc=be prov=acts/police-regulation/2025/2025-04-22-6504ff56#text words="zondag 30 juni 2025"
theorem wd_4e6fe501b37b : ¬ ((0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2025 6) ∧ (byYears (2025-1) + start 2025 6 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2025 6 30 6).mpr h) (by decide)
-- fy-wd-f6e1e5e1b42f cc=be prov=acts/police-regulation/2025/2025-07-01-045fb585#text words="maandag 25 augustus 2024"
theorem wd_f6e1e5e1b42f : ¬ ((0 < 2024 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2024 8) ∧ (byYears (2024-1) + start 2024 8 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 8 25 0).mpr h) (by decide)
-- fy-wd-9678e25ea8f8 cc=be prov=acts/police-regulation/2025/2025-09-09-6b25b877#text words="vrijdag 13 september 2025"
theorem wd_9678e25ea8f8 : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 13 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 9 13 4).mpr h) (by decide)
-- fy-wd-6769ce045c55 cc=be prov=acts/police-regulation/2026/2026-01-13-3509c4a2#text words="zaterdag 31 mei 2026"
theorem wd_6769ce045c55 : ¬ ((0 < 2026 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 5) ∧ (byYears (2026-1) + start 2026 5 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 5 31 5).mpr h) (by decide)
-- fy-wd-2f7aab6f18d3 cc=be prov=acts/police-regulation/2026/2026-03-03-2c59f566#art:2 words="maandag 7 april 2026"
theorem wd_2f7aab6f18d3 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 4 7 0).mpr h) (by decide)
-- fy-wd-5ede8f20d9ae cc=be prov=acts/police-regulation/2026/2026-06-16-14dc7630#text words="vrijdag 12 september 2026"
theorem wd_5ede8f20d9ae : ¬ ((0 < 2026 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2026 9) ∧ (byYears (2026-1) + start 2026 9 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 9 12 4).mpr h) (by decide)
-- fy-wd-19d5e40a90ba cc=be prov=acts/police-regulation/2026/2026-06-30-8c7bfaf5#text words="zaterdag 5 september 2025"
theorem wd_19d5e40a90ba : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 9 5 5).mpr h) (by decide)
-- fy-wd-dd5014d20292 cc=pe prov=acts/decreto-de-alcaldia/2009/decreto-de-alcaldia-004-2009-da-mdb#text words="lunes 21 de julio del 2009"
theorem wd_dd5014d20292 : ¬ ((0 < 2009 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2009 7) ∧ (byYears (2009-1) + start 2009 7 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 7 21 0).mpr h) (by decide)
-- fy-wd-b9d1ef12984c cc=pe prov=acts/decreto-de-alcaldia/2023/decreto-de-alcaldia-003-2023-mdclr#text words="lunes 31 de mayo 2023"
theorem wd_b9d1ef12984c : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 5 31 0).mpr h) (by decide)
-- fy-wd-e38ca4fca013 cc=pe prov=acts/ordenanza/2019/ordenanza-429-2019-mdch#text words="viernes 31 de julio de 2019"
theorem wd_e38ca4fca013 : ¬ ((0 < 2019 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 7) ∧ (byYears (2019-1) + start 2019 7 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 7 31 4).mpr h) (by decide)
-- fy-wd-d23440640c26 cc=pe prov=acts/ordenanza/2015/ordenanza-345-mds#text words="lunes 25 de noviembre de 2015"
theorem wd_d23440640c26 : ¬ ((0 < 2015 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2015 11) ∧ (byYears (2015-1) + start 2015 11 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2015 11 25 0).mpr h) (by decide)
-- fy-wd-dcfc7f7b3456 cc=be prov=acts/police-regulation/2022/2022-06-27-4741c170#text words="zaterdag 7 augustus 2022"
theorem wd_dcfc7f7b3456 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 7 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 8 7 5).mpr h) (by decide)
-- fy-wd-e99e2346fa6b cc=pe prov=acts/decreto-de-alcaldia/2023/decreto-de-alcaldia-004-2023-mdsmm#text words="martes 20 de diciembre de 2023"
theorem wd_e99e2346fa6b : ¬ ((0 < 2023 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2023 12) ∧ (byYears (2023-1) + start 2023 12 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 12 20 1).mpr h) (by decide)
-- fy-wd-e263a136c887 cc=be prov=acts/police-regulation/2026/2026-06-15-414f81e4#art:1~2 words="donderdag 16 juli 2025"
theorem wd_e263a136c887 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 7 16 3).mpr h) (by decide)
-- fy-wd-b724f7d9de7b cc=be prov=acts/police-regulation/2026/2026-06-15-414f81e4#art:1~2 words="zondag 19 juli 2025"
theorem wd_b724f7d9de7b : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 19 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2025 7 19 6).mpr h) (by decide)
-- fy-wd-c0491f468288 cc=ch prov=acts/regulation/2004/1.7-1.2#par:14 words="montag, 1. januar 2005"
theorem wd_c0491f468288 : ¬ ((0 < 2005 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2005 1) ∧ (byYears (2005-1) + start 2005 1 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 1 1 0).mpr h) (by decide)
-- fy-wd-8a86225cb640 cc=pe prov=acts/decreto-de-alcaldia/2023/decreto-de-alcaldia-008-2023-mdjm#text words="martes 20 de setiembre de 2023"
theorem wd_8a86225cb640 : ¬ ((0 < 2023 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2023 9) ∧ (byYears (2023-1) + start 2023 9 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 9 20 1).mpr h) (by decide)
-- fy-wd-febc9979f417 cc=pe prov=acts/decreto-de-alcaldia/2017/decreto-de-alcaldia-008-2017-mph#text words="domingo 18 de noviembre de 2017"
theorem wd_febc9979f417 : ¬ ((0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2017 11) ∧ (byYears (2017-1) + start 2017 11 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2017 11 18 6).mpr h) (by decide)
-- fy-wd-1fc5f449d328 cc=be prov=acts/regulation/2024/2024-02-29-04b55ee0#art:1 words="vrijdag 14 april 2024"
theorem wd_1fc5f449d328 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 4 14 4).mpr h) (by decide)
-- fy-wd-390abe2c365b cc=be prov=acts/regulation/2026/2026-01-29-0c58f71a#text words="donderdag 11 juli 2026"
theorem wd_390abe2c365b : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 7 11 3).mpr h) (by decide)
-- fy-wd-36dc480e3539 cc=be prov=acts/police-regulation/2025/2025-06-30-08c5ae57#text words="maandag 11 juni 2025"
theorem wd_36dc480e3539 : ¬ ((0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2025 6) ∧ (byYears (2025-1) + start 2025 6 + 11 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 6 11 0).mpr h) (by decide)
-- fy-wd-64a72d74add5 cc=be prov=acts/regulation/2026/2026-03-25-59a153cc#text words="zaterdag 18 april 2025"
theorem wd_64a72d74add5 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 18 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 4 18 5).mpr h) (by decide)
-- fy-wd-78092f0ea758 cc=pe prov=acts/ordenanza/2019/ordenanza-023-2019-mph-bca#text words="domingo 26 de enero de 2019"
theorem wd_78092f0ea758 : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 26 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2019 1 26 6).mpr h) (by decide)
-- fy-wd-162ab4e2d026 cc=be prov=acts/fee-regulation/2024/2024-10-22-f862b0a0#text words="woensdag 12 januari 2025"
theorem wd_162ab4e2d026 : ¬ ((0 < 2025 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2025 1) ∧ (byYears (2025-1) + start 2025 1 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2025 1 12 2).mpr h) (by decide)
-- fy-wd-c8dbb6b70d06 cc=be prov=acts/police-regulation/2022/2022-05-31-6d67a440#text words="maandag 4 juli 2020"
theorem wd_c8dbb6b70d06 : ¬ ((0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2020 7) ∧ (byYears (2020-1) + start 2020 7 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 7 4 0).mpr h) (by decide)
-- fy-wd-cfa69695db27 cc=be prov=acts/police-regulation/2022/2022-05-31-6d8e6620#text words="zondag 27 juni 2022"
theorem wd_cfa69695db27 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 27 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 6 27 6).mpr h) (by decide)
-- fy-wd-5859f8185f2f cc=be prov=acts/police-regulation/2022/2022-12-31-5878b8d0#art:1 words="zondag 31 december 2022"
theorem wd_5859f8185f2f : ¬ ((0 < 2022 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 12) ∧ (byYears (2022-1) + start 2022 12 + 31 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 12 31 6).mpr h) (by decide)
-- fy-wd-12f74d806ce3 cc=be prov=acts/police-regulation/2022/2022-12-31-5878b8d0#art:1 words="maandag 1 januari 2023"
theorem wd_12f74d806ce3 : ¬ ((0 < 2023 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 1) ∧ (byYears (2023-1) + start 2023 1 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 1 1 0).mpr h) (by decide)
-- fy-wd-e7cf3b78b918 cc=be prov=acts/police-regulation/2022/2022-12-31-5878b8d0#art:1 words="maandag 01 januari 2023"
theorem wd_e7cf3b78b918 : ¬ ((0 < 2023 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 1) ∧ (byYears (2023-1) + start 2023 1 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 1 1 0).mpr h) (by decide)
-- fy-wd-4a2a2127b627 cc=be prov=acts/police-regulation/2023/2023-06-01-3c23ea10#text words="zondag 18 juli 2023"
theorem wd_4a2a2127b627 : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2023 7 18 6).mpr h) (by decide)
-- fy-wd-0d6669f8e1a8 cc=be prov=acts/police-regulation/2026/2026-05-28-d399c449#text words="zondag 21 juni 2025"
theorem wd_0d6669f8e1a8 : ¬ ((0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2025 6) ∧ (byYears (2025-1) + start 2025 6 + 21 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2025 6 21 6).mpr h) (by decide)
-- fy-wd-56442774ea0c cc=be prov=acts/police-regulation/2026/2026-07-09-390ea391#text words="maandag 10 juli 2026"
theorem wd_56442774ea0c : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 7 10 0).mpr h) (by decide)
-- fy-wd-64332eaaea0f cc=be prov=acts/police-regulation/2026/2026-09-17-5b898b53#text words="zaterdag 1 oktober 2026"
theorem wd_64332eaaea0f : ¬ ((0 < 2026 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 10) ∧ (byYears (2026-1) + start 2026 10 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 10 1 5).mpr h) (by decide)
-- fy-wd-e70ed694a3a1 cc=be prov=acts/police-regulation/2026/2026-09-17-5b898b53#text words="zaterdag 2 oktober 2026"
theorem wd_e70ed694a3a1 : ¬ ((0 < 2026 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2026 10) ∧ (byYears (2026-1) + start 2026 10 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 10 2 5).mpr h) (by decide)
-- fy-wd-ed04c36ec2d3 cc=be prov=acts/police-regulation/2021/2021-09-06-23a42170#text words="zaterdag 19 september 2021"
theorem wd_ed04c36ec2d3 : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 19 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2021 9 19 5).mpr h) (by decide)
-- fy-wd-0e237013ebb6 cc=be prov=acts/fee-regulation/2022/2022-05-19-e45d7e40#art:2 words="zondag 27 november 2021"
theorem wd_0e237013ebb6 : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 27 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2021 11 27 6).mpr h) (by decide)
-- fy-wd-8c74f42c27d1 cc=be prov=acts/police-regulation/2022/2022-11-21-446e68e0#text words="vrijdag 16 december 2020"
theorem wd_8c74f42c27d1 : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 12 16 4).mpr h) (by decide)
-- fy-wd-fd4ff9534252 cc=be prov=acts/police-regulation/2024/2024-12-09-ed9094d0#text words="zaterdag 04 januari 2024"
theorem wd_fd4ff9534252 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 4 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2024 1 4 5).mpr h) (by decide)
-- fy-wd-f65cff8183f3 cc=be prov=acts/police-regulation/2024/2024-12-09-ed9094d0#text words="zondag 05 januari 2024"
theorem wd_f65cff8183f3 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 5 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 1 5 6).mpr h) (by decide)
-- fy-wd-412f18ce2480 cc=be prov=acts/police-regulation/2025/2025-07-14-fc678ef1#text words="zondag 07 september 2024"
theorem wd_412f18ce2480 : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 7 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 9 7 6).mpr h) (by decide)
-- fy-wd-5bedee0916b3 cc=be prov=acts/police-regulation/2025/2025-08-25-dad38391#text words="zondag 14 september 2022"
theorem wd_5bedee0916b3 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 9 14 6).mpr h) (by decide)
-- fy-wd-2ebaa577cd26 cc=be prov=acts/police-regulation/2025/2025-10-06-de612499#text words="zaterdag 11 november 2025"
theorem wd_2ebaa577cd26 : ¬ ((0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2025 11) ∧ (byYears (2025-1) + start 2025 11 + 11 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 11 11 5).mpr h) (by decide)
-- fy-wd-e22fe16da7c2 cc=be prov=acts/police-regulation/2023/2023-02-24-08897f60#text words="maandag 3 maart 2023"
theorem wd_e22fe16da7c2 : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 3 3 0).mpr h) (by decide)
-- fy-wd-5cfeba71145a cc=be prov=acts/police-regulation/2023/2023-04-28-cfea6930#text words="dinsdag 17 mei 2023"
theorem wd_5cfeba71145a : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 17 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 5 17 1).mpr h) (by decide)
-- fy-wd-3a3419b06fda cc=be prov=acts/police-regulation/2024/2024-06-21-ac7ce450#text words="zaterdag 24 augustus 2023"
theorem wd_3a3419b06fda : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 24 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 8 24 5).mpr h) (by decide)
-- fy-wd-4d9178c6796d cc=be prov=acts/police-regulation/2024/2024-06-21-ac7ce450#text words="maandag 23 september 2021"
theorem wd_4d9178c6796d : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 9 23 0).mpr h) (by decide)
-- fy-wd-f067f631b3ee cc=be prov=acts/police-regulation/2021/2021-09-03-810e66a0#art:1 words="zaterdag 14 september 2021"
theorem wd_f067f631b3ee : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2021 9 14 5).mpr h) (by decide)
-- fy-wd-5a1444c65513 cc=be prov=acts/police-regulation/2021/2021-09-24-83bee0a0#art:1 words="dinsdag 29 september 2021"
theorem wd_5a1444c65513 : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 29 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 9 29 1).mpr h) (by decide)
-- fy-wd-c00fc367e66c cc=es prov=acts/reglamento/2025/2025-11-12-bop-huesca-214-5127#text words="martes\n6 de enero de 2025"
theorem wd_c00fc367e66c : ¬ ((0 < 2025 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2025 1) ∧ (byYears (2025-1) + start 2025 1 + 6 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 1 6 1).mpr h) (by decide)
-- fy-wd-2c65b67c073d cc=be prov=acts/police-regulation/2022/2022-07-14-e538d640#art:2 words="zaterdag 14 augustus 2022"
theorem wd_2c65b67c073d : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 8 14 5).mpr h) (by decide)
-- fy-wd-0066163f4398 cc=be prov=acts/police-regulation/2022/2022-07-14-e538d640#art:2 words="zondag 15 augustus 2022"
theorem wd_0066163f4398 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 15 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 8 15 6).mpr h) (by decide)
-- fy-wd-97ed03445823 cc=be prov=acts/police-regulation/2026/2026-03-16-317e5295#text words="zaterdag 1 maart 2026"
theorem wd_97ed03445823 : ¬ ((0 < 2026 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 3) ∧ (byYears (2026-1) + start 2026 3 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 3 1 5).mpr h) (by decide)
-- fy-wd-622514a9adeb cc=be prov=acts/police-regulation/2025/2025-02-17-6c85f180#art:1 words="dinsdag 31 maart 2025"
theorem wd_622514a9adeb : ¬ ((0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 3) ∧ (byYears (2025-1) + start 2025 3 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 3 31 1).mpr h) (by decide)
-- fy-wd-c0f9a58a0e5c cc=be prov=acts/police-regulation/2025/2025-09-01-24a1b9b1#art:4 words="zondag 07 september 2024"
theorem wd_c0f9a58a0e5c : ¬ ((0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2024 9) ∧ (byYears (2024-1) + start 2024 9 + 7 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 9 7 6).mpr h) (by decide)
-- fy-wd-f785d9b28c5b cc=be prov=acts/police-regulation/2026/2026-04-08-1e985138#art:1 words="vrijdag 9 mei 2026"
theorem wd_f785d9b28c5b : ¬ ((0 < 2026 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2026 5) ∧ (byYears (2026-1) + start 2026 5 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 5 9 4).mpr h) (by decide)
-- fy-wd-a7c62fa7268e cc=be prov=acts/police-regulation/2026/2026-04-08-1e985138#art:3 words="vrijdag 9 mei 2026"
theorem wd_a7c62fa7268e : ¬ ((0 < 2026 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2026 5) ∧ (byYears (2026-1) + start 2026 5 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 5 9 4).mpr h) (by decide)
-- fy-wd-704e580de533 cc=be prov=acts/police-regulation/2026/2026-06-29-b4f10f6d#art:3 words="maandag 28 september 2025"
theorem wd_704e580de533 : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 28 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 9 28 0).mpr h) (by decide)
-- fy-wd-c4c8f93eadaa cc=be prov=acts/police-regulation/2021/2021-11-22-fe6745b0#text words="maandag 16 november 2021"
theorem wd_c4c8f93eadaa : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 11 16 0).mpr h) (by decide)
-- fy-wd-d01ed4094dba cc=be prov=acts/police-regulation/2021/2021-12-20-d9bdbe60#text words="vrijdag 14 januari 2021"
theorem wd_d01ed4094dba : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 1 14 4).mpr h) (by decide)
-- fy-wd-f0f00f6a5aba cc=be prov=acts/police-regulation/2021/2021-12-20-d9bdbe60#text words="vrijdag 11 februari 2021"
theorem wd_f0f00f6a5aba : ¬ ((0 < 2021 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2021 2) ∧ (byYears (2021-1) + start 2021 2 + 11 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 2 11 4).mpr h) (by decide)
-- fy-wd-d5c8112c3e7c cc=be prov=acts/police-regulation/2022/2022-04-25-daf88850#text words="zaterdag 10 juli 2022"
theorem wd_d5c8112c3e7c : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 10 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 7 10 5).mpr h) (by decide)
-- fy-wd-46f33fe83ca1 cc=be prov=acts/police-regulation/2022/2022-04-25-daf88850#text words="zaterdag 17 juli 2022"
theorem wd_46f33fe83ca1 : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 17 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 7 17 5).mpr h) (by decide)
-- fy-wd-3bb7af31b858 cc=be prov=acts/police-regulation/2022/2022-04-25-daf88850#text words="dinsdag 08 mei 2022"
theorem wd_3bb7af31b858 : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 8 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 5 8 1).mpr h) (by decide)
-- fy-wd-1a541fda1d7c cc=be prov=acts/police-regulation/2023/2023-03-27-0a742440#text words="zondag 07 mei 2022"
theorem wd_1a541fda1d7c : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 7 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 5 7 6).mpr h) (by decide)
-- fy-wd-a1e239aca846 cc=be prov=acts/police-regulation/2023/2023-03-27-0a742440#text words="zaterdag 11 augustus 2023"
theorem wd_a1e239aca846 : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 11 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 8 11 5).mpr h) (by decide)
-- fy-wd-7ec04e7bf744 cc=be prov=acts/police-regulation/2023/2023-03-27-0a742440#text words="zondag 12 augustus 2023"
theorem wd_7ec04e7bf744 : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 12 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2023 8 12 6).mpr h) (by decide)
-- fy-wd-b4dc71d932ce cc=be prov=acts/police-regulation/2023/2023-04-25-249b8bb0#text words="zaterdag 02 juni 2023"
theorem wd_b4dc71d932ce : ¬ ((0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2023 6) ∧ (byYears (2023-1) + start 2023 6 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 6 2 5).mpr h) (by decide)
-- fy-wd-9a377be82ffc cc=be prov=acts/police-regulation/2023/2023-04-25-249b8bb0#text words="zondag 07 mei 2022"
theorem wd_9a377be82ffc : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 7 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 5 7 6).mpr h) (by decide)
-- fy-wd-c64fea7809c7 cc=be prov=acts/police-regulation/2023/2023-05-22-0453d7e0#text words="vrijdag 26 april 2023"
theorem wd_c64fea7809c7 : ¬ ((0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2023 4) ∧ (byYears (2023-1) + start 2023 4 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 4 26 4).mpr h) (by decide)
-- fy-wd-ab5ab64c058e cc=be prov=acts/police-regulation/2023/2023-06-26-234ff8e0#text words="maandag 03 juli 2022"
theorem wd_ab5ab64c058e : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 7 3 0).mpr h) (by decide)
-- fy-wd-0710d5dfd7c1 cc=be prov=acts/police-regulation/2023/2023-06-26-234ff8e0#text words="zaterdag 07 juli 2023"
theorem wd_0710d5dfd7c1 : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 7 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 7 7 5).mpr h) (by decide)
-- fy-wd-fdce79cdeb54 cc=be prov=acts/police-regulation/2023/2023-06-26-234ff8e0#text words="maandag 09 juli 2023"
theorem wd_fdce79cdeb54 : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 7 9 0).mpr h) (by decide)
-- fy-wd-3c5168513a25 cc=be prov=acts/police-regulation/2023/2023-06-26-234ff8e0#text words="zondag 2 juli 2022"
theorem wd_3c5168513a25 : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 2 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 7 2 6).mpr h) (by decide)
-- fy-wd-dd52607c127a cc=be prov=acts/police-regulation/2023/2023-06-26-234ff8e0#text words="donderdag 1 juli 2023"
theorem wd_dd52607c127a : ¬ ((0 < 2023 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 7) ∧ (byYears (2023-1) + start 2023 7 + 1 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 7 1 3).mpr h) (by decide)
-- fy-wd-f98ee088fa87 cc=be prov=acts/police-regulation/2023/2023-08-28-fd9305c0#text words="maandag 03 september 2023"
theorem wd_f98ee088fa87 : ¬ ((0 < 2023 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2023 9) ∧ (byYears (2023-1) + start 2023 9 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 9 3 0).mpr h) (by decide)
-- fy-wd-f7b0f6806ede cc=be prov=acts/police-regulation/2024/2024-05-27-11e337c0#text words="maandag 17 juni 2023"
theorem wd_f7b0f6806ede : ¬ ((0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2023 6) ∧ (byYears (2023-1) + start 2023 6 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 6 17 0).mpr h) (by decide)
-- fy-wd-7fe16c7f815e cc=be prov=acts/police-regulation/2024/2024-05-27-11e337c0#text words="zondag 09 juni 2023"
theorem wd_7fe16c7f815e : ¬ ((0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2023 6) ∧ (byYears (2023-1) + start 2023 6 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2023 6 9 6).mpr h) (by decide)
-- fy-wd-fdd7ab48d22d cc=be prov=acts/police-regulation/2024/2024-06-24-0fd2a740#text words="zondag 29 juni 2024"
theorem wd_fdd7ab48d22d : ¬ ((0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2024 6) ∧ (byYears (2024-1) + start 2024 6 + 29 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 6 29 6).mpr h) (by decide)
-- fy-wd-1b01bacb81a8 cc=be prov=acts/police-regulation/2024/2024-08-26-29f1d150#text words="maandag 02 augustus 2024"
theorem wd_1b01bacb81a8 : ¬ ((0 < 2024 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2024 8) ∧ (byYears (2024-1) + start 2024 8 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 8 2 0).mpr h) (by decide)
-- fy-wd-b44721b6701b cc=be prov=acts/police-regulation/2024/2024-10-21-8eb2bba0#text words="woensdag 01 november 2024"
theorem wd_b44721b6701b : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 11 1 2).mpr h) (by decide)
-- fy-wd-b1b661749914 cc=be prov=acts/police-regulation/2025/2025-01-27-0a7f19cd#text words="donderdag 30 januari 2024"
theorem wd_b1b661749914 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 1 30 3).mpr h) (by decide)
-- fy-wd-42d2dc2c7d91 cc=es prov=acts/reglamento/2024/2024-09-02-bop-huesca-169-4458#text words="domingo 6 de\nabril de 2024"
theorem wd_42d2dc2c7d91 : ¬ ((0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2024 4) ∧ (byYears (2024-1) + start 2024 4 + 6 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 4 6 6).mpr h) (by decide)
-- fy-wd-22ea08eb9923 cc=nl prov=acts/verkeersbesluit/2026/prb-2026-1682#text words="zondag 31 mei 2028"
theorem wd_22ea08eb9923 : ¬ ((0 < 2028 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2028 5) ∧ (byYears (2028-1) + start 2028 5 + 31 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2028 5 31 6).mpr h) (by decide)
-- fy-wd-ff0dc6ff64d1 cc=be prov=acts/police-regulation/2026/2026-08-31-005448ea#text words="zaterdag 6 september 2026"
theorem wd_ff0dc6ff64d1 : ¬ ((0 < 2026 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2026 9) ∧ (byYears (2026-1) + start 2026 9 + 6 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 9 6 5).mpr h) (by decide)
-- fy-wd-da4cc279930c cc=be prov=acts/police-regulation/2023/2023-02-20-d71b9180#text words="zaterdag 14 mei 2023"
theorem wd_da4cc279930c : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 5 14 5).mpr h) (by decide)
-- fy-wd-7efb448a118f cc=be prov=acts/police-regulation/2024/2024-02-09-2ab61340#text words="donderdag 22 februari 2022"
theorem wd_7efb448a118f : ¬ ((0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2022 2) ∧ (byYears (2022-1) + start 2022 2 + 22 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 2 22 3).mpr h) (by decide)
-- fy-wd-61bd93984dd5 cc=fr prov=acts/arrete/2026/e12d141d-7be7-4c8e-88c0-931d993b1fb6#text words="jeudi 9 janvier 2026"
theorem wd_61bd93984dd5 : ¬ ((0 < 2026 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2026 1) ∧ (byYears (2026-1) + start 2026 1 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 1 9 3).mpr h) (by decide)
-- fy-wd-e50225f4fe25 cc=pe prov=acts/ordenanza/2026/ordenanza-03-gra-cr#text words="jueves 04 de mayo de 2026"
theorem wd_e50225f4fe25 : ¬ ((0 < 2026 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2026 5) ∧ (byYears (2026-1) + start 2026 5 + 4 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 5 4 3).mpr h) (by decide)
-- fy-wd-fc997881def0 cc=be prov=acts/police-regulation/2022/2022-10-24-d27531c0#text words="donderdag 11 november 2022"
theorem wd_fc997881def0 : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 11 11 3).mpr h) (by decide)
-- fy-wd-4ffa5c5cc58e cc=be prov=acts/police-regulation/2022/2022-10-24-d27531c0#text words="vrijdag 12 november 2022"
theorem wd_4ffa5c5cc58e : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 11 12 4).mpr h) (by decide)
-- fy-wd-576a1c58d88c cc=pe prov=acts/ordenanza/2010/ordenanza-06-2010-c-mdv#text words="jueves, 30 de noviembre del 2010"
theorem wd_576a1c58d88c : ¬ ((0 < 2010 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2010 11) ∧ (byYears (2010-1) + start 2010 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2010 11 30 3).mpr h) (by decide)
-- fy-wd-14fdf72e3ea3 cc=be prov=acts/police-regulation/2022/2022-06-27-f8ea1a50#text words="woensdag 27 juli 2229"
theorem wd_14fdf72e3ea3 : ¬ ((0 < 2229 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2229 7) ∧ (byYears (2229-1) + start 2229 7 + 27 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2229 7 27 2).mpr h) (by decide)
-- fy-wd-2bc3ca62dc71 cc=be prov=acts/police-regulation/2025/2025-06-16-d9d1caba#text words="zaterdag 25 juni 2025"
theorem wd_2bc3ca62dc71 : ¬ ((0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2025 6) ∧ (byYears (2025-1) + start 2025 6 + 25 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 6 25 5).mpr h) (by decide)
-- fy-wd-c6a275ae89c7 cc=nl prov=acts/besluit-algemene-strekking/2026/gmb-2026-288#text words="vrijdag 13 maart 2025"
theorem wd_c6a275ae89c7 : ¬ ((0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2025 3) ∧ (byYears (2025-1) + start 2025 3 + 13 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 3 13 4).mpr h) (by decide)
-- fy-wd-a22af6e31a05 cc=be prov=acts/police-regulation/2022/2022-06-09-f84c0da0#text words="zaterdag 8 juli 2022"
theorem wd_a22af6e31a05 : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2022 7 8 5).mpr h) (by decide)
-- fy-wd-7b07bf2579c0 cc=pe prov=acts/ordenanza/2025/ordenanza-008-2025-cr-grm#text words="viernes 22 de diciembre del 2025"
theorem wd_7b07bf2579c0 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 12 22 4).mpr h) (by decide)
-- fy-wd-188953fd94fe cc=pk prov=acts/order/2022/1089#text words="friday, 21st july 2022"
theorem wd_188953fd94fe : ¬ ((0 < 2022 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2022 7) ∧ (byYears (2022-1) + start 2022 7 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 7 21 4).mpr h) (by decide)
end FY.Scan
