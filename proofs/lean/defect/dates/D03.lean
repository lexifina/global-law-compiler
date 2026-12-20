-- proof-id: pf-03009a8d5955
import Week
-- formal-yield 17 Dec 2026: defect theorems for confirmed errors found first by scripts (proved_by, never found_by).
-- Each states that the printed date words cannot be right, and follows from the proved general theorem `weekday` or `calendar`.
namespace FY.D03
-- key=a217367f7757d38ea218f1987238 cc=fr act=1996/03/arrete-1996-03-08-374823 words="lundi 29 mars 1996"
theorem wd_6b580feaa982226b : ¬ ((0 < 1996 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1996 3) ∧ (byYears (1996-1) + start 1996 3 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1996 3 29 0).mpr h) (by decide)
-- key=2c8fb38f96b4dc1c1aa48bf536ce cc=mg act=arretes/2006/20033-2006-fixant-les-dates-des-examens-et-concours-relevant words="vendredi 30 mai 2007"
theorem wd_7d815760f5ae6028 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 5 30 4).mpr h) (by decide)
-- key=33a0f4c5e8f3777fd8441d58ae8b cc=mg act=arretes/2006/18411-2006-portant-ouverture-d-un-concours-professionnel-et words="Samedi 05 Janvier 2007"
theorem wd_4fc02aad1267d331 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2007 1 5 5).mpr h) (by decide)
-- key=22a51a0512725409024ed8b2cc5d cc=it act=acts/legge-regionale/1999/9 words="31 novembre 1977"
theorem cal_6db90545850e7c2e : ¬ (0 < 1977 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1977 11) :=
  fun h => absurd ((calendar 1977 11 31).mpr h) (by decide)
-- key=4e17e00e18f5141c251c3d68c156 cc=in act=states/meghalaya/gazette/2025/10/23/meghalaya-i words="31st November, 2024"
theorem cal_04b518816542d945 : ¬ (0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 11) :=
  fun h => absurd ((calendar 2024 11 31).mpr h) (by decide)
-- key=990de9485330f37be64fd2a6b685 cc=nl act=acts/s-gravenhage/regeling/undated/regeling-2026-CVDR758904 words="31 april 2030"
theorem cal_e1ce9398bceef2c7 : ¬ (0 < 2030 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2030 4) :=
  fun h => absurd ((calendar 2030 4 31).mpr h) (by decide)
-- key=74d1c0b053a318e3c83adaedd28e cc=fr act=2020/02/arrete-2020-02-03-559206 words="vendredi 29 avril 2020"
theorem wd_c968bee53729c21b : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 4 29 4).mpr h) (by decide)
-- key=34c5e69a94a2c7486b5a71b2d356 cc=fr act=2024/12/arrete-2024-12-20-830456 words="mercredi 8 janvier 2024"
theorem wd_cd916c3c7e0840f1 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 1 8 2).mpr h) (by decide)
-- key=62e28a5651d15663362701f2b471 cc=fr act=2017/02/decret-2017-194-053325 words="31 juin 2016"
theorem cal_5bcad9fbf867d6cb : ¬ (0 < 2016 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 6) :=
  fun h => absurd ((calendar 2016 6 31).mpr h) (by decide)
-- key=1955ac9e1054ed1f7fc9077a7da6 cc=fr act=2023/01/arrete-2023-01-16-008082 words="mardi 8 mars 2023"
theorem wd_a7aae7c9ce4f2ca3 : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 8 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 3 8 1).mpr h) (by decide)
-- key=23c1fedb7f498106420c2a4d1c85 cc=cm act=lois/2013/2013-004 words="lundi 09 avril 2013"
theorem wd_78a3e472ed373f56 : ¬ ((0 < 2013 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2013 4) ∧ (byYears (2013-1) + start 2013 4 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 4 9 0).mpr h) (by decide)
-- key=cc098ec9af6d44dbcd408930ec80 cc=fr act=textes/decret/2015/decret-2015-1877 words="31 novembre 2017"
theorem cal_f81eaaa7bdc59770 : ¬ (0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 11) :=
  fun h => absurd ((calendar 2017 11 31).mpr h) (by decide)
-- key=f22c1bf5027cf3231a41dd4f7a20 cc=mx act=ley/2014/489 words="31 de junio de 2012"
theorem cal_bd15d2ecb1d9b26a : ¬ (0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 6) :=
  fun h => absurd ((calendar 2012 6 31).mpr h) (by decide)
-- key=8ee66a3ab4771e2233faf8a00f0a cc=fr act=2025/04/arrete-2025-04-22-508236 words="mardi 5 novembre 2025"
theorem wd_a98016eddcccfee2 : ¬ ((0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 11) ∧ (byYears (2025-1) + start 2025 11 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 11 5 1).mpr h) (by decide)
-- key=40cd6d5f3848420d2802d850eafe cc=cr act=municipal/san-jose/1998/reforma-reglamento-de-evaluacion-del-desempeno-e-incentivos words="31 de noviembre de 1997"
theorem cal_4a25821ed777cb28 : ¬ (0 < 1997 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1997 11) :=
  fun h => absurd ((calendar 1997 11 31).mpr h) (by decide)
-- key=0a0cfdc400d5037c683084dec1a9 cc=fr act=2010/07/arrete-2010-06-30-451214 words="jeudi 5 octobre 2010"
theorem wd_70ebb65be5f411ab : ¬ ((0 < 2010 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2010 10) ∧ (byYears (2010-1) + start 2010 10 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2010 10 5 3).mpr h) (by decide)
-- key=927572271bbdea47a64d91320cb2 cc=fr act=2008/11/arrete-2008-10-30-766033 words="jeudi 5 février 2008"
theorem wd_6b18402ec34a1f22 : ¬ ((0 < 2008 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2008 2) ∧ (byYears (2008-1) + start 2008 2 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2008 2 5 3).mpr h) (by decide)
-- key=f67650d84b7d3240b145457bac94 cc=fr act=textes/arrete/1995/arrete-1995-08-04-619279 words="mardi 18 octobre 1995"
theorem wd_c7b0511c0a0a971b : ¬ ((0 < 1995 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1995 10) ∧ (byYears (1995-1) + start 1995 10 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1995 10 18 1).mpr h) (by decide)
-- key=a2fed3860b8796bee4df836e01fa cc=be act=decr/1994/07-06-1000738/text words="31 juni 1990"
theorem cal_2d53fb0c6147f678 : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=0aa3e62fd563e96b4c7399856f39 cc=fr act=2021/07/arrete-2021-07-22-877018 words="jeudi 20 octobre 2021"
theorem wd_6257c002e1c91b95 : ¬ ((0 < 2021 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2021 10) ∧ (byYears (2021-1) + start 2021 10 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 10 20 3).mpr h) (by decide)
-- key=d4c95ba18c654e5be1e89cffd3b6 cc=fr act=2020/04/arrete-2020-04-23-828807 words="mardi 7 juillet 2021"
theorem wd_1f8e30b69e41c946 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 7 7 1).mpr h) (by decide)
-- key=b47a7308628410812290ad476ece cc=it act=normativa/decreto-legge/2008/200 words="31 GIUGNO 1893"
theorem cal_658bb1fb34e9b8b1 : ¬ (0 < 1893 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1893 6) :=
  fun h => absurd ((calendar 1893 6 31).mpr h) (by decide)
-- key=1eb0ac0433e0a4225b7f6979c3b7 cc=fr act=2013/09/arrete-2013-09-11-988292 words="mercredi 4 juin 2013"
theorem wd_b414f8513a9a3ada : ¬ ((0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2013 6) ∧ (byYears (2013-1) + start 2013 6 + 4 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 6 4 2).mpr h) (by decide)
-- key=4e18ea9c9d14421c4a81f27f8435 cc=fr act=2026/08/arrete-2026-08-24-754572 words="jeudi 3 novembre 2026"
theorem wd_37b1dca2a67476f1 : ¬ ((0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 11) ∧ (byYears (2026-1) + start 2026 11 + 3 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 11 3 3).mpr h) (by decide)
-- key=97191ba14f8f8a9ea08eff0b7f9a cc=tg act=decisions/2025/126-25-anac-dg-portant-amendement-du-reglement-aeronautique-national-togola words="31 juin 2015"
theorem cal_cbf35674b0b21bea : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=74edb0f7fdb68116369ade11ec26 cc=be act=arrete/french-community/2009/2009029278 words="31 avril 2004"
theorem cal_c9ad15802154df58 : ¬ (0 < 2004 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 4) :=
  fun h => absurd ((calendar 2004 4 31).mpr h) (by decide)
-- key=5b7e637e048d3422e915d7cd2752 cc=br act=acts/lei-ordinaria/2025/7473 words="31 de junho de 1994"
theorem cal_463eefc4a5dbaaa1 : ¬ (0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1994 6) :=
  fun h => absurd ((calendar 1994 6 31).mpr h) (by decide)
-- key=0dbe4dd431f740a5f09c0700c14c cc=it act=normativa/dpr/1960/1098 words="31 novembre 1924"
theorem cal_5016e27810e03ee5 : ¬ (0 < 1924 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1924 11) :=
  fun h => absurd ((calendar 1924 11 31).mpr h) (by decide)
-- key=38fffdd320dd2501da29ccb5b8b3 cc=ga act=decrets/1997/01/68-pr-midsm-portant-convocation-du-college-electoral-pour-le words="dimanche 12 janvier 1996"
theorem wd_40bc4f1f3441275e : ¬ ((0 < 1996 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1996 1) ∧ (byYears (1996-1) + start 1996 1 + 12 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1996 1 12 6).mpr h) (by decide)
-- key=dbb207bc04db703101e87d281188 cc=fr act=2020/12/arrete-2020-12-08-658183 words="mercredi 30 mars 2021"
theorem wd_5d2319cdd5b13568 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 3 30 2).mpr h) (by decide)
-- key=c90a3544c6ef0d546b4f63f50735 cc=fr act=2020/10/arrete-2020-09-22-421109 words="jeudi 7 mai 2021"
theorem wd_6ca1516466271852 : ¬ ((0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2021 5) ∧ (byYears (2021-1) + start 2021 5 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 5 7 3).mpr h) (by decide)
-- key=6ee2025a6120bd2489f9593374ac cc=fr act=textes/arrete/2007/arrete-2007-06-26-056704 words="lundi 25 octobre 2007"
theorem wd_9b5aaa41aba9e38c : ¬ ((0 < 2007 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2007 10) ∧ (byYears (2007-1) + start 2007 10 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 10 25 0).mpr h) (by decide)
-- key=b9b595699f9eac45470c703b2362 cc=fr act=2024/01/arrete-2024-01-08-911101 words="vendredi 23 février 2023"
theorem wd_39ea904963098f11 : ¬ ((0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2023 2) ∧ (byYears (2023-1) + start 2023 2 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 2 23 4).mpr h) (by decide)
-- key=30c3b5ec947d264671cb53f7be77 cc=sn act=decrets/2010/decret-2010-799 words="31 novembre 1942"
theorem cal_3274ec422bd780e8 : ¬ (0 < 1942 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1942 11) :=
  fun h => absurd ((calendar 1942 11 31).mpr h) (by decide)
-- key=487d757963a6989fb5f325834048 cc=mg act=arretes/2021/15050-2021-fixant-les-calendriers-scolaires-2021-2022 words="Vendredi 29 décembre 2021"
theorem wd_1f7cc7ec21ca2187 : ¬ ((0 < 2021 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2021 12) ∧ (byYears (2021-1) + start 2021 12 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 12 29 4).mpr h) (by decide)
-- key=89bd5ed8f56931576fe6e1c06622 cc=fr act=2024/06/arrete-2024-05-27-665957 words="31 juin 2024"
theorem cal_3462df3374654bb8 : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=73d3b5227dd01a181b66c5b1b66f cc=in act=states/haryana/gazette/2024/10/08/haryana-extra-ordinary-no-434-har-la-2024-1 words="SUNDAY, OCTOBER 8, 2024"
theorem wd_8c270e84e93020c5 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 8 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 10 8 6).mpr h) (by decide)
-- key=e6d5a1d11c07a49b6f4177c229db cc=br act=lei/1921/lei-4230-de-1920 words="31 de junho de 1913"
theorem cal_6322746f9897e92a : ¬ (0 < 1913 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1913 6) :=
  fun h => absurd ((calendar 1913 6 31).mpr h) (by decide)
-- key=033de9d9dac16be444708558470f cc=it act=normativa/dpr/1949/1151 words="31 settembre 1938"
theorem cal_459adc7ef8503ad8 : ¬ (0 < 1938 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1938 9) :=
  fun h => absurd ((calendar 1938 9 31).mpr h) (by decide)
-- key=58994fa0868a6932375c504c52fd cc=fr act=2021/12/arrete-2021-12-09-501096 words="jeudi 16 février 2022"
theorem wd_03e088d9e2d4f596 : ¬ ((0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2022 2) ∧ (byYears (2022-1) + start 2022 2 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 2 16 3).mpr h) (by decide)
-- key=975e6943dc8f64b43738962b749c cc=ro act=ordin/economie/1999/6 words="31 iunie 1999"
theorem cal_a3d33627845c8567 : ¬ (0 < 1999 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 6) :=
  fun h => absurd ((calendar 1999 6 31).mpr h) (by decide)
-- key=9aa160e05a8557c2c4fcad9c44fe cc=is act=stjornartidindi/reglugerdir/2021/0000-0999/0879-um-breytingu-a-reglugerd-nr-830-2011-um-ok words="31. nóvember 2021"
theorem cal_0af69c19158e7639 : ¬ (0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 11) :=
  fun h => absurd ((calendar 2021 11 31).mpr h) (by decide)
-- key=a56a97084d530b3aad3c9c4b5c0a cc=fr act=2024/10/arrete-2024-10-21-395313 words="lundi 19 mai 2024"
theorem wd_ca643944d5755850 : ¬ ((0 < 2024 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2024 5) ∧ (byYears (2024-1) + start 2024 5 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 5 19 0).mpr h) (by decide)
-- key=7fa9acbcae239bc3c5b434bd28f2 cc=fr act=2025/10/arrete-2025-10-22-422344 words="vendredi 29 avril 2026"
theorem wd_67689853b867e6b6 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 29 4).mpr h) (by decide)
-- key=e6ee50c148e86da614e57a89d64c cc=fr act=2002/03/arrete-2002-02-26-403669 words="31 septembre 1977"
theorem cal_06af8852e67e9c6b : ¬ (0 < 1977 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1977 9) :=
  fun h => absurd ((calendar 1977 9 31).mpr h) (by decide)
-- key=8865a0a4497e4769c08263821c86 cc=sb act=regulations/2020/emergency-powers-covid-19-no-3-regulations-2020-legal-notice-ln0141 words="Friday, 10th September, 2020"
theorem wd_7749427f63f61905 : ¬ ((0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2020 9) ∧ (byYears (2020-1) + start 2020 9 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 9 10 4).mpr h) (by decide)
-- key=6401fe2f5b1fe00c0234c688f31c cc=ml act=decrets/2007/2007-039-portant-convocation-du-college-electoral-et words="vendredi 29 juillet 2007"
theorem wd_5a98bea7cb9c3e37 : ¬ ((0 < 2007 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2007 7) ∧ (byYears (2007-1) + start 2007 7 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 7 29 4).mpr h) (by decide)
-- key=f982ee1bb9e441399ff71ebc8a3a cc=fr act=2022/12/arrete-2022-12-16-772614 words="vendredi 3 février 2022"
theorem wd_3fba1c80a120f8d2 : ¬ ((0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2022 2) ∧ (byYears (2022-1) + start 2022 2 + 3 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 2 3 4).mpr h) (by decide)
-- key=0948bbd1113ac88e21e88b15d8a8 cc=it act=normativa/dpr/1964/1675 words="31 settembre 1964"
theorem cal_a206b15fdae8ec01 : ¬ (0 < 1964 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1964 9) :=
  fun h => absurd ((calendar 1964 9 31).mpr h) (by decide)
-- key=39b56487d5716f2f7c454041c64c cc=fr act=1994/12/arrete-1994-11-23-367568 words="31 septembre 1988"
theorem cal_c09f8a156c5bd7dc : ¬ (0 < 1988 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1988 9) :=
  fun h => absurd ((calendar 1988 9 31).mpr h) (by decide)
-- key=20a25d302ef5a32ac5e4471c372e cc=ga act=decrets/1973/10/1279-pr-mdn-portant-statut-des-auxiliaires-feminines-non words="29 février 1969"
theorem cal_45b12eedb44ed1e3 : ¬ (0 < 1969 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1969 2) :=
  fun h => absurd ((calendar 1969 2 29).mpr h) (by decide)
-- key=55d149b1b8d6651536e54f0f7286 cc=mg act=arretes/2006/16121-2006-portant-ouverture-et-organisation-du-concours-d words="jeudi 31 octobre 2006"
theorem wd_13cda882b76cf40e : ¬ ((0 < 2006 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 10) ∧ (byYears (2006-1) + start 2006 10 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 10 31 3).mpr h) (by decide)
-- key=03c3002e596736cb17542fca1c85 cc=fr act=2022/03/arrete-2022-03-11-373304 words="vendredi 10 juin 2021"
theorem wd_60732c126ea12dc1 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 6 10 4).mpr h) (by decide)
-- key=813affc7c1a8f01c10728764afca cc=fr act=2012/07/arrete-2012-06-27-162469 words="vendredi 2 novembre 2011"
theorem wd_48b999bb37554298 : ¬ ((0 < 2011 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 11) ∧ (byYears (2011-1) + start 2011 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 11 2 4).mpr h) (by decide)
-- key=5593264a1fd7da7b8c16db62e640 cc=pa act=leyes/2015/0053-regula-carrera-judicial words="31 de junio de 2016"
theorem cal_e3964e2d07dc6d2f : ¬ (0 < 2016 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 6) :=
  fun h => absurd ((calendar 2016 6 31).mpr h) (by decide)
-- key=01845ab88fb0e5446695584aebee cc=ga act=ordonnances/1965/7-du-registre-des-ordonnances-tenu-conformement-a words="jeudi 5 août 1963"
theorem wd_5e042980cf352084 : ¬ ((0 < 1963 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1963 8) ∧ (byYears (1963-1) + start 1963 8 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1963 8 5 3).mpr h) (by decide)
-- key=79364bc3daee0b84df6fa6b252b1 cc=sn act=decrets/2010/decret-2010-494 words="31 septembre 1957"
theorem cal_17107c0b754f35b5 : ¬ (0 < 1957 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1957 9) :=
  fun h => absurd ((calendar 1957 9 31).mpr h) (by decide)
-- key=6844dcb42c0dbf4dcdbc905625b1 cc=bj act=decrets/2003/2003-369-portant-transmission-a-i-assemblee-nationale-pour words="31 Avril 2030"
theorem cal_54a9f84912bca6d3 : ¬ (0 < 2030 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2030 4) :=
  fun h => absurd ((calendar 2030 4 31).mpr h) (by decide)
-- key=1ca62bf3b4e2d5c70160dbcf2f21 cc=cr act=municipal/tilaran/2016/reglamento-para-la-organizacion-y-funcionamiento-del-mercado words="31 de abril del 2016"
theorem cal_56debd5e197ad03b : ¬ (0 < 2016 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 4) :=
  fun h => absurd ((calendar 2016 4 31).mpr h) (by decide)
-- key=9a71f0e8d20b58da0d2bd7406234 cc=mg act=decrets/2023/2023-865-fixant-les-modalites-d-organisation-de-l-election words="samedi 05 novembre 2023"
theorem wd_b0b6bcaa29ee8691 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 11 5 5).mpr h) (by decide)
-- key=917db103dd25760953c0b9ab165f cc=fr act=2011/04/arrete-2011-04-19-915639 words="mardi 4 octobre 2012"
theorem wd_d484417fb57dd4ee : ¬ ((0 < 2012 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2012 10) ∧ (byYears (2012-1) + start 2012 10 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 10 4 1).mpr h) (by decide)
-- key=075a2ace18e98c06bbd02be4855d cc=fr act=2020/04/arrete-2020-04-23-820961 words="lundi 17 juin 2020"
theorem wd_0757a5181242c253 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 6 17 0).mpr h) (by decide)
-- key=c42b2d20b935eea4aca3ebcd8827 cc=fr act=2023/03/arrete-2023-03-01-254473 words="vendredi 4 décembre 2023"
theorem wd_fcb1d25a1f9fc28f : ¬ ((0 < 2023 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2023 12) ∧ (byYears (2023-1) + start 2023 12 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 12 4 4).mpr h) (by decide)
-- key=4930373dff6ab7225db7c0e2d312 cc=fr act=2010/03/arrete-2010-02-22-889129 words="mardi 2 juin 2010"
theorem wd_161e1374051882ea : ¬ ((0 < 2010 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2010 6) ∧ (byYears (2010-1) + start 2010 6 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 6 2 1).mpr h) (by decide)
-- key=bd1fb8b774920f5d87ab6e3bc791 cc=fr act=2024/07/arrete-2024-07-18-028846 words="mercredi 23 juillet 2024"
theorem wd_ddba5bc404c24c9e : ¬ ((0 < 2024 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2024 7) ∧ (byYears (2024-1) + start 2024 7 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 7 23 2).mpr h) (by decide)
-- key=21b872efeb084e6c7284d39719c7 cc=dj act=decisions/1942/492-lhoraire-des-bureau-administratifs-pour-la-saiso words="lundi 28 septembre 1912"
theorem wd_517bb3c9811a35d1 : ¬ ((0 < 1912 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 1912 9) ∧ (byYears (1912-1) + start 1912 9 + 28 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1912 9 28 0).mpr h) (by decide)
-- key=61d92f7b46a89687a67382f4517d cc=fr act=textes/arrete/2024/arrete-2024-07-18-030536 words="mercredi 23 juillet 2024"
theorem wd_14963965d4b6f510 : ¬ ((0 < 2024 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2024 7) ∧ (byYears (2024-1) + start 2024 7 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 7 23 2).mpr h) (by decide)
-- key=53b5658ed02ed8078c91764c6719 cc=br act=lei-2015-16733 words="31 de junho de 1956"
theorem cal_a8edd0d7252bffca : ¬ (0 < 1956 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1956 6) :=
  fun h => absurd ((calendar 1956 6 31).mpr h) (by decide)
-- key=44909ef0542790f58f37ff59ccb5 cc=fr act=2022/08/arrete-2022-07-28-160794 words="lundi 17 avril 2022"
theorem wd_1881e2c321c59031 : ¬ ((0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2022 4) ∧ (byYears (2022-1) + start 2022 4 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 4 17 0).mpr h) (by decide)
-- key=229676deba51555d11ab8502a3a8 cc=ro act=acts/hotarare/2026/148 words="29 februarie 2023"
theorem cal_62de88c4a06fb0da : ¬ (0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2023 2) :=
  fun h => absurd ((calendar 2023 2 29).mpr h) (by decide)
-- key=7d9f058eb2480792074cd3a0fec8 cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 18 janvier 2021"
theorem wd_d13ba36ccafb8995 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 1 18 3).mpr h) (by decide)
-- key=f1fabef6fd8e98b666cb7fe071ed cc=be act=decret/wallonia-service/2021/2021031757 words="31 septembre 2021"
theorem cal_5f977cf9920ad335 : ¬ (0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 9) :=
  fun h => absurd ((calendar 2021 9 31).mpr h) (by decide)
-- key=efcaaabb2e91770f1b7dbc802443 cc=fr act=2017/10/arrete-2017-07-13-708303 words="mardi 8 février 2018"
theorem wd_924f5357a806ba72 : ¬ ((0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2018 2) ∧ (byYears (2018-1) + start 2018 2 + 8 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2018 2 8 1).mpr h) (by decide)
-- key=ff489e8fcf5632ef86e3fb3eaca7 cc=fr act=2015/06/arrete-2015-05-27-666700 words="mercredi 17 septembre 2015"
theorem wd_0a29668972a9acf3 : ¬ ((0 < 2015 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2015 9) ∧ (byYears (2015-1) + start 2015 9 + 17 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2015 9 17 2).mpr h) (by decide)
-- key=8e68adf0420649c17eaab63ae5c3 cc=mg act=arretes/2014/25711-2014-portant-ouverture-et-organisation-du-concours-de words="samedi 10 octobre 2014"
theorem wd_ac51fd0e292e22d6 : ¬ ((0 < 2014 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2014 10) ∧ (byYears (2014-1) + start 2014 10 + 10 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2014 10 10 5).mpr h) (by decide)
-- key=c9ab40554d073112476175ef092c cc=dj act=decisions/1999/99-0591-pr-men-periodes-dinterruption-des-classes-pour-lannee-1 words="Jeudi 21 Avril 2000"
theorem wd_caa77f85ad02a632 : ¬ ((0 < 2000 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2000 4) ∧ (byYears (2000-1) + start 2000 4 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2000 4 21 3).mpr h) (by decide)
-- key=f980b2d76092ab8fc54d1f19b6dd cc=fr act=2023/10/arrete-2023-10-16-226955 words="vendredi 1er décembre 2024"
theorem wd_7d7a7a6cfd3d0f96 : ¬ ((0 < 2024 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 12) ∧ (byYears (2024-1) + start 2024 12 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 12 1 4).mpr h) (by decide)
-- key=732ca5671c9512eef12ec4550b76 cc=fr act=2008/10/arrete-2008-09-23-653303 words="mardi 15 avril 2009"
theorem wd_05990d21644eec39 : ¬ ((0 < 2009 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2009 4) ∧ (byYears (2009-1) + start 2009 4 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2009 4 15 1).mpr h) (by decide)
-- key=f49ca04d5359fd4332a223527556 cc=be act=arrete/classes-moyennes-agriculture/2000/2000016259 words="31 novembre 2000"
theorem cal_f72ca0d3eb0d140d : ¬ (0 < 2000 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2000 11) :=
  fun h => absurd ((calendar 2000 11 31).mpr h) (by decide)
-- key=840fb6be46a73fa6d4270d295b05 cc=fr act=2020/05/arrete-2020-04-29-842243 words="vendredi 15 juin 2020"
theorem wd_4e39e120e7a2c18f : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 6 15 4).mpr h) (by decide)
-- key=0f1ad5694c1bb2bbc252cc85afa7 cc=bj act=decrets/2012/2012-100-portant-fin-de-mission-de-deux-02-officiers words="31 Septembre 2011"
theorem cal_b2f93263b7faa00b : ¬ (0 < 2011 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2011 9) :=
  fun h => absurd ((calendar 2011 9 31).mpr h) (by decide)
-- key=e4040c3888efd201af1992e0487f cc=mg act=decrets/1998/98-391-portant-octroi-d-un-complement-de-solde-en-faveur words="29 février 1997"
theorem cal_aa25cba9eee38dc7 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=7242bcdf598f50112bcc20cf51c0 cc=fr act=2008/09/arrete-2008-09-05-460914 words="mercredi 30 septembre 2008"
theorem wd_0f233830770f49ab : ¬ ((0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2008 9) ∧ (byYears (2008-1) + start 2008 9 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 9 30 2).mpr h) (by decide)
-- key=985a4fba1d076a3f4727b10ca9dd cc=fr act=2021/06/deliberation-2021-05-19-669898 words="31 juin 2021"
theorem cal_224709416aa315f8 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=1306e3081aa988eb4745902187e1 cc=ca act=acts/bylaw/2020/2020-41 words="Monday, November 16th, 2019"
theorem wd_8c90e7de1220717a : ¬ ((0 < 2019 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2019 11) ∧ (byYears (2019-1) + start 2019 11 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 11 16 0).mpr h) (by decide)
-- key=c9b91ba1c0fe30896ecc7291372b cc=mg act=arretes/2002/002-2002-fixant-les-dates-des-examens-et-concours-relevant words="Lundi 27 septembre 2002"
theorem wd_d49fce13ef811005 : ¬ ((0 < 2002 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2002 9) ∧ (byYears (2002-1) + start 2002 9 + 27 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 9 27 0).mpr h) (by decide)
-- key=b8880b99fd297b7fc42b76a3cda2 cc=fr act=1999/12/arrete-1999-12-07-213488 words="vendredi 30 décembre 1999"
theorem wd_9b8e09821502545a : ¬ ((0 < 1999 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 12) ∧ (byYears (1999-1) + start 1999 12 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 12 30 4).mpr h) (by decide)
-- key=bd54fdcce90742d9269513b8ce98 cc=mg act=arretes/2013/6221-2013-instituant-une-commision-d-etudes-et-de words="31 Septembre 1992"
theorem cal_116c019ad2404ba0 : ¬ (0 < 1992 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 9) :=
  fun h => absurd ((calendar 1992 9 31).mpr h) (by decide)
-- key=ed19c6c673d779991cfe3f1b6102 cc=fr act=2025/08/arrete-2025-08-28-157728 words="vendredi 7 février 2026"
theorem wd_e271df7c67a7f81d : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 2 7 4).mpr h) (by decide)
-- key=ecacc7114c501d5ca4f2a8f98fc7 cc=fr act=2010/01/arrete-2010-01-04-751561 words="jeudi 22 avril 2009"
theorem wd_c2a029e0a3d57d15 : ¬ ((0 < 2009 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2009 4) ∧ (byYears (2009-1) + start 2009 4 + 22 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2009 4 22 3).mpr h) (by decide)
-- key=5ff4258b496d31902a004c0cf525 cc=it act=acts/legge-regionale/2006/16 words="31 aprile 2006"
theorem cal_c2fe30484c4df8e6 : ¬ (0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 4) :=
  fun h => absurd ((calendar 2006 4 31).mpr h) (by decide)
-- key=b0ebc978a3c8718990c3b35bb6cb cc=fr act=2006/04/arrete-2006-04-13-818665 words="mardi 20 mai 2006"
theorem wd_d0019cf028b7c4dc : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2006 5 20 1).mpr h) (by decide)
-- key=4531634dddbe62468ea814640684 cc=be act=arrete/french-community/2012/2012029274 words="lundi 1er juillet 2012"
theorem wd_31f36ffe19170679 : ¬ ((0 < 2012 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 7) ∧ (byYears (2012-1) + start 2012 7 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 7 1 0).mpr h) (by decide)
-- key=be5fe757bb9b06aa4b15d059e546 cc=im act=statutory-documents/2007/sd-0203-temporary-amendment-order-2oo7 words="Monday 3 March 2007"
theorem wd_85decff7b5396396 : ¬ ((0 < 2007 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2007 3) ∧ (byYears (2007-1) + start 2007 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 3 3 0).mpr h) (by decide)
-- key=763589a5ec04d9f3c4d91b2c6d6c cc=fr act=2010/04/arrete-2010-04-15-120333 words="jeudi 15 septembre 2010"
theorem wd_fd26a07e6bee6d0b : ¬ ((0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2010 9) ∧ (byYears (2010-1) + start 2010 9 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2010 9 15 3).mpr h) (by decide)
-- key=e90af7590d3096f3da0e36d85433 cc=fr act=2014/04/arrete-2014-04-03-823838 words="mardi 10 juin 2013"
theorem wd_b7d4449f6faeae29 : ¬ ((0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2013 6) ∧ (byYears (2013-1) + start 2013 6 + 10 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 6 10 1).mpr h) (by decide)
-- key=0b004f0e8ff2b9dbb98c9f201796 cc=fr act=1997/02/decret-1997-02-03-564453 words="31 novembre 1995"
theorem cal_9db985afa4847122 : ¬ (0 < 1995 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1995 11) :=
  fun h => absurd ((calendar 1995 11 31).mpr h) (by decide)
-- key=00b37a53792fb9125c0352a72f9a cc=fr act=textes/arrete/2026/arrete-2026-01-29-454533 words="vendredi 2 novembre 2026"
theorem wd_e4bbf9b46878b7ec : ¬ ((0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2026 11) ∧ (byYears (2026-1) + start 2026 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 11 2 4).mpr h) (by decide)
-- key=6e889045de656ae2417181137880 cc=fr act=2021/05/arrete-2021-05-06-492957 words="mercredi 28 juin 2021"
theorem wd_d36591769d5dab9c : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 28 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 6 28 2).mpr h) (by decide)
-- key=b6a0c72b32d9a7961b4298bd293b cc=dj act=decrets/2012/2012-002-pr-mi-modalites-de-l-organisation-des-elections-region words="vendredi 20 janvier 2011"
theorem wd_5cf71606fdc84a1b : ¬ ((0 < 2011 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2011 1) ∧ (byYears (2011-1) + start 2011 1 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 1 20 4).mpr h) (by decide)
-- key=889bcb779b11f862eca15a34c63a cc=ca act=acts/bylaw/2025/2026-48 words="Tuesday, July 14, 2025"
theorem wd_fb4ecc1d40bce5e9 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 14 1).mpr h) (by decide)
-- key=dfab7796630bd12675cf33c5b62c cc=fr act=2019/09/reglement-2019-09-27-138671 words="lundi 1er octobre 2019"
theorem wd_693102ab4cc82b68 : ¬ ((0 < 2019 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2019 10) ∧ (byYears (2019-1) + start 2019 10 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 10 1 0).mpr h) (by decide)
-- key=1f31f2e7b5f07897c6422acb00c1 cc=dj act=arretes/1973/73-1476-sg-at-convocation-du-college-electoral words="dimanche 18 novembre 1978"
theorem wd_a9e1875d8fc5ca28 : ¬ ((0 < 1978 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1978 11) ∧ (byYears (1978-1) + start 1978 11 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1978 11 18 6).mpr h) (by decide)
-- key=6a24cf792b2e4db2c3d3385ef664 cc=dj act=decisions/1995/95-0360-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="jeudi 16 juin 1996"
theorem wd_c925e441bc97428f : ¬ ((0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 1996 6) ∧ (byYears (1996-1) + start 1996 6 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1996 6 16 3).mpr h) (by decide)
-- key=5257db879d201bf4d27b8369cdc0 cc=fr act=2015/02/arrete-2015-02-06-212922 words="vendredi 21 avril 2015"
theorem wd_7fb5368115fc1251 : ¬ ((0 < 2015 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2015 4) ∧ (byYears (2015-1) + start 2015 4 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 4 21 4).mpr h) (by decide)
-- key=60677e88a0f2f3abb6bc7e4b70fd cc=fr act=2005/08/arrete-2005-08-02-632833 words="29 février 2005"
theorem cal_765d6d78d16081b8 : ¬ (0 < 2005 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2005 2) :=
  fun h => absurd ((calendar 2005 2 29).mpr h) (by decide)
-- key=4e5f768b9b58fda200cafcaa8ed6 cc=fr act=2010/05/decision-2010-278-191909 words="29 février 2007"
theorem cal_86dd4db311c22566 : ¬ (0 < 2007 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2007 2) :=
  fun h => absurd ((calendar 2007 2 29).mpr h) (by decide)
-- key=f883b256b3d96b99a60914de8275 cc=us act=statutes-at-large/vol-132/plaw-132-0015 words="Friday, February 19, 1945"
theorem wd_e2ee115cf7324015 : ¬ ((0 < 1945 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1945 2) ∧ (byYears (1945-1) + start 1945 2 + 19 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1945 2 19 4).mpr h) (by decide)
-- key=6adde987a777cd67681d6fa84a57 cc=fr act=2020/05/deliberation-2020-04-01-939705 words="mardi 1er avril 2020"
theorem wd_4d8f8f1baae79448 : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 4 1 1).mpr h) (by decide)
-- key=157c185fe7b6910d4dd2f772f965 cc=fr act=2015/02/arrete-2015-02-06-212918 words="vendredi 21 avril 2015"
theorem wd_8bda34b3c88db5f1 : ¬ ((0 < 2015 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2015 4) ∧ (byYears (2015-1) + start 2015 4 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 4 21 4).mpr h) (by decide)
-- key=839fee6756fc1123027fcf52884f cc=im act=statutory-documents/2006/sd-0409-one-way-mountatn-road-nol-order-2006 words="Thursday 1 June 2005"
theorem wd_07be3f8f9665e73a : ¬ ((0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2005 6) ∧ (byYears (2005-1) + start 2005 6 + 1 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2005 6 1 3).mpr h) (by decide)
-- key=262e639f70c481beffc412cf1687 cc=fr act=2004/12/decret-2004-11-30-446290 words="29 février 1998"
theorem cal_d84e9cb3d2b6cfd9 : ¬ (0 < 1998 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1998 2) :=
  fun h => absurd ((calendar 1998 2 29).mpr h) (by decide)
-- key=b9db2cb9644cf81bad608b17e9e4 cc=fr act=2015/02/arrete-2015-02-19-295696 words="31 novembre 1951"
theorem cal_c1e8f875df9e21c3 : ¬ (0 < 1951 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1951 11) :=
  fun h => absurd ((calendar 1951 11 31).mpr h) (by decide)
-- key=6dcb20be48cf46dd05602202d39e cc=tg act=decrets/1966/66-25-portant-prelevement-au-profit-du-budget-de-l-etat-sur-les-re words="30 février 1962"
theorem cal_235a9c946b2b9db9 : ¬ (0 < 1962 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1962 2) :=
  fun h => absurd ((calendar 1962 2 30).mpr h) (by decide)
-- key=88f477548068e8d1a95a2bb411d2 cc=be act=arrete/emploi-travail-affaires-sociales-sante-publique-/2000/2000022424 words="jeudi 26 décembre 2000"
theorem wd_94c0d26717727695 : ¬ ((0 < 2000 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2000 12) ∧ (byYears (2000-1) + start 2000 12 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2000 12 26 3).mpr h) (by decide)
-- key=15f0de48618aba166ba189684263 cc=fr act=textes/arrete/2025/arrete-2025-10-22-534315 words="vendredi 14 février 2026"
theorem wd_22921ed1c33c112d : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 2 14 4).mpr h) (by decide)
-- key=dd55e9ee0af47a1fa077950818dd cc=in act=states/tamil-nadu/gazette/2012/07/19 words="WEDNESDAY, JULY 19, 2012"
theorem wd_4632e5bf491231e0 : ¬ ((0 < 2012 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2012 7) ∧ (byYears (2012-1) + start 2012 7 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2012 7 19 2).mpr h) (by decide)
-- key=852c857c11e87fa4785164d3b377 cc=it act=normativa/dpr/1965/742 words="31 giugno 1965"
theorem cal_8b7e3e271e91390d : ¬ (0 < 1965 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1965 6) :=
  fun h => absurd ((calendar 1965 6 31).mpr h) (by decide)
-- key=32ae6d56a512028600792d5413e3 cc=fr act=2018/12/arrete-2018-11-24-789974 words="vendredi 1er mars 2017"
theorem wd_9b761f3b27cdebe4 : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 3 1 4).mpr h) (by decide)
-- key=dba0b2c2e3629984cbdff913f25e cc=tg act=decrets/1969/69-115-fixant-la-date-d-ouverture-de-la-campagne-d-achat-du-cacao-e words="31 avril 1967"
theorem cal_5b20a8b4dcfdddaa : ¬ (0 < 1967 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1967 4) :=
  fun h => absurd ((calendar 1967 4 31).mpr h) (by decide)
-- key=bdc11fde43450a7951cf6a2670d7 cc=fr act=2019/09/arrete-2019-09-12-121266 words="jeudi 5 novembre 2019"
theorem wd_d99d36fe5acb6457 : ¬ ((0 < 2019 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2019 11) ∧ (byYears (2019-1) + start 2019 11 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 11 5 3).mpr h) (by decide)
-- key=96b3ca02007936eaa1c17d946069 cc=fr act=2019/09/arrete-2019-09-06-070243 words="mardi 3 mars 2019"
theorem wd_8aacc762d5be13ac : ¬ ((0 < 2019 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2019 3) ∧ (byYears (2019-1) + start 2019 3 + 3 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2019 3 3 1).mpr h) (by decide)
-- key=97df9c4f3d564985a6aecc5710e7 cc=lu act=acts/agd/1945/1945-06-16-n4 words="29 février 1945"
theorem cal_9f7cc17135e9b7b9 : ¬ (0 < 1945 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1945 2) :=
  fun h => absurd ((calendar 1945 2 29).mpr h) (by decide)
-- key=0c0b2c12b5230516be030dbe3bcd cc=fr act=2024/08/arrete-2024-07-26-064669 words="lundi 12 novembre 2024"
theorem wd_651c110fabc820a5 : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 11 12 0).mpr h) (by decide)
-- key=33e3b2a35d5912b4c54982435bc7 cc=fr act=2013/12/arrete-2013-12-20-387194 words="mardi 21 février 2014"
theorem wd_854f6cd0be8e5041 : ¬ ((0 < 2014 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2014 2) ∧ (byYears (2014-1) + start 2014 2 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 2 21 1).mpr h) (by decide)
-- key=f273694105cd6f3511700efa1b28 cc=fr act=2012/05/arrete-2012-05-23-933343 words="jeudi 21 juin 2011"
theorem wd_9f1b212a47f96316 : ¬ ((0 < 2011 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2011 6) ∧ (byYears (2011-1) + start 2011 6 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2011 6 21 3).mpr h) (by decide)
-- key=151fc3612fa3506997035b22aaab cc=be act=autre/emploi-travail-affaires-sociales-sante-publique-/1995/1995120452 words="samedi 29 décembre 1996"
theorem wd_915a5e4cf9891d87 : ¬ ((0 < 1996 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1996 12) ∧ (byYears (1996-1) + start 1996 12 + 29 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1996 12 29 5).mpr h) (by decide)
-- key=9cda3072147b2b9728eab8bde52d cc=dj act=arretes/1975/75-426-sg-iam-autorisation-de-loterie-au-profit-des-uvres-soci words="jeudi 3 mai 1975"
theorem wd_acd6f134999ca36b : ¬ ((0 < 1975 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1975 5) ∧ (byYears (1975-1) + start 1975 5 + 3 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1975 5 3 3).mpr h) (by decide)
-- key=05bdf72d977dd3d545772006f0d2 cc=fr act=2004/12/arrete-2004-12-30-238052 words="31 septembre 1989"
theorem cal_c46d74cc9c9dd071 : ¬ (0 < 1989 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1989 9) :=
  fun h => absurd ((calendar 1989 9 31).mpr h) (by decide)
-- key=a47ab11fc8d0fe4e1c470e1b1a17 cc=lu act=acts/rmin/1992/1992-06-22-n1 words="lundi 14 septembre 1995"
theorem wd_597278ae647a2e1e : ¬ ((0 < 1995 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1995 9) ∧ (byYears (1995-1) + start 1995 9 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1995 9 14 0).mpr h) (by decide)
-- key=a2aed1c6ecd4731c4546876dd65a cc=fr act=textes/arrete/2025/arrete-2025-09-08-215303 words="31 juin 2024"
theorem cal_2adf6f0b7ea6ce57 : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=0465417b79421d6eff52271d4609 cc=dj act=arretes/1931/16-413-1931-rendant-applicable-aux-colonies-francaises-pays words="29 février 1931"
theorem cal_58236503e66d57bd : ¬ (0 < 1931 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1931 2) :=
  fun h => absurd ((calendar 1931 2 29).mpr h) (by decide)
-- key=e0c9a0099b1e854d0958ad8e65ab cc=fr act=2020/01/arrete-2019-12-20-772228 words="mercredi 12 mars 2020"
theorem wd_edd42075a0c4ce3f : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2020 3 12 2).mpr h) (by decide)
-- key=a6d1a6d5b9d5873cb9bc3630fcd9 cc=fr act=2003/05/arrete-2003-04-29-228757 words="lundi 8 septembre 2203"
theorem wd_ba772a9089978c5b : ¬ ((0 < 2203 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2203 9) ∧ (byYears (2203-1) + start 2203 9 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2203 9 8 0).mpr h) (by decide)
-- key=e4a9ed46acbac0ecd39461668dbe cc=ro act=hg/2000/173 words="31 septembrie 2002"
theorem cal_c66da5cdb91ff7d7 : ¬ (0 < 2002 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2002 9) :=
  fun h => absurd ((calendar 2002 9 31).mpr h) (by decide)
-- key=9120e2958e2386df08a257a6f73a cc=gb act=acts/uksi/2013/2480 words="Friday 23rd September 2013"
theorem wd_a4145f1d392342e6 : ¬ ((0 < 2013 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2013 9) ∧ (byYears (2013-1) + start 2013 9 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 9 23 4).mpr h) (by decide)
-- key=228ca32ae0588162f7aaec4cd92d cc=fr act=2012/03/arrete-2012-03-01-431908 words="lundi 2 mai 2012"
theorem wd_44a406c0bda341f4 : ¬ ((0 < 2012 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2012 5) ∧ (byYears (2012-1) + start 2012 5 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 5 2 0).mpr h) (by decide)
-- key=4d45be2e0fa7a8dd7e02e11a30b5 cc=it act=lr/1986/057 words="31 novembre 1976"
theorem cal_0d13a3b3e4a00b11 : ¬ (0 < 1976 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1976 11) :=
  fun h => absurd ((calendar 1976 11 31).mpr h) (by decide)
-- key=1aff5f9d7fedc5ead23fabda6b4b cc=lu act=acts/rmin/2006/2006-11-08-n1 words="mercredi 23 novembre 2006"
theorem wd_d48753635175c69f : ¬ ((0 < 2006 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2006 11) ∧ (byYears (2006-1) + start 2006 11 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 11 23 2).mpr h) (by decide)
-- key=50ee5dee4d19fc08ee5c49f872c8 cc=it act=normativa/decreto/2001/455 words="29 febbraio 1999"
theorem cal_69bbcbc9038d59e5 : ¬ (0 < 1999 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1999 2) :=
  fun h => absurd ((calendar 1999 2 29).mpr h) (by decide)
-- key=8886c9bc3009b45c6bde326f78b7 cc=fr act=2020/05/deliberation-2020-04-01-939707 words="mardi 1er avril 2020"
theorem wd_56c9d7a20607d5c2 : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 4 1 1).mpr h) (by decide)
-- key=9c1b929052eb4053f0b5991d93da cc=fr act=1995/10/arrete-1995-10-20-738722 words="jeudi 11 janvier 1995"
theorem wd_4c2fd9a88ea5b3e0 : ¬ ((0 < 1995 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 1995 1) ∧ (byYears (1995-1) + start 1995 1 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1995 1 11 3).mpr h) (by decide)
-- key=74fc3fa118a0e1feeef46a853845 cc=in act=states/telangana/gazette/2017/09/26/telangana-1509702256422 words="THURSDAY, SEPTEMBER 26, 2017"
theorem wd_e0b4887d6981852f : ¬ ((0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2017 9) ∧ (byYears (2017-1) + start 2017 9 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 9 26 3).mpr h) (by decide)
-- key=6c51523c736f48e81d4c70c495c8 cc=fr act=2026/02/arrete-2026-01-29-452694 words="vendredi 2 novembre 2026"
theorem wd_3a6d6cf1ce4b7614 : ¬ ((0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2026 11) ∧ (byYears (2026-1) + start 2026 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 11 2 4).mpr h) (by decide)
-- key=936d445e8491e97eb3cd44281064 cc=fr act=1998/07/arrete-1998-07-03-388667 words="mardi 5 novembre 1998"
theorem wd_e9e2258e0e7aec3f : ¬ ((0 < 1998 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1998 11) ∧ (byYears (1998-1) + start 1998 11 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1998 11 5 1).mpr h) (by decide)
-- key=b42e3e69da62e8de335681ac9ae9 cc=ro act=ordin/educatie/2009/5886 words="31 septembrie 2010"
theorem cal_ab481b68f094c172 : ¬ (0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2010 9) :=
  fun h => absurd ((calendar 2010 9 31).mpr h) (by decide)
-- key=90116066c65e53938db0c746933a cc=mg act=decrets/2022/2022-588-declarant-d-utilite-publique-les-travaux-d words="31 juin 2021"
theorem cal_08ee432289a9de39 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=0fbb47d77f43265cfeab91ff2b90 cc=fr act=2015/02/arrete-2015-02-06-212920 words="vendredi 21 avril 2015"
theorem wd_9c94d630fe4f975a : ¬ ((0 < 2015 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2015 4) ∧ (byYears (2015-1) + start 2015 4 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 4 21 4).mpr h) (by decide)
-- key=e8dfa2312a1ce0516c3ac1c5b730 cc=in act=central/gazette/1960/08/21/e.1960.473 words="MONDAY, AUGUST 21, 1960"
theorem wd_a0ec50b367110174 : ¬ ((0 < 1960 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1960 8) ∧ (byYears (1960-1) + start 1960 8 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1960 8 21 0).mpr h) (by decide)
-- key=ce11bfc6e67db88355f292534448 cc=fr act=2021/05/arrete-2021-04-02-473763 words="vendredi 22 juillet 2021"
theorem wd_3e79a0bb07cfe341 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 7 22 4).mpr h) (by decide)
-- key=f0444d35da46cb7c5ea4c8d45f96 cc=mg act=arretes/2016/17019-2016-portant-ouverture-de-concours-direct-d-entree-a-l words="31 septembre 1981"
theorem cal_b428a12f5445808a : ¬ (0 < 1981 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1981 9) :=
  fun h => absurd ((calendar 1981 9 31).mpr h) (by decide)
-- key=bf1382cef6e3261cbf5ea666b7cf cc=be act=arrete/sante-publique-securite-chaine-alimentaire-envir/2019/2020010285 words="31 septembre 2020"
theorem cal_85ee0cd0dcf959dc : ¬ (0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 9) :=
  fun h => absurd ((calendar 2020 9 31).mpr h) (by decide)
-- key=2323984ad48fd68a75a4c63ff5c5 cc=mg act=arretes/2002/002-2002-fixant-les-dates-des-examens-et-concours-relevant words="Vendredi 11 juillet 2002"
theorem wd_68e6108416906f05 : ¬ ((0 < 2002 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2002 7) ∧ (byYears (2002-1) + start 2002 7 + 11 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2002 7 11 4).mpr h) (by decide)
-- key=caa4e0d953bb5dff5b4c9f7ddad8 cc=bj act=decrets/2005/2005-363-chargeant-monsieur-le-professeur-osseni-kemoko words="vendredi 18 juin 2005"
theorem wd_7d4ea65c81880326 : ¬ ((0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2005 6) ∧ (byYears (2005-1) + start 2005 6 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 6 18 4).mpr h) (by decide)
-- key=bd25fe2be23a28702383c36d6c38 cc=fr act=2020/12/arrete-2020-12-14-739571 words="31 novembre 2020"
theorem cal_c9b71968435856d0 : ¬ (0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 11) :=
  fun h => absurd ((calendar 2020 11 31).mpr h) (by decide)
-- key=dd4227272192725c12efa6cb97ff cc=fr act=2014/11/arrete-2014-11-18-784035 words="31 novembre 2015"
theorem cal_42470cfdfbd70889 : ¬ (0 < 2015 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 11) :=
  fun h => absurd ((calendar 2015 11 31).mpr h) (by decide)
-- key=642d6917b927768341222dcde724 cc=lu act=acts/rmin/1990/1990-11-20-n1 words="dimanche 20 avril 1992"
theorem wd_a4b1a636c6a34544 : ¬ ((0 < 1992 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1992 4) ∧ (byYears (1992-1) + start 1992 4 + 20 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1992 4 20 6).mpr h) (by decide)
-- key=5499d494ee88c72449bc735004eb cc=mg act=arretes/2023/33550-2023-modifiant-et-completant-certaines-dispositions-de words="Vendredi 22 février 2024"
theorem wd_37c048afba5f4e6a : ¬ ((0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2024 2) ∧ (byYears (2024-1) + start 2024 2 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 2 22 4).mpr h) (by decide)
-- key=7f3efe5c0ac6ae6b4dd3b1af89b0 cc=be act=arrete/brussels-capital/2013/2013031844 words="mardi 1er juillet 2015"
theorem wd_8ac3adf0f9714178 : ¬ ((0 < 2015 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2015 7) ∧ (byYears (2015-1) + start 2015 7 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 7 1 1).mpr h) (by decide)
-- key=c198f825055a6bbf4c07617fbb3a cc=fr act=2024/07/arrete-2024-07-18-028846 words="mercredi 23 juillet 2024"
theorem wd_9e494bbef294770c : ¬ ((0 < 2024 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2024 7) ∧ (byYears (2024-1) + start 2024 7 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 7 23 2).mpr h) (by decide)
-- key=28908f9b4cc8c1784135c1a4afd1 cc=fr act=2018/07/arrete-2018-07-05-234934 words="jeudi 23 janvier 2019"
theorem wd_f24e12d7d46655ba : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 1 23 3).mpr h) (by decide)
-- key=3e2a57a3f7bca153df8ed3035e75 cc=mg act=arretes/2008/17224-2008-portant-ouverture-et-organisation-du-concours-d words="Lundi 06 août 2008"
theorem wd_2f9d0c972a1c3257 : ¬ ((0 < 2008 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2008 8) ∧ (byYears (2008-1) + start 2008 8 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 8 6 0).mpr h) (by decide)
-- key=0c2508d2cbe0942c8156be47e3fc cc=fr act=textes/arrete/2025/arrete-2025-09-08-251690 words="samedi 5 décembre 2025"
theorem wd_b81875aaa5e8846d : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 12 5 5).mpr h) (by decide)
-- key=6bf2b154f9947f98866a8137184c cc=ga act=decrets/1989/05/521-pr-portant-cloture-de-la-premiere-session-ordinaire words="mardi 5 juin 1989"
theorem wd_f70d6cc773f93002 : ¬ ((0 < 1989 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1989 6) ∧ (byYears (1989-1) + start 1989 6 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1989 6 5 1).mpr h) (by decide)
-- key=0d38d66f8d96c58acfef177ff220 cc=ga act=decrets/1966/10/331-pr-mi-ca-portant-convocation-des-colleges-electoraux-le-20 words="DIMANCHE 20 NOVEMBRE 1996"
theorem wd_22d88b4908682580 : ¬ ((0 < 1996 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1996 11) ∧ (byYears (1996-1) + start 1996 11 + 20 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1996 11 20 6).mpr h) (by decide)
-- key=4fa09acc51212493d05b80957a10 cc=fr act=1999/07/arrete-1999-06-23-760222 words="vendredi 30 septembre 1999"
theorem wd_6c1c42c11c6b4b53 : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=5300f592588ce82585d2b5f9eb5f cc=fr act=2010/07/arrete-2010-07-12-502982 words="Vendredi 10 septembre 2009"
theorem wd_4d48c25011b0caac : ¬ ((0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2009 9) ∧ (byYears (2009-1) + start 2009 9 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2009 9 10 4).mpr h) (by decide)
-- key=1f87480c1d71531bcb82f13fa28f cc=fr act=1998/07/arrete-1998-07-22-194601 words="31 avril 1998"
theorem cal_f7e8750daec9a157 : ¬ (0 < 1998 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1998 4) :=
  fun h => absurd ((calendar 1998 4 31).mpr h) (by decide)
-- key=2bc3c89ce3c830b89f755fd2c9a3 cc=mc act=arretes-ministeriels/2004/2004-14-portant-fixation-du-calendrier-des-vacances words="lundi 2 novembre 2004"
theorem wd_daa4d9535d0332be : ¬ ((0 < 2004 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2004 11) ∧ (byYears (2004-1) + start 2004 11 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2004 11 2 0).mpr h) (by decide)
-- key=edf13ae7d7fe0ac980581802a86f cc=ne act=lois/1998/98-01-portant-amnistie words="vendredi 26 juin 1997"
theorem wd_e462deca9bd6d49f : ¬ ((0 < 1997 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1997 6) ∧ (byYears (1997-1) + start 1997 6 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1997 6 26 4).mpr h) (by decide)
-- key=29e7a8a8d45067e8150c5e748ee7 cc=fr act=2009/03/arrete-2009-03-12-381083 words="lundi 15 avril 2009"
theorem wd_5d44ed3f8bb3e254 : ¬ ((0 < 2009 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2009 4) ∧ (byYears (2009-1) + start 2009 4 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 4 15 0).mpr h) (by decide)
-- key=59c2813c7a4091e01f40beccdc56 cc=fr act=2021/01/arrete-2021-01-13-080511 words="mercredi 13 janvier 2022"
theorem wd_686188ea00436a4d : ¬ ((0 < 2022 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2022 1) ∧ (byYears (2022-1) + start 2022 1 + 13 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2022 1 13 2).mpr h) (by decide)
-- key=23c61226eb7c5236b5364b0f9d0d cc=fr act=2013/05/arrete-2013-05-07-436059 words="29 février 1963"
theorem cal_8e1b664f468c5239 : ¬ (0 < 1963 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1963 2) :=
  fun h => absurd ((calendar 1963 2 29).mpr h) (by decide)
-- key=cdafe5eb3f4e10fe823fc0f90624 cc=in act=states/jharkhand/gazette/2019/11/06 words="Wednesday, 31st October, 2019"
theorem wd_ba76ea5bf4d46d68 : ¬ ((0 < 2019 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 10) ∧ (byYears (2019-1) + start 2019 10 + 31 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2019 10 31 2).mpr h) (by decide)
-- key=5da757d86788b73f3eebf1c7ad59 cc=fr act=2009/08/arrete-2009-07-30-963550 words="jeudi 14 octobre 2009"
theorem wd_073b68a0cd2fe13b : ¬ ((0 < 2009 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2009 10) ∧ (byYears (2009-1) + start 2009 10 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2009 10 14 3).mpr h) (by decide)
-- key=c67674ab924e6ad6b17eddb038ee cc=bi act=decrets/2021/100-240-nomination-de-l-administrateur-communal-elu-de words="Mardi 22 juin 2022"
theorem wd_7b6f49bba05ee3b8 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 6 22 1).mpr h) (by decide)
-- key=6db9213d5ba059fbb4fafbd76ffb cc=dj act=decisions/1946/184-composition-prevu-de-la-composition-de-classemen words="vendredi 8 février 1915"
theorem wd_690c1b89717e8cbf : ¬ ((0 < 1915 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1915 2) ∧ (byYears (1915-1) + start 1915 2 + 8 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1915 2 8 4).mpr h) (by decide)
-- key=2117632ee81cf10222ecff48e060 cc=dj act=decisions/2006/2006-0599-pr-menesup-rentree-scolaire-et-universitaire-et-les-periode words="Samedi 02 Mai 2007"
theorem wd_ac341042d41a8fdc : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2007 5 2 5).mpr h) (by decide)
-- key=de115e2342efa5643ec7b2690216 cc=mg act=decrets/2007/2007-881-fixant-les-conditions-d-application-de-l words="mardi 12 décembre 2007"
theorem wd_889f31ffe7624f4b : ¬ ((0 < 2007 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2007 12) ∧ (byYears (2007-1) + start 2007 12 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2007 12 12 1).mpr h) (by decide)
-- key=8cfdd100b21ba1ddced66c788bd7 cc=fr act=2012/12/arrete-2012-12-11-769816 words="mardi 16 avril 2012"
theorem wd_24c470a0fe4e213d : ¬ ((0 < 2012 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2012 4) ∧ (byYears (2012-1) + start 2012 4 + 16 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 4 16 1).mpr h) (by decide)
-- key=16b721d2af776833811a7f9dcacd cc=td act=decrets/2002/02-296-portant-declaration-dune-journee-de-deuil-national words="lundi 4 juillet 2002"
theorem wd_18e12829b4c960e7 : ¬ ((0 < 2002 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2002 7) ∧ (byYears (2002-1) + start 2002 7 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 7 4 0).mpr h) (by decide)
-- key=79fbdac4d2934ddfedac131439dd cc=fr act=2026/08/arrete-2026-07-30-596349 words="lundi 3 décembre 2026"
theorem wd_75b845f69632368c : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 12 3 0).mpr h) (by decide)
-- key=3ce63899c3a9eeeb074993d4c43b cc=bz act=si/2023/125 words="31st November, 2023"
theorem cal_1aab61f30d5fc155 : ¬ (0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 11) :=
  fun h => absurd ((calendar 2023 11 31).mpr h) (by decide)
-- key=3be67e5ce8d50f8e546729727289 cc=mg act=arretes/2016/19397-2016-portant-rectification-de-l-arrete-n2647-2016-men words="Vendredi 21 novembre 2016"
theorem wd_ed39f21908ead7ac : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 21 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 11 21 4).mpr h) (by decide)
-- key=69f31e084bbdc8be3a4c7bf4ce27 cc=im act=statutory-documents/2007/sd-0505-temporary-suspenston-of-parktng-places-order-2oo7 words="Sunday 1 July 2006"
theorem wd_f5fbf8e3a9b3a087 : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 7 1 6).mpr h) (by decide)
-- key=80ae5a3e76eed5443c3b3e42a02c cc=cg act=decrets/2010/2010-695-portant-approbation-du-rapport-sur-l-application words="29 février 2009"
theorem cal_8355877124cfc8c6 : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=9c340eae5dd52ca8cbf79a77bc39 cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 17 mars 2021"
theorem wd_d4b44118d0a01d14 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 3 17 3).mpr h) (by decide)
-- key=58babea019c81c247ef1c641b26a cc=ca act=acts/bylaw/2005/2005-127 words="Monday, March 29, 2005"
theorem wd_651f5449a0a54602 : ¬ ((0 < 2005 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2005 3) ∧ (byYears (2005-1) + start 2005 3 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 3 29 0).mpr h) (by decide)
-- key=4c4e6c1df35122d662efd4faa9da cc=in act=states/assam/gazette/2024/09/11 words="31st September, 2017"
theorem cal_00da0ef5d0131ef9 : ¬ (0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 9) :=
  fun h => absurd ((calendar 2017 9 31).mpr h) (by decide)
-- key=61eff0233f522384da20f3ce6790 cc=im act=statutory-documents/2006/sd-0277-promenade-walkway-douglas-temporary-suspension-of-cyclewa words="Sunday 18 April 2006"
theorem wd_7169dfc7686571cb : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 4 18 6).mpr h) (by decide)
-- key=6b2cb047bf75aa09926e4716e7d8 cc=dj act=decisions/1969/69-1581-sg-esj-periodes-dinterruption-des-classes-pour-lannee words="samedi 21 décembre 1969"
theorem wd_d2f09fae295f4ebe : ¬ ((0 < 1969 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1969 12) ∧ (byYears (1969-1) + start 1969 12 + 21 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1969 12 21 5).mpr h) (by decide)
-- key=73ad4214d9c8da71b749cc598715 cc=cr act=municipal/curridabat/2014/reglamento-de-teletrabajo-en-la-municipalidad-de-curridabat words="31 de setiembre del 2008"
theorem cal_387d1bb536ea8e40 : ¬ (0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 9) :=
  fun h => absurd ((calendar 2008 9 31).mpr h) (by decide)
-- key=1aabe76d6744f5fb80a8624933f8 cc=it act=normativa/legge/1927/985 words="29 febbraio 1919"
theorem cal_b7c7b26b4a897aca : ¬ (0 < 1919 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1919 2) :=
  fun h => absurd ((calendar 1919 2 29).mpr h) (by decide)
-- key=e10c84958d4fec4d64f2b18d828c cc=cr act=leyes/1994/7472 words="29 de febrero de 1975"
theorem cal_0a5d36106f228f2f : ¬ (0 < 1975 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1975 2) :=
  fun h => absurd ((calendar 1975 2 29).mpr h) (by decide)
-- key=a79785a5db0d19a2501aec803130 cc=fr act=2024/10/arrete-2024-10-21-395313 words="jeudi 6 mars 2024"
theorem wd_f8ed61f3b2595973 : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 6 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 3 6 3).mpr h) (by decide)
-- key=d9cd3db5b4ffc735b2c9c776e425 cc=fr act=2025/11/arrete-2025-10-22-533477 words="vendredi 14 février 2026"
theorem wd_dc2be8178355c49f : ¬ ((0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2026 2) ∧ (byYears (2026-1) + start 2026 2 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 2 14 4).mpr h) (by decide)
-- key=bb66b3db3fd9f8e718e83bf7ef1c cc=mg act=arretes/2011/16661-2011-portant-ouverture-d-un-concours-direct-d-entree-a words="lundi 26 avril 2011"
theorem wd_f54d701b0953a32c : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 26 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2011 4 26 0).mpr h) (by decide)
-- key=a782b8e61f136e36f0aea43d32bd cc=pw act=acts/constitution/constitution-pau-en words="Tuesday, January 7, 1987"
theorem wd_2d0243e27c822260 : ¬ ((0 < 1987 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1987 1) ∧ (byYears (1987-1) + start 1987 1 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1987 1 7 1).mpr h) (by decide)
-- key=905c2a94741249907cdee69b07ad cc=fr act=2009/08/arrete-2009-07-31-966813 words="lundi 25 septembre 2009"
theorem wd_9367d9fab45f95b2 : ¬ ((0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2009 9) ∧ (byYears (2009-1) + start 2009 9 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 9 25 0).mpr h) (by decide)
-- key=62ac117be6a523660d78c1362ec1 cc=it act=acts/legge-regionale/1993/46 words="29 febbraio 1989"
theorem cal_0a55b6c305b36b2e : ¬ (0 < 1989 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1989 2) :=
  fun h => absurd ((calendar 1989 2 29).mpr h) (by decide)
-- key=766c421ec884829be1d6d54cece7 cc=ca act=acts/bylaw/2010/2020-06 words="Tuesday, October 17, 2011"
theorem wd_01f8d706e3f8b531 : ¬ ((0 < 2011 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2011 10) ∧ (byYears (2011-1) + start 2011 10 + 17 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 10 17 1).mpr h) (by decide)
-- key=abd35b52ec5a67f2c27d005ff99b cc=ga act=decrets/2015/07/n-0340-pr-mispid-decret-n-0340-pr-mispid-du-03-juillet-2015-fixant words="jeudi 02 août 2015"
theorem wd_128a1fede6cf7049 : ¬ ((0 < 2015 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2015 8) ∧ (byYears (2015-1) + start 2015 8 + 2 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2015 8 2 3).mpr h) (by decide)
-- key=9cdb5e45ad24777246138c68198a cc=bi act=ordonnances/2019/520/520-271-revocation-d-un-sous-officier-de-la-force-de words="Lundi 05 février 2019"
theorem wd_18f3611abca1bce8 : ¬ ((0 < 2019 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2019 2) ∧ (byYears (2019-1) + start 2019 2 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 2 5 0).mpr h) (by decide)
-- key=d04ad7da677892afe076e72f2147 cc=fr act=2020/12/arrete-2020-11-27-602172 words="mardi 16 janvier 2021"
theorem wd_bf9f6bff56b721c2 : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 16 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 1 16 1).mpr h) (by decide)
-- key=2ed733d9ce4935acb526bf56bad7 cc=be act=arrete/autorite-flamande/2020/2020044669 words="31 juin 2021"
theorem cal_8d58592822b0c90a : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=ac6672ee083400f483ceba337d7b cc=be act=arrete/commission-communautaire-francaise-region-bruxel/1999/1999031356 words="29 février 1997"
theorem cal_7825cc8e5fb79cbf : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=bdd7aec1191f66d17498b4a2a562 cc=im act=statutory-documents/2007/sd-0426-tt-motorcycle-show-order-2oo7 words="Monday 7 June 2007"
theorem wd_5e2cdd3cc347a189 : ¬ ((0 < 2007 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2007 6) ∧ (byYears (2007-1) + start 2007 6 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 6 7 0).mpr h) (by decide)
-- key=4a1577ebbb9afc3cc1266fc30960 cc=fr act=2023/04/arrete-2023-04-04-423750 words="mardi 11 octobre 2023"
theorem wd_aa6c4d75e420e600 : ¬ ((0 < 2023 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2023 10) ∧ (byYears (2023-1) + start 2023 10 + 11 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 10 11 1).mpr h) (by decide)
-- key=044e1c0ee5e5eab2b3d10d1eb075 cc=be act=arrete/communaute-flamande/2004/2005035041 words="31 avril 2005"
theorem cal_bd7bb89682af730a : ¬ (0 < 2005 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 4) :=
  fun h => absurd ((calendar 2005 4 31).mpr h) (by decide)
-- key=b338d83ad47e71b8fb58030eb074 cc=fr act=2022/02/arrete-2022-02-08-159475 words="vendredi 5 mars 2022"
theorem wd_18653642b4008743 : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 3 5 4).mpr h) (by decide)
-- key=f22f01fb010140734c5a3f131601 cc=dj act=arretes/1946/553-convocation-de-la-1re-session-du-conseil-represe words="mardi 20 avril 1946"
theorem wd_a262925fd26ca06d : ¬ ((0 < 1946 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1946 4) ∧ (byYears (1946-1) + start 1946 4 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1946 4 20 1).mpr h) (by decide)
-- key=efe7677fee1acb4dfedeea063883 cc=mc act=arretes-municipaux/2024/2024-3560-reglementant-le-stationnement-la-circulation-des words="mardi 2 octobre 2024"
theorem wd_58d34b024dcc034e : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2024 10 2 1).mpr h) (by decide)
-- key=f37c8327207eb2be3ccca947de43 cc=tg act=decisions/2025/124-25-anac-dg-portant-amendement-du-reglement-aeronautique-national-togola words="31 juin 2015"
theorem cal_4f22cb70ac4bb009 : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=b77a2b4e8950d50974c1f60033d1 cc=fr act=1990/04/decision-90-110-532464 words="dimanche 29 mars 1990"
theorem wd_57bba0a5fddf74a4 : ¬ ((0 < 1990 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1990 3) ∧ (byYears (1990-1) + start 1990 3 + 29 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1990 3 29 6).mpr h) (by decide)
-- key=7dd1a05f14e7ce511e45561c78d9 cc=mg act=arretes/2016/19397-2016-portant-rectification-de-l-arrete-n2647-2016-men words="Vendredi 20 novembre 2016"
theorem wd_d5c8e81b18d0b9d9 : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 11 20 4).mpr h) (by decide)
-- key=2a53a686dd60c0b3f5a8bbbf52cd cc=ga act=ordonnances/1965/7-du-registre-des-ordonnances-tenu-conformement-a words="jeudi 5 août 1963"
theorem wd_fe64f5a73216b985 : ¬ ((0 < 1963 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1963 8) ∧ (byYears (1963-1) + start 1963 8 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1963 8 5 3).mpr h) (by decide)
-- key=ebb852d6a1ce1aab4a9cca35f667 cc=in act=states/assam/gazette/2026/01/07 words="31st February, 2013"
theorem cal_8bf1ff93f6f9073e : ¬ (0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 2) :=
  fun h => absurd ((calendar 2013 2 31).mpr h) (by decide)
-- key=f0e28c65bdbfa83f858c4f5e0a33 cc=fr act=2025/11/arrete-2025-11-19-657311 words="vendredi 9 janvier 2025"
theorem wd_314fafc5f99d7b82 : ¬ ((0 < 2025 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2025 1) ∧ (byYears (2025-1) + start 2025 1 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 1 9 4).mpr h) (by decide)
-- key=5de2deec6665baf4e55bbf93702b cc=be act=arrete/brussels-capital/2003/2003031496 words="lundi 27 octobre 2002"
theorem wd_6de123c218d49d9d : ¬ ((0 < 2002 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2002 10) ∧ (byYears (2002-1) + start 2002 10 + 27 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2002 10 27 0).mpr h) (by decide)
-- key=f95f807b3c6706c7fe9124944d74 cc=fr act=1991/08/arrete-1991-08-24-172070 words="29 février 1967"
theorem cal_f9881eb7417ec57a : ¬ (0 < 1967 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1967 2) :=
  fun h => absurd ((calendar 1967 2 29).mpr h) (by decide)
-- key=c30e6ae1e74606730750a91cd96c cc=fr act=2014/08/arrete-2014-08-11-374786 words="lundi 22 décembre 2015"
theorem wd_a966126c56a0a321 : ¬ ((0 < 2015 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2015 12) ∧ (byYears (2015-1) + start 2015 12 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2015 12 22 0).mpr h) (by decide)
-- key=f6e7387655212e6789f1e14cd4ea cc=in act=states/jharkhand/gazette/2019/05/30 words="Monday, 14th May, 2019"
theorem wd_647542e698f92621 : ¬ ((0 < 2019 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 5) ∧ (byYears (2019-1) + start 2019 5 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 5 14 0).mpr h) (by decide)
-- key=a688dfd915d01547fb4680873fb6 cc=fr act=2014/12/arrete-2014-11-07-881812 words="mardi 24 septembre 2015"
theorem wd_24d1092dffaba532 : ¬ ((0 < 2015 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2015 9) ∧ (byYears (2015-1) + start 2015 9 + 24 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 9 24 1).mpr h) (by decide)
-- key=3fb2148f89abe6a9b801e507d371 cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="lundi 8 janvier 2027"
theorem wd_dd904fc482dfca86 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=07cf1d62e1882360aac590f3d591 cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_60aef212ef8537d0 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=a4661a8709c4873b59569f7577be cc=in act=states/odisha/gazette/2015/01/15 words="29th February 1994"
theorem cal_9cd16ee3ba82b20a : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=1c5dc45055c81e9aac5101218198 cc=in act=states/odisha/gazette/2015/01/15 words="29th February 1994"
theorem cal_dee53db5e7b48e57 : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=073e4b0ab4adc3bba92a3175af84 cc=sn act=decrets/2005/decret-2005-840 words="samedi 31 mars 2006"
theorem wd_899cb1fc4e402586 : ¬ ((0 < 2006 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 3) ∧ (byYears (2006-1) + start 2006 3 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2006 3 31 5).mpr h) (by decide)
-- key=73a4c102dca7ddc7475d08c98c46 cc=bj act=decrets/2014/2014-171-chargeant-madame-naomie-azaria-honh0ui-ministre words="Mercredi 11 Février 2014"
theorem wd_ff477e450eed212a : ¬ ((0 < 2014 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2014 2) ∧ (byYears (2014-1) + start 2014 2 + 11 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 2 11 2).mpr h) (by decide)
-- key=8b489cc5d9f2d13d6985da444b89 cc=fr act=2025/05/arrete-2025-05-22-662101 words="mardi 2 juillet 2025"
theorem wd_b937e330b61e8776 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=27be855f14951f5759ba8699d431 cc=fr act=2019/05/arrete-2019-05-07-456537 words="jeudi 14 juin 2019"
theorem wd_4eaaeb004fc01dc4 : ¬ ((0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 6) ∧ (byYears (2019-1) + start 2019 6 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 6 14 3).mpr h) (by decide)
-- key=03debe09105e0e866ff72f0b0c8a cc=fr act=2015/12/arrete-2015-12-10-632490 words="lundi 22 janvier 2016"
theorem wd_1f129092f13602c7 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 22 0).mpr h) (by decide)
-- key=b3e108e9f4b34f36d7892b1ad5be cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_75b623f4c73d634c : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=ed1d0bb7558aef5ad67ab2a19f67 cc=be act=arrete/brussels-capital/1997/1997031534 words="31 septembre 1995"
theorem cal_3dbf1b0ef6a4fb37 : ¬ (0 < 1995 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1995 9) :=
  fun h => absurd ((calendar 1995 9 31).mpr h) (by decide)
-- key=33ee08233376ff6802904e4c84bc cc=dj act=decisions/1995/95-0360-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="jeudi 30 juin 1996"
theorem wd_51bfa647c8117577 : ¬ ((0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1996 6) ∧ (byYears (1996-1) + start 1996 6 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1996 6 30 3).mpr h) (by decide)
-- key=e796c097aaf0c7ecf070ce2de7de cc=fr act=2004/06/arrete-2004-06-15-255446 words="jeudi 31 juillet 2004"
theorem wd_974c224fafe2f7e5 : ¬ ((0 < 2004 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 7) ∧ (byYears (2004-1) + start 2004 7 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 7 31 3).mpr h) (by decide)
-- key=a17adf520e25c723488a06705ae8 cc=fr act=1992/12/arrete-1992-11-03-359843 words="29 février 1997"
theorem cal_55d241c4e396bcad : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=875e3769dc60fb0b1d9bcbec9b95 cc=fr act=2019/11/arrete-2019-11-22-424526 words="jeudi 31 janvier 2020"
theorem wd_acbdb9d754b2914c : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 1 31 3).mpr h) (by decide)
-- key=30c41b91a3e451b9011ce7958146 cc=fr act=2016/12/arrete-2016-12-19-664957 words="vendredi 2 février 2017"
theorem wd_028ed64b05c5464e : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 2 2 4).mpr h) (by decide)
-- key=ce26f1a377dedc2c7629049d8ef0 cc=fr act=2011/11/arrete-2011-10-21-810102 words="mardi 1er février 2012"
theorem wd_fc3e516e5eeab00f : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 2 1 1).mpr h) (by decide)
-- key=dde7a958c53fbb16a1adec7d50dc cc=fr act=2011/11/arrete-2011-10-21-810102 words="mardi 1er février 2012"
theorem wd_7982e07313cb3aab : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 2 1 1).mpr h) (by decide)
-- key=deaf50e0992d40a27dbdfebc437b cc=fr act=2006/03/arrete-2006-03-13-818968 words="lundi 18 avril 2006"
theorem wd_2914173c603590df : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 4 18 0).mpr h) (by decide)
-- key=96331b13bd9b458b8e3dccb88dc7 cc=in act=states/jharkhand/gazette/2018/11/02 words="Thursday, 2nd November, 2018"
theorem wd_fec4bfdb3ab6b03b : ¬ ((0 < 2018 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2018 11) ∧ (byYears (2018-1) + start 2018 11 + 2 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 11 2 3).mpr h) (by decide)
-- key=c4fd8f8b6cf80441378322117846 cc=sm act=decreti-legge/2021/97-legge-1-giugno-2021-n-97-aggiornamento-delle-disposizioni words="31 aprile 2022"
theorem cal_a7f2fd4aac136093 : ¬ (0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 4) :=
  fun h => absurd ((calendar 2022 4 31).mpr h) (by decide)
-- key=19187dcbc5cb1cee533592d6e880 cc=mg act=arretes/2008/17224-2008-portant-ouverture-et-organisation-du-concours-d words="Vendredi 02 Novembre 2008"
theorem wd_c7a84e5d3015520c : ¬ ((0 < 2008 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2008 11) ∧ (byYears (2008-1) + start 2008 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 11 2 4).mpr h) (by decide)
-- key=be67f41f25bb60bedf6433a5a52a cc=fr act=2021/09/arrete-2021-09-24-126702 words="mardi 29 février 2022"
theorem cal_35c3608532d64066 : ¬ (0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2022 2) :=
  fun h => absurd ((calendar 2022 2 29).mpr h) (by decide)
-- key=862800e6b97509acb717dcb79a0a cc=fr act=2026/11/arrete-2026-11-06-081212 words="lundi 8 janvier 2027"
theorem wd_59629add4bd6698d : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=a6928253362ef87603ea74835d86 cc=fr act=2025/03/arrete-2025-02-24-293225 words="mardi 23 avril 2025"
theorem wd_f346a4ff5ed4ab32 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 4 23 1).mpr h) (by decide)
-- key=7a90a2c2aeae9999dae9f30e513a cc=fr act=2017/12/arrete-2017-12-12-203296 words="mardi 13 février 2017"
theorem wd_3ac428d2df1a6711 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 2 13 1).mpr h) (by decide)
-- key=ee7a7fedcd2253cd0ed3b74ff70a cc=fr act=2006/03/arrete-2006-03-13-818968 words="lundi 18 avril 2006"
theorem wd_117bc5a01f55db77 : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 4 18 0).mpr h) (by decide)
-- key=867e2a37249e0796d4079e097b04 cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="lundi 8 janvier 2027"
theorem wd_02d7d2910f754884 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=4a8f447aba36eb4975e0c5276176 cc=im act=statutory-documents/2008/sd-0456-market-square-castletown-temporary-suspension-of-parking- words="Thursday 7 June 2008"
theorem wd_c7b71d9ea04b66ed : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2008 6 7 3).mpr h) (by decide)
-- key=6dff8c28647584b6290d0e953f08 cc=in act=states/assam/gazette/2023/10/18 words="31st November, 2023"
theorem cal_78e5249f5225a7fd : ¬ (0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 11) :=
  fun h => absurd ((calendar 2023 11 31).mpr h) (by decide)
-- key=e1bd63c9cbfaae972050e06dff74 cc=be act=arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370 words="29 février 1997"
theorem cal_dd37622a9f74ef4d : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=8ef790db56123d2d2b99b1db8784 cc=fr act=2019/05/arrete-2019-05-07-456537 words="jeudi 21 juin 2019"
theorem wd_c481d95b5fea8e00 : ¬ ((0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2019 6) ∧ (byYears (2019-1) + start 2019 6 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 6 21 3).mpr h) (by decide)
-- key=30916b7cf3f806af1c5ed28f3ce2 cc=fr act=2006/03/arrete-2006-03-03-264431 words="lundi 2 mai 2006"
theorem wd_0b45a911d1841344 : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 5 2 0).mpr h) (by decide)
-- key=23443d617084d3e1e6c56e8e4aea cc=fj act=regulation/2014/maritime-stcw-convention words="31 February 2015"
theorem cal_aa792e6dabb2c2fe : ¬ (0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 2) :=
  fun h => absurd ((calendar 2015 2 31).mpr h) (by decide)
-- key=645af955db2e737401f754e3c7b1 cc=in act=states/odisha/gazette/2015/01/15 words="29th February, 1994"
theorem cal_631e9fdf3fd20570 : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=d2428d0f8c5e218538a15bab7e9a cc=mg act=arretes/2008/17224-2008-portant-ouverture-et-organisation-du-concours-d words="Vendredi 02 Novembre 2008"
theorem wd_3e7e8d8f55cf8e12 : ¬ ((0 < 2008 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2008 11) ∧ (byYears (2008-1) + start 2008 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 11 2 4).mpr h) (by decide)
-- key=b021e8e5142de58c060fb5ffdd77 cc=mg act=arretes/2008/17225-2008-portant-ouverture-et-organisation-du-concours-d words="Vendredi 02 Novembre 2008"
theorem wd_c3658a87550228df : ¬ ((0 < 2008 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2008 11) ∧ (byYears (2008-1) + start 2008 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 11 2 4).mpr h) (by decide)
-- key=8293056fa3022705853d542046dd cc=fr act=2021/12/decision-2021-1352-548741 words="jeudi 16 avril 2019"
theorem wd_9aeca939a25e6ce4 : ¬ ((0 < 2019 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2019 4) ∧ (byYears (2019-1) + start 2019 4 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 4 16 3).mpr h) (by decide)
-- key=3b86fe8dac472bc73bcf39d67736 cc=fr act=2026/10/arrete-2026-09-30-938576 words="jeudi 24 mars 2027"
theorem wd_cf5fd59abe100dfb : ¬ ((0 < 2027 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2027 3) ∧ (byYears (2027-1) + start 2027 3 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2027 3 24 3).mpr h) (by decide)
-- key=663de3e497e4d40ab6635ce095c3 cc=fr act=2025/03/arrete-2025-02-24-293225 words="mardi 23 avril 2025"
theorem wd_bb0aa97cb9d885a2 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 4 23 1).mpr h) (by decide)
-- key=4714ea3ca747d606dc2050e758f2 cc=fr act=2025/03/arrete-2025-02-24-293225 words="mardi 23 avril 2025"
theorem wd_e3b5cc95418eb9e4 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 4 23 1).mpr h) (by decide)
-- key=a5de8babd4f949f1b0d7bbaccd86 cc=fr act=2026/11/arrete-2026-11-06-081212 words="vendredi 7 décembre 2026"
theorem wd_cc55b2b5171648cc : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 12 7 4).mpr h) (by decide)
-- key=31f7aef0ee983234225379df5225 cc=fr act=2002/12/arrete-2002-11-27-600518 words="lundi 30 janvier 2003"
theorem wd_eeecaefc4ebc2e94 : ¬ ((0 < 2003 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2003 1) ∧ (byYears (2003-1) + start 2003 1 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 1 30 0).mpr h) (by decide)
-- key=174510e4610cea82ea06f2d47a61 cc=fr act=2002/12/arrete-2002-11-27-600518 words="lundi 30 janvier 2003"
theorem wd_e3023b370037e963 : ¬ ((0 < 2003 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2003 1) ∧ (byYears (2003-1) + start 2003 1 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 1 30 0).mpr h) (by decide)
-- key=7da93bb2e21aa6d321ccb7dfe19a cc=fr act=2004/06/arrete-2004-06-15-255446 words="jeudi 31 juillet 2004"
theorem wd_8a4ba96026bcb0eb : ¬ ((0 < 2004 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 7) ∧ (byYears (2004-1) + start 2004 7 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 7 31 3).mpr h) (by decide)
-- key=5f8f496f3a53472a521113b5bcea cc=fr act=1999/11/arrete-1999-11-19-579689 words="lundi 23 décembre 1999"
theorem wd_76f95eb1c455b6c1 : ¬ ((0 < 1999 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1999 12) ∧ (byYears (1999-1) + start 1999 12 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1999 12 23 0).mpr h) (by decide)
-- key=e5f712bcc531dae436c01c6c4f66 cc=fr act=1997/01/arrete-1996-12-20-197906 words="mercredi 21 mars 1997"
theorem wd_8062c26601b56d3a : ¬ ((0 < 1997 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1997 3) ∧ (byYears (1997-1) + start 1997 3 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1997 3 21 2).mpr h) (by decide)
-- key=bccf6e31e7566b0694e333c79664 cc=fr act=2011/11/arrete-2011-10-21-810102 words="mardi 1er février 2012"
theorem wd_0fcec98bd7ab04e3 : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 2 1 1).mpr h) (by decide)
-- key=4bb925c266b3b74583daeee38dc3 cc=fj act=regulation/2014/maritime-stcw-convention words="31 February 2015"
theorem cal_27af5cf8e7fd37b7 : ¬ (0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 2) :=
  fun h => absurd ((calendar 2015 2 31).mpr h) (by decide)
-- key=479b6dab59ecfb6eb5e1788c1f77 cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_3ed4f1e2e5fb55da : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=1296f7fd12194584cac70ce24d9f cc=be act=arrete/brussels-capital/1997/1997031534 words="31 septembre 1995"
theorem cal_9f7c97522a2ae780 : ¬ (0 < 1995 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1995 9) :=
  fun h => absurd ((calendar 1995 9 31).mpr h) (by decide)
-- key=4c354ed724593426201a2c901d9c cc=fr act=2026/11/arrete-2026-11-06-081212 words="lundi 8 janvier 2027"
theorem wd_68d8fa082c466f6c : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=7bdbff748db8fdb91c5677d460c3 cc=fr act=2002/12/arrete-2002-11-27-600518 words="lundi 30 janvier 2003"
theorem wd_9f334f8e7d2537d0 : ¬ ((0 < 2003 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2003 1) ∧ (byYears (2003-1) + start 2003 1 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 1 30 0).mpr h) (by decide)
-- key=8d1f306ad5e169036aa9db364500 cc=fr act=2003/05/arrete-2003-05-26-787724 words="vendredi 10 juillet 2003"
theorem wd_33e8df2d39b73cba : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 7 10 4).mpr h) (by decide)
-- key=c1d1aeee5b4dc36307f640578bc8 cc=fr act=1997/02/arrete-1996-12-13-564460 words="29 février 1997"
theorem cal_0b42cb6e440a0f39 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=8d4673cf25fe46892767e7e86446 cc=fr act=2015/12/arrete-2015-12-10-632490 words="lundi 22 janvier 2016"
theorem wd_03f3b3647067227e : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 22 0).mpr h) (by decide)
-- key=55fd43579950ad936d5784236f7f cc=fr act=2011/06/arrete-2011-05-25-142185 words="vendredi 27 juillet 2011"
theorem wd_4ffb57d11a4a2197 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 7 27 4).mpr h) (by decide)
-- key=3b8f912431f9fbd601d0c015a6eb cc=fr act=2006/10/arrete-2006-10-13-610935 words="vendredi 25 novembre 2006"
theorem wd_f3751487536c80c0 : ¬ ((0 < 2006 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2006 11) ∧ (byYears (2006-1) + start 2006 11 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 11 25 4).mpr h) (by decide)
-- key=909322c1aefbe7fa64589f2f1a5b cc=caricom act=ccj-2022-12-aj words="Sunday, 14 May 2018"
theorem wd_adaf4ac0d6091ce6 : ¬ ((0 < 2018 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2018 5) ∧ (byYears (2018-1) + start 2018 5 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2018 5 14 6).mpr h) (by decide)
-- key=9e451ae45f868ae13192fcc716d5 cc=caricom act=ccj-2025-12-aj words="Thursday February 21st, 2018"
theorem wd_dc132be92eea6c35 : ¬ ((0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2018 2) ∧ (byYears (2018-1) + start 2018 2 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 2 21 3).mpr h) (by decide)
-- key=7d2a189743e685a4234a70b44826 cc=in act=states/jharkhand/gazette/2016/06/03 words="Wednesday, 18th March, 2016"
theorem wd_9a360d42633b7438 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 3 18 2).mpr h) (by decide)
-- key=b0852bf3345131c044a8317a616c cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_4c7d3d992a65197d : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=b793eebb0f5cd7d8da4863b35a0e cc=in act=states/jharkhand/gazette/2017/08/11 words="Thursday 3rd July, 2017"
theorem wd_7175339924432674 : ¬ ((0 < 2017 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2017 7) ∧ (byYears (2017-1) + start 2017 7 + 3 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 7 3 3).mpr h) (by decide)
-- key=409fbaf7a3d126b507fd47895a9f cc=be act=arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370 words="29 février 1997"
theorem cal_d7784bc9e0450983 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=9260afb0b3a0b0507fbca47bcf1d cc=sn act=decrets/2005/decret-2005-840 words="samedi 31 mars 2006"
theorem wd_ae61ae24640572f1 : ¬ ((0 < 2006 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 3) ∧ (byYears (2006-1) + start 2006 3 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2006 3 31 5).mpr h) (by decide)
-- key=c840923a8cc678b1672f250009c0 cc=fr act=2022/09/arrete-2022-09-15-299330 words="jeudi 7 octobre 2022"
theorem wd_8a67beea464c9dc4 : ¬ ((0 < 2022 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2022 10) ∧ (byYears (2022-1) + start 2022 10 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 10 7 3).mpr h) (by decide)
-- key=244506af39fdc4e102a828e52fcc cc=fr act=2025/05/arrete-2025-05-22-662101 words="Mardi 2 juillet 2025"
theorem wd_b59988399db0ff49 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=f8798444d33dbd70f041bfb4c2d8 cc=fr act=2025/03/arrete-2025-02-24-293225 words="mardi 23 avril 2025"
theorem wd_c6760d5fbca26c07 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 4 23 1).mpr h) (by decide)
-- key=2b3a9c6854db380dcbe85938399e cc=fr act=2026/11/arrete-2026-11-06-081212 words="lundi 8 janvier 2027"
theorem wd_b3d21e6c85a958e9 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=c0cb7dc2e1332ede84e481de6502 cc=fr act=1999/07/arrete-1999-07-13-211953 words="vendredi 30 septembre 1999"
theorem wd_a55a6461eaaaeca4 : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=b8fbdc97db8dde387c0a964c170c cc=fr act=1999/08/arrete-1999-07-13-212334 words="vendredi 30 septembre 1999"
theorem wd_8422931610a4b7b5 : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=d0cf22060c4f5fce58247a060007 cc=fr act=2019/11/arrete-2019-11-22-424526 words="jeudi 31 janvier 2020"
theorem wd_7dcb0cb1975623c7 : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 1 31 3).mpr h) (by decide)
-- key=8738b844654aaafe589d6fff4f69 cc=fr act=2017/12/arrete-2017-11-15-120905 words="lundi 18 décembre 2018"
theorem wd_d2056dc8f93249ea : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 12 18 0).mpr h) (by decide)
-- key=694edc1331124313f58c76100eec cc=fr act=2011/12/decision-2011-12-13-983127 words="mercredi 18 janvier 2011"
theorem wd_b2090421519cf00e : ¬ ((0 < 2011 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2011 1) ∧ (byYears (2011-1) + start 2011 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2011 1 18 2).mpr h) (by decide)
-- key=7c9d8200ffbeb067e5cdc1f1c9e3 cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="vendredi 7 décembre 2026"
theorem wd_3b0f8686576a3554 : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 12 7 4).mpr h) (by decide)
-- key=d41b4074d085471efe85a91a0c5e cc=im act=statutory-documents/2008/sd-0456-temporary-suspenston-of-parrilng-places-order-2008 words="Thursday 7 June 2008"
theorem wd_5a436fc3e6d3d5f9 : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2008 6 7 3).mpr h) (by decide)
-- key=dd86ab98a1ddde790d8a59f69fd4 cc=in act=states/odisha/gazette/2015/01/15 words="29th February, 1994"
theorem cal_920fbb84619b97a2 : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=0b1f67e9f4d7e7e8bd52b5bde521 cc=sm act=decreti-legge/2021/97-legge-1-giugno-2021-n-97-aggiornamento-delle-disposizioni words="31 aprile 2022"
theorem cal_ea749fd63b97a8e5 : ¬ (0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 4) :=
  fun h => absurd ((calendar 2022 4 31).mpr h) (by decide)
-- key=45f08de350833ac766b3534823ca cc=sm act=decreti-legge/2021/97-legge-1-giugno-2021-n-97-aggiornamento-delle-disposizioni words="31 aprile 2022"
theorem cal_4caaa007133d95fe : ¬ (0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 4) :=
  fun h => absurd ((calendar 2022 4 31).mpr h) (by decide)
-- key=b0c0be285ffa86c350a491a0b5bf cc=rw act=presidential-orders/2011/45-01-fixing-the-electoral-dates-and-the-campaign-period-for words="Monday 06 September 2011"
theorem wd_e55f2abef982f096 : ¬ ((0 < 2011 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2011 9) ∧ (byYears (2011-1) + start 2011 9 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2011 9 6 0).mpr h) (by decide)
-- key=4b9620a6d7cb0bf6c9c39311a0de cc=sn act=decrets/2007/decret-2007-1154-jo6467 words="lundi 10 avril 2008"
theorem wd_2550a1364c830af5 : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 4 10 0).mpr h) (by decide)
-- key=8cfd66d0eb179194f671a02feeea cc=sn act=decrets/2007/decret-2007-1154 words="lundi 10 avril 2008"
theorem wd_9aa01233fdc5c15a : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 4 10 0).mpr h) (by decide)
-- key=9bb9034830cfba4eb87571956552 cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 30 novembre 2020"
theorem wd_f07e12ef4c7c84f5 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 30 3).mpr h) (by decide)
-- key=283be7e8df98cf6c8c0562a4606e cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 30 novembre 2020"
theorem wd_b67f21198a48f71f : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 30 3).mpr h) (by decide)
-- key=d42730fa02dd29d4523735a12345 cc=fr act=1999/08/arrete-1999-07-13-212334 words="vendredi 30 septembre 1999"
theorem wd_0d2603a38419e239 : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=f9b7f83e384801fc72926b62ee41 cc=fr act=2016/12/arrete-2016-12-19-664957 words="vendredi 2 février 2017"
theorem wd_491c7b12e40edb88 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 2 2 4).mpr h) (by decide)
-- key=3f86a42f188eed07b640e55df5f3 cc=fr act=2015/04/arrete-2015-04-16-509138 words="mardi 27 mai 2015"
theorem wd_7d89c425941f95c9 : ¬ ((0 < 2015 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2015 5) ∧ (byYears (2015-1) + start 2015 5 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 5 27 1).mpr h) (by decide)
-- key=fcb3c1c192bb43f9682b48957a3b cc=fr act=2006/10/arrete-2006-10-13-610935 words="vendredi 25 novembre 2006"
theorem wd_649e922bfc2f2488 : ¬ ((0 < 2006 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2006 11) ∧ (byYears (2006-1) + start 2006 11 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 11 25 4).mpr h) (by decide)
-- key=088afdadb5947b9c76e75a3988f8 cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="lundi 8 janvier 2027"
theorem wd_4cbce85457c0f824 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=f62b31e3185c2b77f2e6d5e88b17 cc=bj act=decrets/2014/2014-171-chargeant-madame-naomie-azaria-honh0ui-ministre words="Mercredi 11 Février 2014"
theorem wd_cbab677fab8c7e39 : ¬ ((0 < 2014 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2014 2) ∧ (byYears (2014-1) + start 2014 2 + 11 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 2 11 2).mpr h) (by decide)
-- key=804de21436da5b90d413b9505975 cc=in act=acts words="Tuesday, June 4, 2020"
theorem wd_532e2aabb584bed5 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 6 4 1).mpr h) (by decide)
-- key=26e35c2eadb8fcdb1491c5a96a2c cc=fr act=2025/05/arrete-2025-05-26-662160 words="mardi 2 juillet 2025"
theorem wd_d16c0f07541e15ed : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=c5944164831af84cbcd4780d68af cc=fr act=2025/05/arrete-2025-05-22-662131 words="mardi 2 juillet 2025"
theorem wd_51a3bea374eaf960 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=1b6aa61aab3d5c3d5bc794114067 cc=fr act=2025/05/arrete-2025-05-22-662101 words="mardi 2 juillet 2025"
theorem wd_a922aa352304df05 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=826c2c859d3c5e1b9b1c155cd071 cc=fr act=1997/02/arrete-1996-12-13-564460 words="29 février 1997"
theorem cal_25e2fb7f6bf04603 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=f9f670ade34a845fa5d530d2f6e8 cc=fr act=2017/12/arrete-2017-11-15-120905 words="lundi 18 décembre 2018"
theorem wd_f8fd67a7eb16c58a : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 12 18 0).mpr h) (by decide)
-- key=5e83ccaa9e4a48d7d4daded626d6 cc=fr act=2010/11/arrete-2010-10-26-105397 words="mardi 2 février 2011"
theorem wd_58138946ba42e650 : ¬ ((0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 2) ∧ (byYears (2011-1) + start 2011 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 2 2 1).mpr h) (by decide)
-- key=f868aed8e8c9d9e3c49f3db5e68e cc=fr act=2011/12/decision-2011-12-13-983127 words="mercredi 18 janvier 2011"
theorem wd_0a97edd27e64ac5d : ¬ ((0 < 2011 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2011 1) ∧ (byYears (2011-1) + start 2011 1 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2011 1 18 2).mpr h) (by decide)
-- key=1dd0830eefee881af2809ab68b35 cc=fr act=2011/06/arrete-2011-05-25-142185 words="vendredi 27 juillet 2011"
theorem wd_a1eb85599af0ff87 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 7 27 4).mpr h) (by decide)
-- key=a645d081dca8ebdf60f553a3b293 cc=br act=decreto/1874/decreto-5570-de-1874 words="29 de Fevereiro de 1871"
theorem cal_44b7a601a2a8d624 : ¬ (0 < 1871 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1871 2) :=
  fun h => absurd ((calendar 1871 2 29).mpr h) (by decide)
-- key=e91b4ba1db2aeb7f00d9cc1a3d2a cc=caricom act=ccj-2020-10-aj words="Monday 29th May, 2020"
theorem wd_f9942e3d447961cd : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 5 29 0).mpr h) (by decide)
-- key=1855bf2e98672a3174691a3f006c cc=osce act=PC-DEC-184 words="Friday, 5 September 1977"
theorem wd_78398b789d70c5a7 : ¬ ((0 < 1977 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1977 9) ∧ (byYears (1977-1) + start 1977 9 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1977 9 5 4).mpr h) (by decide)
-- key=7a9820178e1c92181a35ea145e8c cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="lundi 8 janvier 2027"
theorem wd_dcac3c9bec19cb8b : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=98186e5b7ffeacaee8981d00141f cc=lr act=acts/2022/whistle-blower-act words="Thursday, July 21, 2021"
theorem wd_2a3dfcac2fb51f35 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 7 21 3).mpr h) (by decide)
-- key=4244f6783804b74f0a62a4e3758d cc=lr act=acts/2022/witness-protection-act words="Thursday, July 21, 2021"
theorem wd_882ae708a14c3cd7 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 7 21 3).mpr h) (by decide)
-- key=1c730edb4cd546e426fad36a5dd8 cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_6c22b321705e8095 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=3d67effb1360b9bdf0096e655daa cc=in act=states/odisha/gazette/2015/01/15 words="29th February, 1994"
theorem cal_f95d058326f644bf : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=a8198b6f73dd9b29a6a10d18454e cc=sm act=decreti-legge/2021/97-legge-1-giugno-2021-n-97-aggiornamento-delle-disposizioni words="31 aprile 2022"
theorem cal_36a72728b1dbeab8 : ¬ (0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 4) :=
  fun h => absurd ((calendar 2022 4 31).mpr h) (by decide)
-- key=74b0bcd147aea21d3218f92956df cc=sn act=decrets/2007/decret-2007-1154 words="lundi 10 avril 2008"
theorem wd_9eeb442bae351aa5 : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 4 10 0).mpr h) (by decide)
-- key=f2cd6ba87d1863f337753b97dc4f cc=fr act=2025/05/arrete-2025-05-26-662160 words="mardi 2 juillet 2025"
theorem wd_08282b1b6ad27688 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=5511bd5e8843c646704e320bd85f cc=fr act=2020/03/arrete-2020-02-10-697212 words="mardi 1er avril 2020"
theorem wd_8eb7eec50a261ab8 : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 4 1 1).mpr h) (by decide)
-- key=7a5761eca88e6594fed34565fe05 cc=fr act=2026/11/arrete-2026-11-06-081212 words="lundi 8 janvier 2027"
theorem wd_6e97e47986846057 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=7b838cc3ed6b594d623021549e21 cc=fr act=1999/11/arrete-1999-11-19-579689 words="lundi 23 décembre 1999"
theorem wd_0f35fb55e0dabd74 : ¬ ((0 < 1999 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1999 12) ∧ (byYears (1999-1) + start 1999 12 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1999 12 23 0).mpr h) (by decide)
-- key=f5c374d54afb618876e15cb58018 cc=fr act=1992/12/arrete-1992-11-03-359843 words="29 février 1997"
theorem cal_cedb29fcdb7580d9 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=8cba4ff51b6972e4d9988c57833b cc=fr act=2019/05/arrete-2019-05-07-456537 words="jeudi 14 juin 2019"
theorem wd_ef1214d0b2434b3e : ¬ ((0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 6) ∧ (byYears (2019-1) + start 2019 6 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 6 14 3).mpr h) (by decide)
-- key=84f48a9ff986e53b5502dff20775 cc=fr act=2010/11/arrete-2010-10-26-105397 words="mardi 2 février 2011"
theorem wd_11de66715e3de6d8 : ¬ ((0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 2) ∧ (byYears (2011-1) + start 2011 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 2 2 1).mpr h) (by decide)
-- key=4fa75d2bfbc042926489de8bb9f7 cc=br act=decreto/1874/decreto-5570-de-1874 words="29 de Fevereiro de 1871"
theorem cal_c711868c7f724f16 : ¬ (0 < 1871 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1871 2) :=
  fun h => absurd ((calendar 1871 2 29).mpr h) (by decide)
-- key=a455551f5ab352e4dfed457865b7 cc=eu act=eu-legislation/instruments/31986R4094.md words="Monday 5 January 1986"
theorem wd_84e2c81014b316af : ¬ ((0 < 1986 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1986 1) ∧ (byYears (1986-1) + start 1986 1 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1986 1 5 0).mpr h) (by decide)
-- key=858c447bfc342a697db96e034e25 cc=in act=states/tamil-nadu/gazette/2019/12/04 words="TUESDAY, DECEMBER 4,  2019"
theorem wd_cd29ce6fe148c20e : ¬ ((0 < 2019 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2019 12) ∧ (byYears (2019-1) + start 2019 12 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2019 12 4 1).mpr h) (by decide)
-- key=f2e5403d6a2a10b7e2bded4e4bae cc=in act=states/jharkhand/gazette/2016/12/08 words="Tuesday 21th November, 2016"
theorem wd_0bf0d1f4368e9f3c : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2016 11 21 1).mpr h) (by decide)
-- key=526e6b8fff85776ec71513ed8330 cc=sn act=decrets/2007/decret-2007-1154-jo6467 words="lundi 10 avril 2008"
theorem wd_957a2b558217bf3a : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 10 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 4 10 0).mpr h) (by decide)
-- key=e4a488e82ee3c4c8cb53392abb2b cc=dj act=decisions/1995/95-0360-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="jeudi 23 juin 1996"
theorem wd_bf213620d1a80a06 : ¬ ((0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1996 6) ∧ (byYears (1996-1) + start 1996 6 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1996 6 23 3).mpr h) (by decide)
-- key=7875ea7693680d677ee2c7f241d8 cc=fr act=2015/12/arrete-2015-12-10-632490 words="lundi 22 janvier 2016"
theorem wd_4904874279b3c07f : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 22 0).mpr h) (by decide)
-- key=513f0270b56d189a81f3810e3cce cc=fr act=2011/06/arrete-2011-05-25-142185 words="vendredi 27 juillet 2011"
theorem wd_ba13bf1c682f4c06 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 7 27 4).mpr h) (by decide)
-- key=c6950cbcec92b852cf9e8275a399 cc=fr act=2011/06/arrete-2011-05-25-142185 words="vendredi 27 juillet 2011"
theorem wd_845fa131e75149f3 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 7 27 4).mpr h) (by decide)
-- key=9192e0a5ec63d1705776da03f142 cc=fr act=2009/01/arrete-2009-01-08-094489 words="lundi 29 février 2009"
theorem cal_2acfdd4c5cb51737 : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=d05a3b01fe4447689401b020a09b cc=fr act=2006/03/arrete-2006-03-03-264431 words="lundi 2 mai 2006"
theorem wd_5c1ed2b2bdc0c5ea : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 5 2 0).mpr h) (by decide)
-- key=2177a2fadaad68a40602e60fef08 cc=lr act=acts/2022/whistle-blower-act words="Thursday, July 21, 2021"
theorem wd_750502de3240219b : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 7 21 3).mpr h) (by decide)
-- key=6b352291a13e35efa34c61a02a60 cc=in act=central/gazette/2021/08/05 words="31 November 2021"
theorem cal_914a520f58912734 : ¬ (0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 11) :=
  fun h => absurd ((calendar 2021 11 31).mpr h) (by decide)
-- key=b6519e898a5bebdc2a2473aafa50 cc=mg act=arretes/2013/2825-2013-portant-ouverture-et-organisation-du-concours-d words="vendredi 29 février 2013"
theorem cal_8e75b87ab80f4aa9 : ¬ (0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2013 2) :=
  fun h => absurd ((calendar 2013 2 29).mpr h) (by decide)
-- key=7903f527f95f44abf6b9851eb4dd cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 24 mars 2021"
theorem wd_c7102f4ab5ae322c : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 3 24 3).mpr h) (by decide)
-- key=1b5b0692f1f03a11cbb143c9b883 cc=fr act=2003/05/arrete-2003-05-26-787724 words="vendredi 10 juillet 2003"
theorem wd_eb5306292880a8cc : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 7 10 4).mpr h) (by decide)
-- key=9969163443962bda3ad3a9de19af cc=fr act=2019/11/arrete-2019-11-22-424526 words="jeudi 31 janvier 2020"
theorem wd_c57a7bde78e31a8c : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 1 31 3).mpr h) (by decide)
-- key=40b8fdcfede9963538b9a46349ed cc=fr act=2016/12/arrete-2016-12-19-664957 words="vendredi 2 février 2017"
theorem wd_d7dcfa11e067cb9f : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 2 2 4).mpr h) (by decide)
-- key=e2bb36a97424f1d84d4c79d44271 cc=fr act=2010/11/arrete-2010-10-26-105397 words="mardi 2 février 2011"
theorem wd_3bf3ba83f092bc28 : ¬ ((0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 2) ∧ (byYears (2011-1) + start 2011 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 2 2 1).mpr h) (by decide)
-- key=7f1b39d12c001ae6ab3f61cddd99 cc=in act=states/odisha/gazette/2015/01/15 words="29th February 1994"
theorem cal_73d5f34c2061f3f2 : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=7d438be32fe63aafa8bbc2e4bfe5 cc=in act=states/odisha/gazette/2015/01/15 words="29th February 1994"
theorem cal_9d76640969a457ac : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=955fde580fc11411dba8af9d5c3c cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 30 novembre 2020"
theorem wd_5ef1be80dad235a5 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 30 3).mpr h) (by decide)
-- key=71f1ef8cb6b1cda5c29223567774 cc=fr act=2025/05/arrete-2025-05-22-662131 words="Mardi 2 juillet 2025"
theorem wd_3dcec2922cc510f0 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=484375d457f067319a9385178122 cc=fr act=2003/12/arrete-2003-12-17-415945 words="vendredi 12 janvier 2004"
theorem wd_0f3a33675d49f65d : ¬ ((0 < 2004 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2004 1) ∧ (byYears (2004-1) + start 2004 1 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 1 12 4).mpr h) (by decide)
-- key=8f946a2c10626f51c6b0f996b4d9 cc=fr act=2003/12/arrete-2003-12-17-415945 words="vendredi 12 janvier 2004"
theorem wd_2dc80d8f9e05eae3 : ¬ ((0 < 2004 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2004 1) ∧ (byYears (2004-1) + start 2004 1 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 1 12 4).mpr h) (by decide)
-- key=506c1cce9a7faaa93410a984a25d cc=fr act=2019/03/arrete-2019-03-27-277326 words="vendredi 5 octobre 2019"
theorem wd_428f1633c983a261 : ¬ ((0 < 2019 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2019 10) ∧ (byYears (2019-1) + start 2019 10 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 10 5 4).mpr h) (by decide)
-- key=29ae683ae33a8133b0259b644e5f cc=unts act=unts-i-46206 words="lundi 30 mars 2008"
theorem wd_4288a688fae3a269 : ¬ ((0 < 2008 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2008 3) ∧ (byYears (2008-1) + start 2008 3 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 3 30 0).mpr h) (by decide)
-- key=990ef0a9a7bf74f52f9f10ce0fb8 cc=caricom act=ccj-2019-3-oj words="Friday 15 December 2018"
theorem wd_0842c70f0e91fd58 : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2018 12 15 4).mpr h) (by decide)
-- key=1d3124c6128b933d441bf6b7f7d9 cc=im act=statutory-documents/2008/sd-0456-temporary-suspenston-of-parrilng-places-order-2008 words="Thursday 7 June 2008"
theorem wd_d05196745c089b2a : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2008 6 7 3).mpr h) (by decide)
-- key=d80648c739b0b6369ea697b4e72c cc=in act=states/odisha/gazette/2015/01/15 words="29th February 1994"
theorem cal_d6d3560a69fb30d9 : ¬ (0 < 1994 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1994 2) :=
  fun h => absurd ((calendar 1994 2 29).mpr h) (by decide)
-- key=fc6be2ac7bca0b30755938a9dacb cc=fr act=2021/12/decision-2021-1352-548741 words="jeudi 16 avril 2019"
theorem wd_b1b44e812b6a3c4d : ¬ ((0 < 2019 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2019 4) ∧ (byYears (2019-1) + start 2019 4 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 4 16 3).mpr h) (by decide)
-- key=0d6039e47eb99b93965f1082fa9f cc=fr act=2026/11/arrete-2026-11-06-081212 words="vendredi 7 décembre 2026"
theorem wd_3920333dd84d64ea : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 12 7 4).mpr h) (by decide)
-- key=a1fc6854eb562212802234927ec9 cc=fr act=1999/07/arrete-1999-07-13-211953 words="vendredi 30 septembre 1999"
theorem wd_3d7218bfb4e179dd : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 9 30 4).mpr h) (by decide)
-- key=ab12472ab34d9d7e5ca7e91f26de cc=fr act=textes/arrete/2026/arrete-2026-09-22-925488 words="jeudi 24 mars 2027"
theorem wd_6cb8680b7ff12c84 : ¬ ((0 < 2027 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2027 3) ∧ (byYears (2027-1) + start 2027 3 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2027 3 24 3).mpr h) (by decide)
-- key=712ccfa31a7e7756a63eed0e0ee6 cc=dj act=decisions/1995/95-0360-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="jeudi 30 juin 1996"
theorem wd_433af99a2f5540ac : ¬ ((0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1996 6) ∧ (byYears (1996-1) + start 1996 6 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1996 6 30 3).mpr h) (by decide)
-- key=f62fdac362fcff4ceafd2b391be3 cc=dj act=decisions/1995/95-0360-pr-en-periodes-dinterruption-des-classes-pour-lannee-1 words="jeudi 23 juin 1996"
theorem wd_1a7133fbf90081ee : ¬ ((0 < 1996 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1996 6) ∧ (byYears (1996-1) + start 1996 6 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1996 6 23 3).mpr h) (by decide)
-- key=d37085035cc918213854b3599748 cc=mg act=arretes/2020/26989-2020-portant-ouverture-et-organisation-du-concours-d words="Vendredi 15 janvier 2020"
theorem wd_01eeb063e8bfcd69 : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 1 15 4).mpr h) (by decide)
-- key=b9b18eac6b34e4b690e9fbed6b95 cc=br act=acts/decreto/2020/48745 words="31 de junho de 2021"
theorem cal_faf72383ecb0399e : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=285526bf18ff2ca0b4409a0e6348 cc=fr act=2025/03/arrete-2025-02-24-293225 words="Mardi 23 avril 2025"
theorem wd_599053359e51c133 : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 4 23 1).mpr h) (by decide)
-- key=7274659fa35267a56cd46a199ffc cc=fr act=2004/06/arrete-2004-06-15-255446 words="jeudi 31 juillet 2004"
theorem wd_27cf549f4bcbd866 : ¬ ((0 < 2004 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 7) ∧ (byYears (2004-1) + start 2004 7 + 31 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 7 31 3).mpr h) (by decide)
-- key=6191ca71dc504462e8d253f0ebe0 cc=fr act=2010/11/arrete-2010-10-26-105397 words="mardi 2 février 2011"
theorem wd_4e13b7c2b4532f87 : ¬ ((0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2011 2) ∧ (byYears (2011-1) + start 2011 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 2 2 1).mpr h) (by decide)
-- key=8f0b3c9fbdfd84a766570e287a44 cc=fr act=2011/11/arrete-2011-10-21-810102 words="mardi 1er février 2012"
theorem wd_61438be9263e1877 : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 2 1 1).mpr h) (by decide)
-- key=5670001e486ea0ba81cddfe7c24e cc=fr act=2014/03/arrete-2014-03-03-711334 words="vendredi 24 juillet 2014"
theorem wd_93dfe4a0adcc7a6d : ¬ ((0 < 2014 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2014 7) ∧ (byYears (2014-1) + start 2014 7 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2014 7 24 4).mpr h) (by decide)
-- key=6500858d00c4fbd3c87bbe6e6ba6 cc=fr act=2014/03/arrete-2014-03-03-711334 words="vendredi 24 juillet 2014"
theorem wd_f211500bb484d9b5 : ¬ ((0 < 2014 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2014 7) ∧ (byYears (2014-1) + start 2014 7 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2014 7 24 4).mpr h) (by decide)
-- key=8e62ea15ce1a7af43dc7043cfcff cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="lundi 8 janvier 2027"
theorem wd_74c5863d75728c07 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=21582aa127752b832291f403eda0 cc=fr act=textes/arrete/2026/arrete-2026-11-06-083040 words="vendredi 7 décembre 2026"
theorem wd_30daf7113c0105f9 : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 12 7 4).mpr h) (by decide)
-- key=29948d6c5553eede329eb6cc0a4f cc=lr act=acts/2022/witness-protection-act words="Thursday, July 21, 2021"
theorem wd_ae4a1b3dc8f29cc7 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 7 21 3).mpr h) (by decide)
-- key=3abcb827d568b84eddbfa09441da cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_5169175577c19631 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=10cd9caade16d2746f17948253f5 cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_f306f2933bde53c4 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=8ce3c6c342a94f88506f07ecbd5b cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_576dd4969eda908e : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=73f8de0c182e85ad84c94847d05c cc=mg act=arretes/2021/6635-2021-modifiant-et-completant-les-dispositions-de-l words="jeudi 30 novembre 2020"
theorem wd_9718252a716633d6 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 30 3).mpr h) (by decide)
-- key=5ce310f5ed49828170fd485a5a33 cc=fr act=2025/05/arrete-2025-05-22-662131 words="mardi 2 juillet 2025"
theorem wd_9fea4f663f77433c : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=589c9477e08a001a9845e1d9f10f cc=fr act=2025/05/arrete-2025-05-26-662160 words="Mardi 2 juillet 2025"
theorem wd_6a4f716b53069d15 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=502938381a112a3a37ae1fd0817d cc=fr act=2022/09/arrete-2022-09-15-299330 words="jeudi 7 octobre 2022"
theorem wd_4f782df8090a346f : ¬ ((0 < 2022 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2022 10) ∧ (byYears (2022-1) + start 2022 10 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 10 7 3).mpr h) (by decide)
-- key=e569e7def4629e52c14a37e36a29 cc=fr act=2020/03/arrete-2020-02-10-697212 words="mardi 1er avril 2020"
theorem wd_87157a480036140b : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 4 1 1).mpr h) (by decide)
-- key=fd2da7d6e1636641e2a37a1de34a cc=fr act=2026/11/arrete-2026-11-06-081212 words="lundi 8 janvier 2027"
theorem wd_b34bfedbbc68b557 : ¬ ((0 < 2027 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2027 1) ∧ (byYears (2027-1) + start 2027 1 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2027 1 8 0).mpr h) (by decide)
-- key=ff7d02ecbb6906ce8ad313e7ec2f cc=fr act=1997/01/arrete-1996-12-20-197906 words="mercredi 21 mars 1997"
theorem wd_3970d3d57494a7b6 : ¬ ((0 < 1997 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1997 3) ∧ (byYears (1997-1) + start 1997 3 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1997 3 21 2).mpr h) (by decide)
-- key=f112f0bf801907e5cb6b511564a3 cc=fr act=2019/05/arrete-2019-05-07-456537 words="jeudi 14 juin 2019"
theorem wd_a9970f049619588a : ¬ ((0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 6) ∧ (byYears (2019-1) + start 2019 6 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 6 14 3).mpr h) (by decide)
-- key=7fc0ad42b59bd331822b21e56f37 cc=fr act=2015/04/arrete-2015-04-16-509138 words="mardi 27 mai 2015"
theorem wd_2e91ca026b73bbb3 : ¬ ((0 < 2015 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2015 5) ∧ (byYears (2015-1) + start 2015 5 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 5 27 1).mpr h) (by decide)
-- key=r:a6816e08b5f5fcc2756f0e1ac1ed85dd cc=mx act=acts/reglamento/2003 words="viernes 29 de julio de 2003"
theorem wd_d5ea0c32f7dafc34 : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 7 29 4).mpr h) (by decide)
end FY.D03
