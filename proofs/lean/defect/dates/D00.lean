-- proof-id: pf-67641c5fa1c3
import Week
-- formal-yield 17 Dec 2026: defect theorems for confirmed errors found first by scripts (proved_by, never found_by).
-- Each states that the printed date words cannot be right, and follows from the proved general theorem `weekday` or `calendar`.
namespace FY.D00
-- key=r:16283cad7600a3bff1afa14aa4c9b923 cc=be act=loi/economie-pme-classes-moyennes-energie/2016/2016011493 words="00 décembre 2016"
theorem cal_8e80f063f01a0d50 : ¬ (0 < 2016 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2016 12) :=
  fun h => absurd ((calendar 2016 12 0).mpr h) (by decide)
-- key=r:e7c754f78f2bbbac769f418bb83c2091 cc=be act=besl/vlaamse-regering/2023/07-07-1038618/text words="29 februari 2026"
theorem cal_1d8e3127e1264f10 : ¬ (0 < 2026 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2026 2) :=
  fun h => absurd ((calendar 2026 2 29).mpr h) (by decide)
-- key=r:5dc3d0e745c8ca5ec421b6fda40c7b4e cc=be act=besl/minister/2015/06-15-1025648/text words="31 juni 2014"
theorem cal_b051bfffbd4641d6 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:ac99382d3cb320f123e432ee2c0d5e74 cc=mx act=acts/ley/2010 words="jueves 17 de marzo de 2004"
theorem wd_4942db9db9d24bcd : ¬ ((0 < 2004 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2004 3) ∧ (byYears (2004-1) + start 2004 3 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 3 17 3).mpr h) (by decide)
-- key=r:f0d5982176be59787d6215e3fa125492 cc=mx act=acts/ley/2022/scjn-161609 words="miércoles 21 de enero de 2022"
theorem wd_9ef1affe1c53dc93 : ¬ ((0 < 2022 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2022 1) ∧ (byYears (2022-1) + start 2022 1 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2022 1 21 2).mpr h) (by decide)
-- key=r:98387ac2a8015bb2bb6d4912ed2d6e24 cc=br act=acts/lei/2018/2.136 words="0 de julho de 2018"
theorem cal_a6f8b47b8ff002b5 : ¬ (0 < 2018 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2018 7) :=
  fun h => absurd ((calendar 2018 7 0).mpr h) (by decide)
-- key=r:fab935a208b95234c9afe759fc6035b2 cc=cr act=municipal/puntarenas/2024/reforma-reglamento-autonomo-de-organizacion-y-funcionamiento words="viernes 18 febrero del 2016"
theorem wd_e5df7ad74b881fc0 : ¬ ((0 < 2016 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 2) ∧ (byYears (2016-1) + start 2016 2 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 2 18 4).mpr h) (by decide)
-- key=r:77592015f18c364beadbe1409eaea5e7 cc=us act=1997/97-21257 words="Saturday, July 14, 1997"
theorem wd_672da91b496f4da3 : ¬ ((0 < 1997 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1997 7) ∧ (byYears (1997-1) + start 1997 7 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1997 7 14 5).mpr h) (by decide)
-- key=r:58f7c9013ebdc8f9d3957b18311f1b4c cc=cr act=municipal/siquirres/2013/reglamento-para-regular-el-funcionamiento-y-operacion-del-ce words="lunes 16 de octubre del 2013"
theorem wd_54cfdde6395de063 : ¬ ((0 < 2013 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2013 10) ∧ (byYears (2013-1) + start 2013 10 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 10 16 0).mpr h) (by decide)
-- key=r:17b608dc74258b9850ab9d4c7b766626 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_68e945eb3ef45ef4 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:3819411cbaf6ccb89fe8a201a4286a57 cc=cr act=municipal/paraiso/2021/reglamento-para-el-funcionamiento-de-fondos-de-caja-chica words="Martes 3 de marzo del 2021"
theorem wd_46d4b0a227e713a6 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 3 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 3 3 1).mpr h) (by decide)
-- key=r:416a8835f18dcdf353f43bb1c5552d7f cc=mx act=ley/2006/ley-de-responsabilidad-civil-para-la-proteccion-del-derecho words="miércoles 19 de mayo de 2006"
theorem wd_484f507af22ec41a : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 5 19 2).mpr h) (by decide)
-- key=r:ca3edd5eeacc46d7ba3d5371430d4159 cc=ec act=acts/ordenanza/2023/2023-001-op-gadpeo-cb words="miércoles 12 de abril de 2001"
theorem wd_ae3e7b408642f8a9 : ¬ ((0 < 2001 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2001 4) ∧ (byYears (2001-1) + start 2001 4 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2001 4 12 2).mpr h) (by decide)
-- key=r:de3a4914a4e4ff4d07a6059ec3ffb0e7 cc=mx act=acts/reglamento/2003 words="martes 15 de agosto de 2003"
theorem wd_02ad239d46331bab : ¬ ((0 < 2003 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2003 8) ∧ (byYears (2003-1) + start 2003 8 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 8 15 1).mpr h) (by decide)
-- key=r:505f41e7584159fc0cca3d6a9c58a35c cc=ec act=acuerdos/2020/acuerdo-mpceip-dmpceip-2020-0086-crear-el-registro words="viernes 23 de abril de 2016"
theorem wd_c47c631d7521c3d9 : ¬ ((0 < 2016 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 4) ∧ (byYears (2016-1) + start 2016 4 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 4 23 4).mpr h) (by decide)
-- key=r:b6c5d446728c51a1f6c7e689eaff60ce cc=us act=executive-orders/eo-13100 words="Thursday, August 25, 1998"
theorem wd_24d6fbd6eda48ecf : ¬ ((0 < 1998 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1998 8) ∧ (byYears (1998-1) + start 1998 8 + 25 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1998 8 25 3).mpr h) (by decide)
-- key=r:26c5bf218e1831113b59952d5977589f cc=pt act=legislacao/decreto-lei/1937/27xxx/27633 words="32 de Outubro de 1933"
theorem cal_a17eb85ee12a4706 : ¬ (0 < 1933 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1933 10) :=
  fun h => absurd ((calendar 1933 10 32).mpr h) (by decide)
-- key=r:725bf728c587e472be8dc652333ea091 cc=it act=normativa/decreto-legislativo/2000/267 words="29 febbraio 2022"
theorem cal_483e4b0196011ada : ¬ (0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2022 2) :=
  fun h => absurd ((calendar 2022 2 29).mpr h) (by decide)
-- key=r:05b479b352985b2df69ab750345ac8d1 cc=cr act=municipal/heredia/2003/reforma-tarifa-por-hora-de-estacionamiento-autorizado-de-la words="martes 15 de febrero del 2003"
theorem wd_ba8e7939d9fb05ac : ¬ ((0 < 2003 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2003 2) ∧ (byYears (2003-1) + start 2003 2 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 2 15 1).mpr h) (by decide)
-- key=r:14fde3edd4de7bbd0494827aa5467a40 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_4aa67ca7f21282c1 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:d06ee17ab3cab08e875f1c07b12eda52 cc=nl act=acts/s-hertogenbosch/regeling/undated/regeling-2026-CVDR321949 words="29 februari 2011"
theorem cal_e2c5cd2b37726830 : ¬ (0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2011 2) :=
  fun h => absurd ((calendar 2011 2 29).mpr h) (by decide)
-- key=r:fcf4fd0851f87962ea222400ad682b8c cc=au act=acts/instrument/2026/F2026L01435 words="31 November 2026"
theorem cal_70506a0617852db9 : ¬ (0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 11) :=
  fun h => absurd ((calendar 2026 11 31).mpr h) (by decide)
-- key=r:2bc09f2d2a7b03668dec63752ba5d825 cc=cr act=municipal/montes-de-oca/2008/reglamento-de-donaciones-de-la-municipalidad-de-montes-de-oc words="lunes 20 de diciembre del 2007"
theorem wd_67c5b24a0553f7f6 : ¬ ((0 < 2007 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2007 12) ∧ (byYears (2007-1) + start 2007 12 + 20 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 12 20 0).mpr h) (by decide)
-- key=r:5a083dc5549262ca3f22264386a223cf cc=cr act=municipal/alajuela/2007/reforma-reglamento-interno-para-el-otorgamiento-de-aportes-y words="martes 30 de julio del 2007"
theorem wd_2d513d0943411c96 : ¬ ((0 < 2007 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2007 7) ∧ (byYears (2007-1) + start 2007 7 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2007 7 30 1).mpr h) (by decide)
-- key=r:ca6a59cf919dde6fdf9e5a165e841ccc cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_645e6669de6b98ac : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:3e6c6b6faad842f07f5443c5efb0fe04 cc=br act=lei/1952/lei-1713-de-1952 words="32 de dezembro de 1949"
theorem cal_e83ab73bdaec79b8 : ¬ (0 < 1949 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1949 12) :=
  fun h => absurd ((calendar 1949 12 32).mpr h) (by decide)
-- key=r:fe0584f844d77c88319af20e6b79af90 cc=us act=2004/04-19374 words="Wednesday, April 21, 2003"
theorem wd_027415975640d7b0 : ¬ ((0 < 2003 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2003 4) ∧ (byYears (2003-1) + start 2003 4 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2003 4 21 2).mpr h) (by decide)
-- key=r:4fc326ebb39abe68096358aa031e4cec cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_f34baed98db45e7f : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:a166b2f89ad752744d7ee6ae4a346d2d cc=mx act=acts/reglamento/2020/8907 words="JUEVES 27 DE MARZO DE 2020"
theorem wd_4b3ee269fd1ad4cf : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 27 3).mpr h) (by decide)
-- key=r:2132aa4b45ecefe45edf8e9c4c67e7e8 cc=ar act=acts/ordenanza/2006/8415 words="LUNES 20 DE DICIEMBRE DE 2001"
theorem wd_31aaff9872613124 : ¬ ((0 < 2001 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2001 12) ∧ (byYears (2001-1) + start 2001 12 + 20 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2001 12 20 0).mpr h) (by decide)
-- key=r:9b75082af0c12618a62b7e99d1536a8a cc=lu act=acts/div/1998/1998-12-04-n1 words="00 juin 1999"
theorem cal_c4a4128d0b27e62d : ¬ (0 < 1999 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 1999 6) :=
  fun h => absurd ((calendar 1999 6 0).mpr h) (by decide)
-- key=r:69c666f523fcace4575942aaedf372db cc=cr act=municipal/la-union/2024/reglamento-para-regular-el-funcionamiento-y-operacion-de-la words="jueves 15 de marzo de 2024"
theorem wd_1cef557c4615a250 : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 3 15 3).mpr h) (by decide)
-- key=r:5723c5abb717f72692f6455e432f2ce8 cc=nl act=acts/regeling/2019/regeling-2019-CVDR626742 words="vrijdag 23 september 2019"
theorem wd_e59274daa060359b : ¬ ((0 < 2019 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2019 9) ∧ (byYears (2019-1) + start 2019 9 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 9 23 4).mpr h) (by decide)
-- key=r:e2509721157b3539b515ce9f111a0933 cc=mx act=acts/reglamento/1996 words="miércoles 22 de noviembre de 1996"
theorem wd_eaf2b51b09967f0d : ¬ ((0 < 1996 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1996 11) ∧ (byYears (1996-1) + start 1996 11 + 22 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1996 11 22 2).mpr h) (by decide)
-- key=r:4c4cff5d6f0267fd15dd6bd0f30c7dea cc=be act=loi/economie-pme-classes-moyennes-energie/2016/2016011493 words="00 décembre 2016"
theorem cal_9be60da89dabdcee : ¬ (0 < 2016 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2016 12) :=
  fun h => absurd ((calendar 2016 12 0).mpr h) (by decide)
-- key=r:748100918679db9eba16c75c2b81bd03 cc=pe act=acts/decreto-de-alcaldia/2014/decreto-de-alcaldia-027-2014-mph-a words="Sábado 02 de octubre de 2014"
theorem wd_5bdb02e21abbc2e8 : ¬ ((0 < 2014 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2014 10) ∧ (byYears (2014-1) + start 2014 10 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2014 10 2 5).mpr h) (by decide)
-- key=r:271bef32a8fb39e10fb6a59da836be25 cc=cr act=municipal/alajuela/1998/reglamento-para-el-nombramiento-y-funcionamiento-de-los-conc words="lunes 21 de junio de 1998"
theorem wd_54f5dd5a31133bbe : ¬ ((0 < 1998 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1998 6) ∧ (byYears (1998-1) + start 1998 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 6 21 0).mpr h) (by decide)
-- key=r:1b1ca849a74d2ddf92224c6d8a00bfc6 cc=mx act=acts/reglamento/2007/TAB-reglamento-interno-de-la-direccion-de-atencion-a-la-mujer-56847 words="domingo 23 de mayo de 2007"
theorem wd_1a462ccb71c25c56 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 23 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2007 5 23 6).mpr h) (by decide)
-- key=r:4311c82eed784cad0e07b247b3fdf0d0 cc=in act=acts words="32rd May, 1974"
theorem cal_21cee6d64ed2addd : ¬ (0 < 1974 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1974 5) :=
  fun h => absurd ((calendar 1974 5 32).mpr h) (by decide)
-- key=r:6ad5695955ef83788ba1615cda275c6a cc=cr act=municipal/santo-domingo/2007/proceso-de-atencion-de-denuncias-ante-la-auditoria-interna-d words="Domingo, 9 de noviembre del 2007"
theorem wd_af4a84adb37fe592 : ¬ ((0 < 2007 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2007 11) ∧ (byYears (2007-1) + start 2007 11 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2007 11 9 6).mpr h) (by decide)
-- key=r:72d08beb702a0fe9af5c936d72389ba3 cc=in act=acts/2007/020 words="0th May, 2007"
theorem cal_51f59f083014d1e9 : ¬ (0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2007 5) :=
  fun h => absurd ((calendar 2007 5 0).mpr h) (by decide)
-- key=r:951fb7c6d657090dec714d230892da12 cc=mx act=acts/reglamento/1948 words="lunes 27 de octubre de 1948"
theorem wd_7521203d3f7d4fa6 : ¬ ((0 < 1948 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1948 10) ∧ (byYears (1948-1) + start 1948 10 + 27 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1948 10 27 0).mpr h) (by decide)
-- key=r:1afedd5770bb37ca6c291270dacb3fda cc=cr act=municipal/santo-domingo/2006/reforma-reglamento-del-regimen-de-dedicacion-exclusiva words="Domingo, 6 de junio del 2006"
theorem wd_a7c251811ee03095 : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 6 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 6 6 6).mpr h) (by decide)
-- key=r:03b141a91e2baea9b7aa69787ba3add3 cc=us act=presidential-documents/1995/95-14589 words="Tuesday, June 13, 1994"
theorem wd_2bfd8bbc23bbc1bb : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1994 6 13 1).mpr h) (by decide)
-- key=r:b76725ae81f892c1c43ccbaf28c2aed0 cc=in act=states/bihar/gazette/2026/10/07 words="TUESDAY, 7TH OCTOBER 2026"
theorem wd_431d88e09b110d66 : ¬ ((0 < 2026 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 10) ∧ (byYears (2026-1) + start 2026 10 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2026 10 7 1).mpr h) (by decide)
-- key=r:0467b3f433fd2266cbc058cc14b45e40 cc=cr act=municipal/garabito/1994/reglamento-del-cementerio-de-jaco words="lunes 09 de enero del 2016"
theorem wd_ea83a6b6be92ddd0 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 9 0).mpr h) (by decide)
-- key=r:091a9a98a93a587505cffbf3b5ccc428 cc=pt act=legislacao/resolucao/1982/170 words="31 de Setembro de 1982"
theorem cal_82b0aaf2e34caf21 : ¬ (0 < 1982 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1982 9) :=
  fun h => absurd ((calendar 1982 9 31).mpr h) (by decide)
-- key=r:108864f9c7f0b1a9cc93ab0f2acbcfcb cc=be act=decret/french-community/2006/2006202818 words="mardi 12 juillet 2006"
theorem wd_2df49d27a153d16e : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2006 7 12 1).mpr h) (by decide)
-- key=r:c08cc7f686b5ceeba6096e602e39104a cc=cr act=municipal/carrillo/2023/reglamento-para-el-uso-de-carnet-institucional words="viernes 26 de mayo del 2024"
theorem wd_3b9881efc6d59eff : ¬ ((0 < 2024 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2024 5) ∧ (byYears (2024-1) + start 2024 5 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 5 26 4).mpr h) (by decide)
-- key=r:87ea0cf5409b81df4f6cc0e0cf0f9a5b cc=pa act=textos-unicos/2007/0001-ordenado-asamblea-nacional-comprende-ley-31 words="jueves, 19 de septiembre de 2007"
theorem wd_2213df65fbe2763d : ¬ ((0 < 2007 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2007 9) ∧ (byYears (2007-1) + start 2007 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2007 9 19 3).mpr h) (by decide)
-- key=r:ad9cd165b1ccbca8e12abef2a1bc30bc cc=tn act=lois/1985/023-adhesion-de-la-tunisie-a-l-arrangement-de-vienne-instituant/fr words="mardi 19 mars 1965"
theorem wd_52f5b879631b6a51 : ¬ ((0 < 1965 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 1965 3) ∧ (byYears (1965-1) + start 1965 3 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1965 3 19 1).mpr h) (by decide)
-- key=r:f73b4b6556626ae65310683ef115319f cc=mx act=acts/reglamento/2001 words="miércoles 23 de octubre de 2001"
theorem wd_a60d6743e86618d7 : ¬ ((0 < 2001 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2001 10) ∧ (byYears (2001-1) + start 2001 10 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2001 10 23 2).mpr h) (by decide)
-- key=r:1298a83b73c52c958ac422efa905ebc0 cc=ec act=leyes/2022/ley-reformatoria-de-la-ley-de-seguridad-social-referent words="Martes 19 de noviembre de 2022"
theorem wd_5246d31049fbf97c : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 11 19 1).mpr h) (by decide)
-- key=r:507c5fe193b5a6e763611565adb9ee12 cc=us act=1999/99-24584 words="Saturday, September 27, 1999"
theorem wd_fe15ab182f724b95 : ¬ ((0 < 1999 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1999 9) ∧ (byYears (1999-1) + start 1999 9 + 27 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1999 9 27 5).mpr h) (by decide)
-- key=r:5688ee61be6153c8fd03632ddbc9e2a7 cc=be act=besl/minister/1999/03-02-1006658/text words="dinsdag 2 maart 1998"
theorem wd_ec1b9cc257cb074b : ¬ ((0 < 1998 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 1998 3) ∧ (byYears (1998-1) + start 1998 3 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1998 3 2 1).mpr h) (by decide)
-- key=r:efd011d3c8d5c43331087e5a01861b76 cc=pa act=leyes/1998/0096-aprueba-protocolo-1992-enmienda-convenio-internacional words="lunes 4 de enero de 1939"
theorem wd_c5969e5aeaa46f19 : ¬ ((0 < 1939 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1939 1) ∧ (byYears (1939-1) + start 1939 1 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1939 1 4 0).mpr h) (by decide)
-- key=r:ae997e87cc21e15d8221a1ef4d006058 cc=be act=circulaire/brussels-capital/1998/1998031376 words="lundi 1er septembre 1998"
theorem wd_471e9d92986de71e : ¬ ((0 < 1998 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1998 9) ∧ (byYears (1998-1) + start 1998 9 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 9 1 0).mpr h) (by decide)
-- key=r:edb5c3237cd6dd4d5e1b638bb50ee189 cc=pa act=leyes/2009/0036-crea-secretaria-nacional-plan-seguridad-alimentaria words="martes 30 de junio de 2008"
theorem wd_031dbfa5d2f184f7 : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 6 30 1).mpr h) (by decide)
-- key=r:f6dd65235a37e9c7e50735ff405f0003 cc=sm act=decreti-legge/2021/208-legge-22-dicembre-2021-n-208-ulteriori-disposizioni-urgenti words="venerdì 31 gennaio 2022"
theorem wd_15cb1a1a4768a633 : ¬ ((0 < 2022 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 1) ∧ (byYears (2022-1) + start 2022 1 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 1 31 4).mpr h) (by decide)
-- key=r:3ef17b3eaa9f3386aff47404e9af00b6 cc=pt act=legislacao/decreto-lei/1985/424 words="31 de Junho de 1931"
theorem cal_d487b8d9f0275707 : ¬ (0 < 1931 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1931 6) :=
  fun h => absurd ((calendar 1931 6 31).mpr h) (by decide)
-- key=r:83fa4585f0a63012a0f20c371c7c3d7b cc=cr act=municipal/santo-domingo/2021/reglamento-de-la-bodega-municipal words="Domingo, 04 de noviembre, 2021"
theorem wd_91a19d30a045c408 : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 4 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2021 11 4 6).mpr h) (by decide)
-- key=r:153fad573c5eaaa86b7027b5214b9d2d cc=pa act=leyes/2009/0041-instituye-regula-carrera-registros-estadisticas-salud words="martes 30 de junio de 2008"
theorem wd_bbdd310fb91ea31b : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 6 30 1).mpr h) (by decide)
-- key=r:c4d5806f9bea06f98dd0d738a205df18 cc=mx act=acts/ley/2020 words="martes 27 de noviembre de 2020"
theorem wd_701fa3510b7a38b1 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 11 27 1).mpr h) (by decide)
-- key=r:ee34c880667eb98e3b9aed81e396bbe1 cc=pa act=leyes/2009/0020-establece-procedimiento-especial-expropiacion-extraordinaria words="martes 31 de marzo de 2005"
theorem wd_9165d04d2e29aadc : ¬ ((0 < 2005 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 3) ∧ (byYears (2005-1) + start 2005 3 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2005 3 31 1).mpr h) (by decide)
-- key=r:2cd09d1262957a5455415e4c3c4e753e cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_1ebb1115ee73f553 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:486f56cbc491af9a4758a6bd7b8228ff cc=cr act=municipal/santo-domingo/2008/reglamento-para-el-reconocimiento-de-hijos-predilectos-del-c words="Domingo, 9 de octubre del 2008"
theorem wd_a82df588657a307f : ¬ ((0 < 2008 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2008 10) ∧ (byYears (2008-1) + start 2008 10 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2008 10 9 6).mpr h) (by decide)
-- key=r:648c7e1d2a493e438327b2e20c7b85c2 cc=ar act=acts/ordenanza/2007/8483 words="Lunes 01 de Diciembre de 2006"
theorem wd_901b604c3049ef2e : ¬ ((0 < 2006 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2006 12) ∧ (byYears (2006-1) + start 2006 12 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 12 1 0).mpr h) (by decide)
-- key=r:7da3d9f06b68c04e1fd63fa790c26da4 cc=ar act=ordenanza/2025/10033 words="miércoles 20 de Febrero de 2025"
theorem wd_845ec07497918243 : ¬ ((0 < 2025 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2025 2) ∧ (byYears (2025-1) + start 2025 2 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2025 2 20 2).mpr h) (by decide)
-- key=r:cd92c17d53d95488c7076a5c93b1a027 cc=mx act=acts/reglamento/2009 words="miércoles 17 de noviembre de 2009"
theorem wd_0326b232b6fe8ed2 : ¬ ((0 < 2009 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2009 11) ∧ (byYears (2009-1) + start 2009 11 + 17 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2009 11 17 2).mpr h) (by decide)
-- key=r:4533cb466506a018392541db5a20ca13 cc=it act=normativa/decreto-legge/2008/200 words="29 FEBBRAIO 1919"
theorem cal_60bd012e045aeb0c : ¬ (0 < 1919 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1919 2) :=
  fun h => absurd ((calendar 1919 2 29).mpr h) (by decide)
-- key=r:658f8bf576e166fcf423947961853843 cc=ec act=resoluciones/2016/resolucion-no-257-manual-general-de-cuarentena-animal words="Viernes 30 de diciembre de 2017"
theorem wd_d122ed76f4556e49 : ¬ ((0 < 2017 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2017 12) ∧ (byYears (2017-1) + start 2017 12 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 12 30 4).mpr h) (by decide)
-- key=r:b550cfe0e6622128302b4bd596e2ae01 cc=cr act=municipal/barva/2008/declara-partes-de-las-microcuencas-de-los-rios-ciruelas-y-se words="jueves 7 de abril de 1997"
theorem wd_3566f14e09629dbf : ¬ ((0 < 1997 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1997 4) ∧ (byYears (1997-1) + start 1997 4 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 4 7 3).mpr h) (by decide)
-- key=r:e382dd20a1280f47093d5fdb68139f9e cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_b2859e6c562db847 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:ba9a321e8f5ce8d81bee2ded678612aa cc=cr act=municipal/santa-barbara/2020/adhesion-de-la-municipalidad-de-santa-barbara-al-manual-de-v words="Jueves 11 de noviembre del 2020"
theorem wd_52c9aa712c89dad3 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 11 11 3).mpr h) (by decide)
-- key=r:191d4874595351bf71fdf914f436da93 cc=id act=acts/keputusan-walikota/2003/423.7-Kep.876-Huk words="Sabtu, 18 Juni 2003"
theorem wd_574381873546d135 : ¬ ((0 < 2003 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2003 6) ∧ (byYears (2003-1) + start 2003 6 + 18 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2003 6 18 5).mpr h) (by decide)
-- key=r:ea65cf60a5baf9988d9b1bc9752d0492 cc=st act=decretos-lei/2009/64-decreto-lei-n-o-64-2009 words="31 de Novembro de 1999"
theorem cal_ed7d6502952a54dc : ¬ (0 < 1999 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 11) :=
  fun h => absurd ((calendar 1999 11 31).mpr h) (by decide)
-- key=r:91989bdeb3c5c1f110f8a2e018cefb89 cc=ar act=ley-15441 words="Jueves 5 de noviembre de 1960"
theorem wd_d63207a8d00656e5 : ¬ ((0 < 1960 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 1960 11) ∧ (byYears (1960-1) + start 1960 11 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1960 11 5 3).mpr h) (by decide)
-- key=r:1848c9bc23e5bb120d8f7d5c57448010 cc=sb act=regulations/2010/honiara-city-council-elected-members-allowances-and-entitlem words="Tuesday 18th July. 2011"
theorem wd_7e4047b893c2ab03 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 7 18 1).mpr h) (by decide)
-- key=r:944fb8e1bda340e06ddf1adf15a84364 cc=ca act=acts/bylaw/2008/3404-2008 words="32\nMay 2008"
theorem cal_cb1b9701e85c5973 : ¬ (0 < 2008 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2008 5) :=
  fun h => absurd ((calendar 2008 5 32).mpr h) (by decide)
-- key=r:0d697f47b4cd124745e068ae5cc91dd9 cc=pa act=constituciones/1983/0001-constitucion-politica-republica-panama-1972-reformada words="viernes, 20 de mayo de 1933"
theorem wd_15eca09734136a07 : ¬ ((0 < 1933 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1933 5) ∧ (byYears (1933-1) + start 1933 5 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1933 5 20 4).mpr h) (by decide)
-- key=r:23c338413ac852d778e0a886819f983e cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_d67cbe9708914012 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:0606a54b85e4c47d786d35d821fc96a7 cc=mx act=ley-para-la-proteccion-a-testigos-y-sujetos-intervinientes-e words="sábado 15 de octubre de 2014"
theorem wd_62f6062145a1ea62 : ¬ ((0 < 2014 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2014 10) ∧ (byYears (2014-1) + start 2014 10 + 15 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2014 10 15 5).mpr h) (by decide)
-- key=r:4290e887b48921d1d55c886387119c42 cc=de act=teil-2/2011/012-02 words="29. Februar 2006"
theorem cal_a1d7cffb8326d778 : ¬ (0 < 2006 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2006 2) :=
  fun h => absurd ((calendar 2006 2 29).mpr h) (by decide)
-- key=r:591548b04ce592a02d89265ae4b37c01 cc=in act=central/gazette/2022/06/28 words="29th February, 2009"
theorem cal_897fb32493713c42 : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=r:3150bc4cf8c39355b6d5a6ffe3f20ca5 cc=lu act=acts/rc/1918/1918-12-28-n1 words="Dimanche, 22 février 1919"
theorem wd_e21c65f9ec6733c0 : ¬ ((0 < 1919 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1919 2) ∧ (byYears (1919-1) + start 1919 2 + 22 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1919 2 22 6).mpr h) (by decide)
-- key=r:d3af8a0a9da53fed3135062eee943bca cc=cr act=municipal/santo-domingo/2015/reglamento-de-la-junta-administrativa-del-cementerio-municip words="Domingo, 10 de marzo del 2015"
theorem wd_cef370ca759e5e7e : ¬ ((0 < 2015 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2015 3) ∧ (byYears (2015-1) + start 2015 3 + 10 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2015 3 10 6).mpr h) (by decide)
-- key=r:066b6756ab8668196ecb3050ad803ec7 cc=cr act=municipal/la-union/2017/reforma-reglamento-para-el-procedimiento-de-cobro-administra words="lunes 20 de abril del 2017"
theorem wd_e0f007d536c8cbba : ¬ ((0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2017 4) ∧ (byYears (2017-1) + start 2017 4 + 20 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2017 4 20 0).mpr h) (by decide)
-- key=r:76f57283c6002ac4e97a7e34ac674232 cc=cr act=municipal/santa-barbara/2022/adhesion-de-la-municipalidad-de-santa-barbara-de-heredia-al words="Jueves, 15 de febrero del 2022"
theorem wd_b7cdfcf5f499560d : ¬ ((0 < 2022 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2022 2) ∧ (byYears (2022-1) + start 2022 2 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 2 15 3).mpr h) (by decide)
-- key=r:1344173608492c332c1c5b600c9e81b8 cc=cr act=municipal/tibas/2005/deja-sin-efecto-el-reglamento-para-la-instalacion-de-casetas words="lunes 05 de julio del 2000"
theorem wd_c82b908a4bd2085f : ¬ ((0 < 2000 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2000 7) ∧ (byYears (2000-1) + start 2000 7 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2000 7 5 0).mpr h) (by decide)
-- key=r:8950500e7014d0c8114ca3afaeab0666 cc=ec act=resoluciones/2016/resolucion-no-arcsa-de-002-2016-modifica-la-resolucion-no words="Viernes 26 de enero de 2016"
theorem wd_1de457edd93614b9 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 1 26 4).mpr h) (by decide)
-- key=r:90347505760ace959d7261b594a35eb9 cc=be act=besl/minister/2020/12-24-1035015/text words="31 juni 2021"
theorem cal_d9eb1e32f75dcbc9 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=r:970f3b9cffd8673e45b5b53b60bc0f3e cc=pe act=leyes/1986/24513-declaran-de-necesidad-y-utilidad-publicas-y-de-preferente words="Viernes 6 de Junio de 1985"
theorem wd_82a8674c50800ea6 : ¬ ((0 < 1985 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1985 6) ∧ (byYears (1985-1) + start 1985 6 + 6 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1985 6 6 4).mpr h) (by decide)
-- key=r:9b79a9fd6d6429f9c86751df5e500a8f cc=pa act=constituciones/1983/0001-constitucion-politica-republica-panama-1972-reformada words="viernes, 20 de mayo de 1963"
theorem wd_562ba60556bd7832 : ¬ ((0 < 1963 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1963 5) ∧ (byYears (1963-1) + start 1963 5 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1963 5 20 4).mpr h) (by decide)
-- key=r:cb68c6dd43cae2540240e6b16b187875 cc=pa act=actos-legislativos/2004/0001-reforma-constitucion-politica-republica-panama-1972 words="lunes 15 de noviembre de 2084"
theorem wd_65f32ed944840ae6 : ¬ ((0 < 2084 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2084 11) ∧ (byYears (2084-1) + start 2084 11 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2084 11 15 0).mpr h) (by decide)
-- key=r:42e96b55c6c853d84d010a05a4b52327 cc=cr act=municipal/puriscal/2023/reglamento-para-prevenir-atender-sancionar-y-erradicar-la-vi words="martes 26 de mayo del 2023"
theorem wd_266983f7ea96054c : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 26 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 5 26 1).mpr h) (by decide)
-- key=r:07b3ffcba152ed61133a5e343ab93fc7 cc=us act=1995/95-7134 words="Thursday, March 23, 1994"
theorem wd_8cbad1ad325eaf74 : ¬ ((0 < 1994 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1994 3) ∧ (byYears (1994-1) + start 1994 3 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 3 23 3).mpr h) (by decide)
-- key=r:0bf86f19bc4276f697d026e30e19422a cc=br act=acts/lei-ordinaria/2011/14490 words="0 de novembro de 2022"
theorem cal_d82987f493a129d1 : ¬ (0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2022 11) :=
  fun h => absurd ((calendar 2022 11 0).mpr h) (by decide)
-- key=r:1af050b11efba97fb014f4c2b7ad1026 cc=lu act=acts/rc/1930/1930-09-09-n1 words="mercredi, 10 décembre 1920"
theorem wd_48e149a3703debb7 : ¬ ((0 < 1920 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 1920 12) ∧ (byYears (1920-1) + start 1920 12 + 10 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1920 12 10 2).mpr h) (by decide)
-- key=r:32cd866595d11dbb0c316bc28cf88e54 cc=mx act=ley/1959/ley-que-crea-el-consejo-ejecutivo-de-promocion-y-fomento-agr words="lunes 7 de enero de 1959"
theorem wd_7464453b046d5598 : ¬ ((0 < 1959 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1959 1) ∧ (byYears (1959-1) + start 1959 1 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1959 1 7 0).mpr h) (by decide)
-- key=r:beac731ace78065ea8f8a7b0f2229587 cc=ec act=decretos/2014/decreto-no-532-procedimiento-para-establecer-las-tarifas-por words="Lunes 12 de enero de 2014"
theorem wd_c45b41f6ab47399c : ¬ ((0 < 2014 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2014 1) ∧ (byYears (2014-1) + start 2014 1 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2014 1 12 0).mpr h) (by decide)
-- key=r:fb24579cd348ea1048d3f0b9444f72b6 cc=lu act=acts/cmin/1903/1903-02-28-n1 words="31 septembre\n\n1902"
theorem cal_4e7350babb96096d : ¬ (0 < 1902 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1902 9) :=
  fun h => absurd ((calendar 1902 9 31).mpr h) (by decide)
-- key=r:c4cdc2f9a5a06a8d1ff18f2acd5bf05b cc=mx act=acts/reglamento/2014/AGU-reglamento-para-el-ejercicio-del-comercio-fijo-semifijo-102282 words="miércoles 1 de septiembre de 2014"
theorem wd_757ab8fb9cbb175c : ¬ ((0 < 2014 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2014 9) ∧ (byYears (2014-1) + start 2014 9 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 9 1 2).mpr h) (by decide)
-- key=r:a53c09c5238ec321ddbbdf56338e82bf cc=be act=autre/autorite-flamande/2016/2016A36660 words="31 juin 1990"
theorem cal_9602909aee6192b1 : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=r:aba3e9d6229900c5d13c381f6cf7181f cc=pe act=ordenanza-regional/2020/019 words="viernes 30 de diciembre de 2020"
theorem wd_9e6036079ba1b841 : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 12 30 4).mpr h) (by decide)
-- key=r:5721b917428ec3196b4daf732ef153f6 cc=pa act=leyes/1978/0066-crea-autoridad-canal-panama words="Viernes 22 de Septiembre de 1976"
theorem wd_b4d996cca1e20bee : ¬ ((0 < 1976 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1976 9) ∧ (byYears (1976-1) + start 1976 9 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1976 9 22 4).mpr h) (by decide)
-- key=r:a5fe7e31c7d4f2c9492b444a1c444798 cc=be act=circulaire/brussels-capital/1998/1998031376 words="lundi 1er septembre 1998"
theorem wd_202e829905b882fb : ¬ ((0 < 1998 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1998 9) ∧ (byYears (1998-1) + start 1998 9 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 9 1 0).mpr h) (by decide)
-- key=r:dad499b02022286a269cae486f9b2603 cc=cr act=municipal/siquirres/2021/reforma-reglamento-de-sesiones-del-consejo-deberes-del-presi words="martes 04 de mayo 2020"
theorem wd_7325a693d3bf5057 : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 5 4 1).mpr h) (by decide)
-- key=r:27a9917d758a9ffc588b130d416ad9b4 cc=be act=besl/minister/2021/03-29-1035383/text words="31 juni 2021"
theorem cal_98920e6e8d7fdf30 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=r:cdecdb47576bbbc6c3a6fb7756945e31 cc=mx act=ley-de-proteccion-de-los-animales-domesticos-para-baja-calif words="jueves 20 de junio de 2021"
theorem wd_d016d879e909e037 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2021 6 20 3).mpr h) (by decide)
-- key=r:e88521e245376bbdb441f4a8f6cbcf67 cc=sm act=decreti/1945/23-aumenta-il-prezzo-dei-tabacchi-1/testo words="giovedì 9 Maggio 1945"
theorem wd_643c7daf0829c9e4 : ¬ ((0 < 1945 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 1945 5) ∧ (byYears (1945-1) + start 1945 5 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1945 5 9 3).mpr h) (by decide)
-- key=r:2084cf94fda5b0db444324fa130de7e8 cc=us act=presidential-documents/1999/99-13325 words="Monday, May 24, 1998"
theorem wd_bbf8ed002c52600b : ¬ ((0 < 1998 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1998 5) ∧ (byYears (1998-1) + start 1998 5 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 5 24 0).mpr h) (by decide)
-- key=r:4800958121495ad8abcea07531a53e5b cc=mx act=acts/ley/2021 words="viernes 5 de mayo de 2021"
theorem wd_6e8bc04f08cd4371 : ¬ ((0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2021 5) ∧ (byYears (2021-1) + start 2021 5 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 5 5 4).mpr h) (by decide)
-- key=r:6addc15328e9d7c009b0c9bf71811190 cc=lu act=acts/rc/1993/1993-03-29-n1 words="vendredi, 7 septembre 1993"
theorem wd_5f0152ed92c79f22 : ¬ ((0 < 1993 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1993 9) ∧ (byYears (1993-1) + start 1993 9 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1993 9 7 4).mpr h) (by decide)
-- key=r:f18b7c7434e2bde5f5d274d045495a25 cc=in act=states/tamil-nadu/gazette/2017/08/07 words="TUESDAY, AUGUST 7, 2017"
theorem wd_9fdd6ab09accc309 : ¬ ((0 < 2017 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2017 8) ∧ (byYears (2017-1) + start 2017 8 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 8 7 1).mpr h) (by decide)
-- key=r:aa5bc63e2f308e713c5bff6fba8aee47 cc=pe act=acts/ordenanza/2026/ordenanza-012-2026-gru-cr words="Viernes 18 de noviembre de 2027"
theorem wd_28f7d9d475b72abc : ¬ ((0 < 2027 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2027 11) ∧ (byYears (2027-1) + start 2027 11 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2027 11 18 4).mpr h) (by decide)
-- key=r:ae75056266eef0d3f7a5271e8852dc55 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_73edc846dca2792f : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:e635b4d8e3705f5e8d9bba7f701c32fc cc=br act=acts/decreto/2017/008 words="00 DE FEVEREIRO DE 2017"
theorem cal_e47ba02ab2de2e31 : ¬ (0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2017 2) :=
  fun h => absurd ((calendar 2017 2 0).mpr h) (by decide)
-- key=r:ddac5251440774ac62f4246586632609 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_444a820024fb9197 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:a76f7e030897260ddac3427af28dc680 cc=ro act=tratat/2008/10-30-contract words="31 septembrie 2011"
theorem cal_ed65ee872ef8dbc1 : ¬ (0 < 2011 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2011 9) :=
  fun h => absurd ((calendar 2011 9 31).mpr h) (by decide)
-- key=r:3f63916169c181a7b4eb4d250c285f4a cc=mx act=ley/1997/ley-para-la-celebracion-de-espectaculos-publicos-en-la-ciuda words="martes 13 de enero de 1997"
theorem wd_c06390d551c62113 : ¬ ((0 < 1997 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 1997 1) ∧ (byYears (1997-1) + start 1997 1 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1997 1 13 1).mpr h) (by decide)
-- key=r:31a8a174c3f234074e34eb0fcc118d5d cc=pe act=ordenanza-regional-010-2025-cr-grm words="viernes 27 de diciembre del 2025"
theorem wd_f421466f366c8e58 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 12 27 4).mpr h) (by decide)
-- key=r:5dcb6d3f79d1bf170a8b9cc0bec4ee0a cc=pe act=acts/acuerdo-de-concejo/2020/acuerdo-de-concejo-025-2020-c-cpp words="domingo 18 de diciembre de 2018"
theorem wd_f95abdaad07f2c4e : ¬ ((0 < 2018 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2018 12) ∧ (byYears (2018-1) + start 2018 12 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2018 12 18 6).mpr h) (by decide)
-- key=r:70fcc41b106d56f4e7579bd672485124 cc=id act=acts/perda/2010/2 words="31 November 1997"
theorem cal_971962188d13b1ec : ¬ (0 < 1997 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1997 11) :=
  fun h => absurd ((calendar 1997 11 31).mpr h) (by decide)
-- key=r:935bf45bf2ab7fcf930d808b1f578b34 cc=br act=acts/decreto/1985/decreto-91200-1985-04-21 words="32 de abril de 1945"
theorem cal_064c700db7e02185 : ¬ (0 < 1945 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1945 4) :=
  fun h => absurd ((calendar 1945 4 32).mpr h) (by decide)
-- key=r:90774e3837b9b591f0aaff386356f570 cc=us act=2000/00-6420 words="Friday, February 27, 1992"
theorem wd_e3e962a4e4a0d4cf : ¬ ((0 < 1992 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1992 2) ∧ (byYears (1992-1) + start 1992 2 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1992 2 27 4).mpr h) (by decide)
-- key=r:cfb4cae8b5db9d3097406e0172bd6320 cc=pe act=acts/acuerdo-de-concejo/2026/acuerdo-de-concejo-21-2026-mph-cm words="martes 07 de enero de 2026"
theorem wd_43373f2944723e6c : ¬ ((0 < 2026 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2026 1) ∧ (byYears (2026-1) + start 2026 1 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2026 1 7 1).mpr h) (by decide)
-- key=r:14fa863b2999a5bcd7da0d33ef5beb6d cc=cr act=municipal/esparza/2008/reglamentacion-del-plan-regulador-integral-de-esparza-contie words="sábado 16 de junio de 2004"
theorem wd_978414cdae1e0238 : ¬ ((0 < 2004 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2004 6) ∧ (byYears (2004-1) + start 2004 6 + 16 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2004 6 16 5).mpr h) (by decide)
-- key=r:a91066559e3325290dc32d7c507042be cc=pe act=ordenanza-regional/2020/008 words="viernes 25 de abril del 2020"
theorem wd_855e4159db26931a : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 4 25 4).mpr h) (by decide)
-- key=r:221f7209fb821f1e4f1a5560246ae539 cc=nl act=acts/regeling/undated/regeling-2026-CVDR447484 words="donderdag 13 november 2015"
theorem wd_9b6073d00b3ccb49 : ¬ ((0 < 2015 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2015 11) ∧ (byYears (2015-1) + start 2015 11 + 13 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2015 11 13 3).mpr h) (by decide)
-- key=r:d178d3bf0cd3ee4215a2329825f1d753 cc=lu act=acts/rc/1918/1918-09-26-n1 words="Lundi, 29 octobre 1918"
theorem wd_096443d85b1eb4f3 : ¬ ((0 < 1918 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1918 10) ∧ (byYears (1918-1) + start 1918 10 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1918 10 29 0).mpr h) (by decide)
-- key=r:02a7ccd011d14ec9290729313e800897 cc=it act=normativa/decreto-legge/2008/200 words="31 GIUGNO 1939"
theorem cal_8d1dfe5d43ba250f : ¬ (0 < 1939 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1939 6) :=
  fun h => absurd ((calendar 1939 6 31).mpr h) (by decide)
-- key=r:32e4601dd7d2fd9c2187f4088c344dae cc=cr act=municipal/limon/2014/reglamento-para-regular-el-funcionamiento-y-operacion-de-los words="viernes 13 de julio 2014"
theorem wd_0ef1c52f999a4879 : ¬ ((0 < 2014 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2014 7) ∧ (byYears (2014-1) + start 2014 7 + 13 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2014 7 13 4).mpr h) (by decide)
-- key=r:946034f98f9207e4bbe08899807bb5ba cc=mx act=ley/1997/ley-de-profesiones words="viernes 25 de enero de 1975"
theorem wd_ba47e8c7db924249 : ¬ ((0 < 1975 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1975 1) ∧ (byYears (1975-1) + start 1975 1 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1975 1 25 4).mpr h) (by decide)
-- key=r:db2b901d3149570712af68fc6dc0d94b cc=it act=normativa/dpr/1952/2262 words="32 maggio 1950"
theorem cal_daee31e851ff9339 : ¬ (0 < 1950 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1950 5) :=
  fun h => absurd ((calendar 1950 5 32).mpr h) (by decide)
-- key=r:23634784daaa5d3a264b68dd589047a8 cc=br act=acts/decreto/2017/041 words="0 DE JANEIRO DE 2017"
theorem cal_66835ffdc70cfbf3 : ¬ (0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2017 1) :=
  fun h => absurd ((calendar 2017 1 0).mpr h) (by decide)
-- key=r:598ad0f6b9d51c539289cfd08aae8411 cc=br act=acts/decreto/1980/decreto-85268-1980-10-20 words="32 de março de\n1967"
theorem cal_3c27516ec62b8023 : ¬ (0 < 1967 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1967 3) :=
  fun h => absurd ((calendar 1967 3 32).mpr h) (by decide)
-- key=r:0840c030c4af4467d56a79bc8d59a910 cc=lu act=acts/rc/1919/1919-09-20-n1 words="Lundi, 14 octobre 1919"
theorem wd_5f723e8fb25e97af : ¬ ((0 < 1919 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1919 10) ∧ (byYears (1919-1) + start 1919 10 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1919 10 14 0).mpr h) (by decide)
-- key=r:1d52031c17287fc8d020b0fa4327f682 cc=mz act=diplomas-ministeriais/2007/007 words="00 de Março de 2006"
theorem cal_aaf9d4e184aa9c7d : ¬ (0 < 2006 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2006 3) :=
  fun h => absurd ((calendar 2006 3 0).mpr h) (by decide)
-- key=r:4a4fd4d7c04ea1b8fd931249ae56fd79 cc=cr act=municipal/turrialba/2017/reglamento-para-la-operacion-y-administracion-de-los-acueduc words="jueves 05 de mayo del 2017"
theorem wd_6dfb9eb019114c8d : ¬ ((0 < 2017 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2017 5) ∧ (byYears (2017-1) + start 2017 5 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 5 5 3).mpr h) (by decide)
-- key=r:acd35e1facbdaf9d4ea5fbae4f727460 cc=cr act=municipal/santo-domingo/2008/adhesion-de-la-municipalidad-de-santo-domingo-al-manual-de-v words="Domingo, 14 de mayo del 2008"
theorem wd_c36344420be9441e : ¬ ((0 < 2008 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2008 5) ∧ (byYears (2008-1) + start 2008 5 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2008 5 14 6).mpr h) (by decide)
-- key=r:09c5bd7bd8d957962149c7229073ac99 cc=cr act=municipal/palmares/2021/adhesion-de-la-municipalidad-de-palmares-al-manual-de-valore words="jueves 30 de junio de 2020"
theorem wd_f150ed3a66402782 : ¬ ((0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 6) ∧ (byYears (2020-1) + start 2020 6 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 6 30 3).mpr h) (by decide)
-- key=r:517cc23a4cb22963d88d7d8932b74eef cc=pe act=acts/decreto-de-alcaldia/2019/decreto-de-alcaldia-008-2019-mss words="Martes 13 de noviembre de 2019"
theorem wd_e2f2eb63cb12a8a5 : ¬ ((0 < 2019 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2019 11) ∧ (byYears (2019-1) + start 2019 11 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2019 11 13 1).mpr h) (by decide)
-- key=r:c8c8357084ba8dfd7cf984cd401799fd cc=in act=central/gazette/1955/09/21/e.1955.241 words="31st November 1953"
theorem cal_f92dfbadec61fd05 : ¬ (0 < 1953 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1953 11) :=
  fun h => absurd ((calendar 1953 11 31).mpr h) (by decide)
-- key=r:ae0aaa44b98b815262d2c22d0151a244 cc=pa act=leyes/2009/0018-crea-corregimientos-distritos-chiriqui-grande-changuinola words="miércoles 15 de abril de 2008"
theorem wd_2b89a66723231f29 : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 15 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 4 15 2).mpr h) (by decide)
-- key=r:62e2098a32190a1c4f284e2f06fc792f cc=cr act=municipal/quepos/2020/reglamento-para-los-concejos-de-distrito-del-canton-de-quepo words="martes 19 de octubre de 2020"
theorem wd_ca48b9cff4299fb8 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 19 1).mpr h) (by decide)
-- key=r:0a8f5c7017d7cb8e9120e9d71d5f3e39 cc=pa act=leyes/2024/0460-modifica-articulos-codigo-penal words="jueves 16 de mayo de 2016"
theorem wd_b2b91b3c8bea5f79 : ¬ ((0 < 2016 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2016 5) ∧ (byYears (2016-1) + start 2016 5 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2016 5 16 3).mpr h) (by decide)
-- key=r:34897184fd6f2666f4ab3fa152ea2185 cc=al act=ligj/2004/9246 words="32 mars 2004"
theorem cal_3c2199cfff2b19a5 : ¬ (0 < 2004 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2004 3) :=
  fun h => absurd ((calendar 2004 3 32).mpr h) (by decide)
-- key=r:60efc853dbc773e32118511339478b0e cc=cr act=municipal/naranjo/2024/reglamento-de-modificaciones-presupuestarias words="lunes 6 de agosto del 2010"
theorem wd_7be236905f746319 : ¬ ((0 < 2010 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2010 8) ∧ (byYears (2010-1) + start 2010 8 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 8 6 0).mpr h) (by decide)
-- key=r:f2ccfa76481ef5af0296b37b3981e006 cc=in act=states/goa/gazette/2008/12/04 words="29th February 2009"
theorem cal_252ed0e07b7cf341 : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=r:e3af04505fc5707522b4c0957a2339ee cc=us act=1995/95-28522 words="Thursday, January \n18, 1995"
theorem wd_da5818c48f583df2 : ¬ ((0 < 1995 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 1995 1) ∧ (byYears (1995-1) + start 1995 1 + 18 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1995 1 18 3).mpr h) (by decide)
-- key=r:25592a325a0ffe7f5eab4feb7e5e4e06 cc=mx act=acts/reglamento/2020/8907 words="JUEVES 27 DE MARZO DE 2020"
theorem wd_2f207d83796a3937 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 27 3).mpr h) (by decide)
-- key=r:527011af1f05fdea9fc9dbadd9b837ae cc=mx act=acts/reglamento/2020/8907 words="JUEVES 27 DE MARZO DE 2020"
theorem wd_f3894ac5e2e1a668 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 27 3).mpr h) (by decide)
-- key=r:7f7e0b49e907b4aec48c4780a42333c4 cc=br act=acts/decreto/2025/021 words="0 de março de 2025"
theorem cal_c9f8a767aeacbb8e : ¬ (0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2025 3) :=
  fun h => absurd ((calendar 2025 3 0).mpr h) (by decide)
-- key=r:9b36d48e391b95db2b24b7a672dee345 cc=be act=reglement/brussels-capital/2000/2002031225 words="vendredi 8 décembre 2002"
theorem wd_568588eb3d365ede : ¬ ((0 < 2002 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2002 12) ∧ (byYears (2002-1) + start 2002 12 + 8 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2002 12 8 4).mpr h) (by decide)
-- key=r:1a6903b5a1920c3b8366917a670c27a0 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_90406626286dfbd7 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:6ba87470b9f4dcd628c348cce488aab9 cc=be act=autre/autorite-flamande/2016/2016A36660 words="31 juin 1990"
theorem cal_faf710ef8cde142d : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=r:838ab4fbe6d397d5bf960935700d08fe cc=cr act=municipal/santo-domingo/1986/reglamento-del-cementerio-municipal-de-santo-domingo-de-here words="Domingo , 15 de mayo de 1986"
theorem wd_eae58c67dacfd9a1 : ¬ ((0 < 1986 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1986 5) ∧ (byYears (1986-1) + start 1986 5 + 15 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1986 5 15 6).mpr h) (by decide)
-- key=r:4d286041023a0afc4afa5e1850bb11a1 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_a8a920e710b14c01 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:f093f984bdce866e9f2c1fd9e80570ee cc=mx act=acts/reglamento/2003/SIN-reglamento-para-el-acceso-a-la-informacion-publica-para-el-32116 words="lunes 18 de junio de 2003"
theorem wd_38c5dabbc7c9d456 : ¬ ((0 < 2003 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2003 6) ∧ (byYears (2003-1) + start 2003 6 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 6 18 0).mpr h) (by decide)
-- key=r:c40f4c1f25d373199524f41dc59af2aa cc=de act=teil-2/1974/067-01 words="29. Februar 1973"
theorem cal_d1ab00ecfc0d4b9d : ¬ (0 < 1973 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1973 2) :=
  fun h => absurd ((calendar 1973 2 29).mpr h) (by decide)
-- key=r:029016aebc20c12605aa87877de0d854 cc=pt act=legislacao/despacho-normativo/1977/203 words="31 de Setembro de 1975"
theorem cal_f0f53cbb175dbe15 : ¬ (0 < 1975 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1975 9) :=
  fun h => absurd ((calendar 1975 9 31).mpr h) (by decide)
-- key=r:2a41c1be1c697b947297c52582e395e9 cc=pr act=acts/ordinance/2026/2026-2027-01 words="domingo, 24 de enero de 2025"
theorem wd_c13997b4975623af : ¬ ((0 < 2025 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2025 1) ∧ (byYears (2025-1) + start 2025 1 + 24 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2025 1 24 6).mpr h) (by decide)
-- key=r:821637e302b2aa5b0060e336c624b29e cc=pe act=leyes/1986/24603-declaran-dia-civico-laborable-el-sabado-27-de-diciembre words="sábado 27 de diciembre de 1955"
theorem wd_e40d2f46ffaa365d : ¬ ((0 < 1955 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1955 12) ∧ (byYears (1955-1) + start 1955 12 + 27 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1955 12 27 5).mpr h) (by decide)
-- key=r:ad56b8efee18f43e2fb50f556c3d60fa cc=cr act=municipal/limon/2013/reforma-reglamento-para-el-otorgamiento-de-ayudas-temporales-2013-10- words="lunes 11 de octubre del 2013"
theorem wd_c9f94a354d1cc93e : ¬ ((0 < 2013 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2013 10) ∧ (byYears (2013-1) + start 2013 10 + 11 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 10 11 0).mpr h) (by decide)
-- key=r:e84d50903b45dc0a2f2a442c9b51b3fa cc=pe act=ordenanza-regional/2013/230 words="31 de abril 2013"
theorem cal_10884fd0fbf3e380 : ¬ (0 < 2013 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 4) :=
  fun h => absurd ((calendar 2013 4 31).mpr h) (by decide)
-- key=r:7aeb22bc7df370966c8e63da322a724d cc=pe act=acts/decreto-de-alcaldia/2018/decreto-de-alcaldia-023-2018-mph-a words="miércoles 25 de abril de 2017"
theorem wd_5cdd62ab321f640b : ¬ ((0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2017 4) ∧ (byYears (2017-1) + start 2017 4 + 25 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 4 25 2).mpr h) (by decide)
-- key=r:a2e5cc61e91675cfa80c3b98607d88ec cc=pa act=leyes/2008/0061-dicta-ley-general-adopciones-republica-panama words="martes 19 de Agosto de 2006"
theorem wd_acf8316b596d7b7f : ¬ ((0 < 2006 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2006 8) ∧ (byYears (2006-1) + start 2006 8 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2006 8 19 1).mpr h) (by decide)
-- key=r:20c62ec0df39bf03588aeac12e5588be cc=pe act=ordenanza-regional-000005 words="martes 18 de octubre de 2012"
theorem wd_be04589de70af0c8 : ¬ ((0 < 2012 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2012 10) ∧ (byYears (2012-1) + start 2012 10 + 18 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 10 18 1).mpr h) (by decide)
-- key=r:a05b7c537d51cb88d1becbbe831f62ef cc=nl act=ministeriele-regeling/2026/7906 words="maandag 1 april 2026"
theorem wd_296455463e277213 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 4 1 0).mpr h) (by decide)
-- key=r:2c1dda6b316eed71107819b7d0cbb45a cc=in act=instruments words="MONDAY, DECEMBER 31, 2011"
theorem wd_bfd5466758374e7b : ¬ ((0 < 2011 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2011 12) ∧ (byYears (2011-1) + start 2011 12 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2011 12 31 0).mpr h) (by decide)
-- key=r:11103ebf7999721e53af4f067b6df2d7 cc=cl act=acts/decreto-alcaldicio/2017/concon-1193-2017-05-11 words="miércoles 05 de julio del 2016"
theorem wd_f013c1f6e115c181 : ¬ ((0 < 2016 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2016 7) ∧ (byYears (2016-1) + start 2016 7 + 5 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 7 5 2).mpr h) (by decide)
-- key=r:1fd16f92ab4c86e49f02ad06d37cf327 cc=pa act=leyes/2009/0044-crea-programa-especial-asistencia-economica-adultos words="martes 04 de agosto de 2008"
theorem wd_6bbe68fed7ea3c00 : ¬ ((0 < 2008 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2008 8) ∧ (byYears (2008-1) + start 2008 8 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 8 4 1).mpr h) (by decide)
-- key=r:35912520a2c37323c57ad5248ec92c8d cc=mx act=ley/2023/669 words="viernes 4 de diciembre de 2023"
theorem wd_bc2e140315f3ca31 : ¬ ((0 < 2023 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2023 12) ∧ (byYears (2023-1) + start 2023 12 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 12 4 4).mpr h) (by decide)
-- key=r:5cd7477d1fd307faa7504a11ac9b7f9b cc=cr act=municipal/tarrazu/2019/reglamento-municipal-de-obra-menor-municipalidad-de-tarrazu words="viernes 24 de abril del 2019"
theorem wd_b3bff27f83797819 : ¬ ((0 < 2019 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2019 4) ∧ (byYears (2019-1) + start 2019 4 + 24 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 4 24 4).mpr h) (by decide)
-- key=r:a2a02c18d076bce910d7588567db1006 cc=us act=2013/2013-18893 words="Tuesday, March 22, 2013"
theorem wd_c106f9fec258dfa6 : ¬ ((0 < 2013 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2013 3) ∧ (byYears (2013-1) + start 2013 3 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 3 22 1).mpr h) (by decide)
-- key=r:18e48649a8a370f7435924b5ddd5769d cc=lu act=acts/rc/1915/1915-05-27-n1 words="Samedi, 10 septembre 1915"
theorem wd_2b7d8de4a6698c86 : ¬ ((0 < 1915 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 1915 9) ∧ (byYears (1915-1) + start 1915 9 + 10 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1915 9 10 5).mpr h) (by decide)
-- key=r:516a3de5333dff489f87b19ebff61c86 cc=ec act=resoluciones/2017/resolucion-ple-cne-2-6-3-2017-ext-proclamar-los-resultados words="jueves 23 de febrero de 2016"
theorem wd_e31fca6d55b13cf8 : ¬ ((0 < 2016 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 2) ∧ (byYears (2016-1) + start 2016 2 + 23 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2016 2 23 3).mpr h) (by decide)
-- key=r:7f615a65428ff6e8a62e86019b42b3cc cc=mx act=acts/reglamento/2012 words="jueves 7 de diciembre de 2012"
theorem wd_f99ca95c2a5b5ce5 : ¬ ((0 < 2012 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2012 12) ∧ (byYears (2012-1) + start 2012 12 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 12 7 3).mpr h) (by decide)
-- key=r:97fdb8c894a9d5fe1c48b1de6e3f24e3 cc=in act=acts/act/2026/act-8-2026 words="Thursday, May 20, 2026"
theorem wd_04b1b0f5d1bc7895 : ¬ ((0 < 2026 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2026 5) ∧ (byYears (2026-1) + start 2026 5 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 5 20 3).mpr h) (by decide)
-- key=r:85eddf779fbaaa0869fbbd19f5dea20d cc=cr act=municipal/santo-domingo/2009/regula-licencias-temporales-de-explotacion-de-licor words="Domingo, 16 de julio del 2009"
theorem wd_7a7e30f20db6edfe : ¬ ((0 < 2009 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2009 7) ∧ (byYears (2009-1) + start 2009 7 + 16 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2009 7 16 6).mpr h) (by decide)
-- key=r:dacfb3620567c57f624c917882c7a059 cc=gb act=acts/uksi/2013/2695 words="Saturday 2nd December 2013"
theorem wd_a19f39fe5e4016ac : ¬ ((0 < 2013 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2013 12) ∧ (byYears (2013-1) + start 2013 12 + 2 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2013 12 2 5).mpr h) (by decide)
-- key=r:cf599ff8b779dbc222556ed57a803a16 cc=ec act=resoluciones/2017/resolucion-no-43-procedimiento-maestro-para-la-evaluacion-de words="Miércoles 24 de marzo de 2017"
theorem wd_d3c6e08f8143092f : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 24 2).mpr h) (by decide)
-- key=r:35321dc30948281ca619cebea554dccc cc=id act=acts/perdes/2023/4 words="Senin, 24 Agustus 2023"
theorem wd_0c8c732ab1563f26 : ¬ ((0 < 2023 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2023 8) ∧ (byYears (2023-1) + start 2023 8 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 8 24 0).mpr h) (by decide)
-- key=r:c4c4d71246b28330e246f2021d954acc cc=lr act=acts/2011/education-reform-law-of-2011 words="Thursday, July 19, 2011"
theorem wd_02a58e60394331e1 : ¬ ((0 < 2011 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2011 7) ∧ (byYears (2011-1) + start 2011 7 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2011 7 19 3).mpr h) (by decide)
-- key=r:7e447ee1310ea2d91c762d954f37c4c9 cc=lu act=acts/rc/1921/1921-08-11-n1 words="31 avril 1922"
theorem cal_5d9909911e8566fb : ¬ (0 < 1922 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1922 4) :=
  fun h => absurd ((calendar 1922 4 31).mpr h) (by decide)
-- key=r:f6287b8cfc80126ffdbd3945bf14999c cc=be act=besl/minister/2014/12-09-1024813/text words="31 juni 2014"
theorem cal_15e7a75dfc22b2b1 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:235f8524bbe248a0465b2fdf1309f3ab cc=pe act=decretos-supremos/2020/018-2020-mtc-decreto-supremo-que-determina-condiciones-para-la-asig words="miércoles 1 de setiembre de 2020"
theorem wd_445ebe104b1629d7 : ¬ ((0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 9) ∧ (byYears (2020-1) + start 2020 9 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2020 9 1 2).mpr h) (by decide)
-- key=r:6b73f73ce0a26f07f51cb5658defb094 cc=id act=acts/keputusan-walikota/2003/423.7-Kep.876-Huk words="Senin, 19 Juni 2003"
theorem wd_c9566b86b78b7634 : ¬ ((0 < 2003 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2003 6) ∧ (byYears (2003-1) + start 2003 6 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 6 19 0).mpr h) (by decide)
-- key=r:922bbcd1159cdae44a08e7b3c154b4cb cc=co act=acts/decreto/2022/557 words="viernes 29 de junio de 2022"
theorem wd_bc87106fb9e77063 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 6 29 4).mpr h) (by decide)
-- key=r:387701fecd237dd7a4b12789e05f1aeb cc=mx act=acts/reglamento/2020/8907 words="JUEVES 27 DE MARZO DE 2020"
theorem wd_1b40ef44f97cb564 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 27 3).mpr h) (by decide)
-- key=r:823cc3553c73d1faab1f6b70bf5d973b cc=cr act=municipal/santo-domingo-de-heredia/2021/reglamento-de-sesiones-concejo-municipal-de-la-mun words="Domingo, 04 de noviembre del 2021"
theorem wd_d1bed4766563e9bd : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 4 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2021 11 4 6).mpr h) (by decide)
-- key=r:03d5a3f1dae0b9f7318f9c50c4be30de cc=mx act=ley-numero-168-de-ciencia-tecnologia-e-innovacion words="jueves 14 de septiembre de 2020"
theorem wd_99a8e6d404017336 : ¬ ((0 < 2020 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2020 9) ∧ (byYears (2020-1) + start 2020 9 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 9 14 3).mpr h) (by decide)
-- key=r:c65442c53fccbe5145caf34a65430065 cc=lu act=acts/rc/1993/1993-03-15-n2 words="jeudi 24 juin 1994"
theorem wd_cfb3d87e703736b7 : ¬ ((0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1994 6) ∧ (byYears (1994-1) + start 1994 6 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1994 6 24 3).mpr h) (by decide)
-- key=r:d9617ad882b3437bf0407ed771b73f47 cc=it act=normativa/dpr/1960/1029 words="DOMENICA\n\n3 dicembre 1954"
theorem wd_19267cb55cbd8729 : ¬ ((0 < 1954 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1954 12) ∧ (byYears (1954-1) + start 1954 12 + 3 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1954 12 3 6).mpr h) (by decide)
-- key=r:39cb6b2320bc5a7eb147f620b1b77d65 cc=ec act=resoluciones/2026/resolucion-6-30-07-2026-de-acuerdo-con-el-contrato-de words="jueves 30 de julio de 2025"
theorem wd_44051cce6de1a2d0 : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 30 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 7 30 3).mpr h) (by decide)
-- key=r:652595faa90e17ad26843d5912616e2f cc=in act=states/assam/gazette/2025/04/02 words="32rd May, 2013"
theorem cal_c390441b406c63f2 : ¬ (0 < 2013 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2013 5) :=
  fun h => absurd ((calendar 2013 5 32).mpr h) (by decide)
-- key=r:c49a827e38d9d76508ee3915223184a5 cc=us act=1997/97-22903 words="Tuesday, August 29, 1997"
theorem wd_a8719d10f83469f9 : ¬ ((0 < 1997 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 8) ∧ (byYears (1997-1) + start 1997 8 + 29 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1997 8 29 1).mpr h) (by decide)
-- key=r:2628e7bd0c9543fe6b8945f798fae8b1 cc=cr act=municipal/santa-barbara/2006/declara-las-micro-cuencas-de-los-rios-ciruelas-segundo-bermu words="jueves 7 de abril de 1997"
theorem wd_0af00e69c4297a19 : ¬ ((0 < 1997 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1997 4) ∧ (byYears (1997-1) + start 1997 4 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 4 7 3).mpr h) (by decide)
-- key=r:42d7c89d5d17fc3d6a285f11d776c201 cc=id act=acts/pergub/2019/39 words="0 Juli 2020"
theorem cal_8f6e071a4cfb44a7 : ¬ (0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2020 7) :=
  fun h => absurd ((calendar 2020 7 0).mpr h) (by decide)
-- key=r:87b94f7d4a558e8cc5b3c283bff1b83b cc=mx act=acts/reglamento/2016 words="martes 4 de julio de 2016"
theorem wd_bcaa7daceff7ea6f : ¬ ((0 < 2016 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2016 7) ∧ (byYears (2016-1) + start 2016 7 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2016 7 4 1).mpr h) (by decide)
-- key=r:a803a369373588107f7d8efc7477a443 cc=in act=states/bihar/gazette/2017/04/10 words="31st April 2017"
theorem cal_ec4b088216c1f5aa : ¬ (0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 4) :=
  fun h => absurd ((calendar 2017 4 31).mpr h) (by decide)
-- key=r:505d0d87cbb6b9329b5d993e446383c8 cc=lu act=acts/rc/1902/1902-06-08-n1 words="31 avril 1901"
theorem cal_7ad004ee4aeec8e6 : ¬ (0 < 1901 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1901 4) :=
  fun h => absurd ((calendar 1901 4 31).mpr h) (by decide)
-- key=r:8f6a465890f98b7d6a76c71bf5b768c2 cc=pe act=decretos-leyes/1971/18854-aprueban-la-ley-organica-de-la-empresa-nacional-del words="32 de Julio de 1970"
theorem cal_2261d57e75d402a4 : ¬ (0 < 1970 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1970 7) :=
  fun h => absurd ((calendar 1970 7 32).mpr h) (by decide)
-- key=r:c28f31135db20af6aeb1dbf67325f803 cc=lu act=acts/rc/1918/1918-09-26-n1 words="jeudi, 11 octobre\n1918"
theorem wd_cc0247c83e2fc0fe : ¬ ((0 < 1918 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 1918 10) ∧ (byYears (1918-1) + start 1918 10 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1918 10 11 3).mpr h) (by decide)
-- key=r:ed03f16920ab6b096bb45d5af78ee545 cc=id act=acts/perdes/2022/1 words="Senin, 24 Agustus 2022"
theorem wd_1e794c17dfcdc6c3 : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 8 24 0).mpr h) (by decide)
-- key=r:84eb7e03a1e28339322d77e731c2765d cc=cm act=arretes/2019/00085-19-fixant-la-duree-de-validite-des-arretes-de words="0 Avril 2005"
theorem cal_db34111211b21f06 : ¬ (0 < 2005 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2005 4) :=
  fun h => absurd ((calendar 2005 4 0).mpr h) (by decide)
-- key=r:ce9ffb102fdc86a9472f8c3c71845903 cc=pa act=leyes/2006/0014-modifica-adiciona-articulos-ley-24-2002 words="lunes 22 de mayo de 2066"
theorem wd_64c5539c8d56b333 : ¬ ((0 < 2066 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2066 5) ∧ (byYears (2066-1) + start 2066 5 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2066 5 22 0).mpr h) (by decide)
-- key=r:a270f9dd98d4f1b1a24ac78a06aeb54c cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_31aff993704a0ace : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:abfb5a270d4e2b7305b5c386ec9d92bb cc=lu act=acts/a/1902/1902-07-22-n1 words="mercredi, 20 août 1992"
theorem wd_df7bf0d09053313e : ¬ ((0 < 1992 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1992 8) ∧ (byYears (1992-1) + start 1992 8 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1992 8 20 2).mpr h) (by decide)
-- key=r:14fe4252e6512a2a2446cfcdb3d82536 cc=mx act=acts/reglamento/2008 words="lunes 21 de julio de 2010"
theorem wd_7f9aa62bdfcd52ad : ¬ ((0 < 2010 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2010 7) ∧ (byYears (2010-1) + start 2010 7 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 7 21 0).mpr h) (by decide)
-- key=r:880e86196a0e85416af543fc0176f81e cc=fr act=2007/04/decret-2007-583-241636 words="29 février 2006"
theorem cal_9717048a57d6b439 : ¬ (0 < 2006 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2006 2) :=
  fun h => absurd ((calendar 2006 2 29).mpr h) (by decide)
-- key=r:ced5bcc42ea5f19840c5e161f3b7c7db cc=mx act=acts/reglamento/1992/AGU-reglamento-del-sistema-de-agua-potable-y-alcantarillado-del-2600 words="miércoles 8 de noviembre de 1992"
theorem wd_bbaf8d68ad9bc6a9 : ¬ ((0 < 1992 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1992 11) ∧ (byYears (1992-1) + start 1992 11 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1992 11 8 2).mpr h) (by decide)
-- key=r:00b9207dca81c09c303016742f6d6054 cc=cr act=municipal/garabito/2018/reforma-acuerdo-que-aprueba-tarifa-para-los-servicios-de-inh words="lunes 09 de enero del 2016"
theorem wd_f78d4324a87c8145 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 9 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 1 9 0).mpr h) (by decide)
-- key=r:24e7f856838d585b94c197091f5c9da8 cc=fr act=acts/deliberation/2023/deliberation-2023-del-23-0410 words="mercredi\n22 novembre 2022"
theorem wd_27229037be31f58a : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 22 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2022 11 22 2).mpr h) (by decide)
-- key=r:09b7e1f8ee3ea5075f78203d3559f7d0 cc=pt act=legislacao/decreto/1963/45xxx/45205 words="31 de Abril de 1961"
theorem cal_bc3ba121c1c79e6b : ¬ (0 < 1961 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1961 4) :=
  fun h => absurd ((calendar 1961 4 31).mpr h) (by decide)
-- key=r:4ec6fac1194327655c9b446ac9151894 cc=pt act=legislacao/decreto-lei/1980/460 words="31 de Junho de 1926"
theorem cal_0c469006769fbc0c : ¬ (0 < 1926 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1926 6) :=
  fun h => absurd ((calendar 1926 6 31).mpr h) (by decide)
-- key=r:79414015a897574f8654cc516c6394a1 cc=cr act=municipal/santo-domingo/2013/reglamento-municipal-de-santo-domingo-de-heredia-de-la-ley-n words="Domingo, 22 de enero del 2014"
theorem wd_1ef3496a11b354be : ¬ ((0 < 2014 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2014 1) ∧ (byYears (2014-1) + start 2014 1 + 22 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2014 1 22 6).mpr h) (by decide)
-- key=r:a6f7c3ab39a006743e423c22d9996c7c cc=mx act=acts/ley/2010 words="viernes 22 de diciembre de 2010"
theorem wd_a7f8840a979cdd10 : ¬ ((0 < 2010 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2010 12) ∧ (byYears (2010-1) + start 2010 12 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2010 12 22 4).mpr h) (by decide)
-- key=r:b77c711d68ba4568ddaef9b48fffc16e cc=mx act=acts/reglamento/2016 words="miércoles 18 de octubre de 2016"
theorem wd_17d548fd453fd816 : ¬ ((0 < 2016 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 10) ∧ (byYears (2016-1) + start 2016 10 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 10 18 2).mpr h) (by decide)
-- key=r:f678203220722855c49d4500edc3a888 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_1af4b5101e12378d : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:93e4556fa5cc4d77130a5b8babc05e08 cc=cr act=municipal/escazu/2024/reglamento-para-la-conformacion-organizacion-y-funcionamient words="miércoles 27 de agosto 2024"
theorem wd_e7f1ed23a1001f59 : ¬ ((0 < 2024 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2024 8) ∧ (byYears (2024-1) + start 2024 8 + 27 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 8 27 2).mpr h) (by decide)
-- key=r:dfe65d8e43ea9ea1e6278de584e2e713 cc=mx act=acts/reglamento/2019 words="sábado 9 de noviembre de 2020"
theorem wd_4934f59ed69d8400 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 9 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2020 11 9 5).mpr h) (by decide)
-- key=r:66789d59536517f195d6c56c4cf103f1 cc=fr act=acts/reglement/2025/2025-12-11-reglement-interieur words="32\nDécembre 2025"
theorem cal_156870534d419145 : ¬ (0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2025 12) :=
  fun h => absurd ((calendar 2025 12 32).mpr h) (by decide)
-- key=r:afa4fcc44d51db0b2b050f2fe226b069 cc=mx act=acts/ley/2021 words="miércoles 14 de junio de 2021"
theorem wd_ae3beb781d004712 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 6 14 2).mpr h) (by decide)
-- key=r:cd3a770ddc3b28289d77d0d883e073eb cc=cr act=municipal/santo-domingo/2011/reforma-reglamento-general-de-tesoreria words="Domingo, 6 de junio del 2011"
theorem wd_7bc9baa1aeb39f28 : ¬ ((0 < 2011 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2011 6) ∧ (byYears (2011-1) + start 2011 6 + 6 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2011 6 6 6).mpr h) (by decide)
-- key=r:de4dfef1ebd7ea7ddbe983fb38c5e570 cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_067cdf773c6a6c67 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:55c0d98732f7482f3614970921b98d54 cc=us act=presidential-documents/1998/98-29454 words="Friday, November 2, 1998"
theorem wd_b181847f7177ba21 : ¬ ((0 < 1998 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 1998 11) ∧ (byYears (1998-1) + start 1998 11 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1998 11 2 4).mpr h) (by decide)
-- key=r:2b9fa2e0f0929a47ba1ce1a9488de5db cc=mx act=acts/ley/1986 words="Viernes 12 de Septiembre de 1996"
theorem wd_0778d0a74ca010ab : ¬ ((0 < 1996 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1996 9) ∧ (byYears (1996-1) + start 1996 9 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1996 9 12 4).mpr h) (by decide)
-- key=r:d4045e23ccfa237c74ee3b15821c269b cc=lu act=acts/rc/1915/1915-03-29-n1 words="Mardi, 30 avril 1915"
theorem wd_d34c6c3e3bd1b025 : ¬ ((0 < 1915 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1915 4) ∧ (byYears (1915-1) + start 1915 4 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1915 4 30 1).mpr h) (by decide)
-- key=r:eb954f22306eed116e8271ccae553c13 cc=pa act=constituciones/1983/0002-constitucion-politica-republica-panama-1972-reformada words="lunes 6 de junio de 1953"
theorem wd_c6ffece4ee43f2f3 : ¬ ((0 < 1953 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1953 6) ∧ (byYears (1953-1) + start 1953 6 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1953 6 6 0).mpr h) (by decide)
-- key=r:d51ef4aee27cbe77bb0383b2a230949f cc=ro act=tratat/2023/06-30-amendament words="32 decembrie 2026"
theorem cal_6b588142ff7dd3eb : ¬ (0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2026 12) :=
  fun h => absurd ((calendar 2026 12 32).mpr h) (by decide)
-- key=r:4abcaacd361041027b3b57c8a5a91239 cc=cr act=municipal/santo-domingo/2007/reforma-reglamento-autonomo-de-organizacion-y-funcionamiento words="Domingo, 17 de enero del 2007"
theorem wd_0e51f257e1c7fc55 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 17 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2007 1 17 6).mpr h) (by decide)
-- key=r:2d24131fb7b234c1b02474e9084761a6 cc=gb act=acts/uksi/1998/2353 words="31 November 2018"
theorem cal_e08e008b9b956b43 : ¬ (0 < 2018 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 11) :=
  fun h => absurd ((calendar 2018 11 31).mpr h) (by decide)
-- key=r:a39021700e174f7e6f29e65ae0222e86 cc=cr act=municipal/vazquez-de-coronado/2008/reglamento-para-el-manejo-discriminando-de-desechos-sol words="lunes 24 de diciembre, 2008"
theorem wd_bf2ca3c2bb34c410 : ¬ ((0 < 2008 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2008 12) ∧ (byYears (2008-1) + start 2008 12 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 12 24 0).mpr h) (by decide)
-- key=r:17507abe128e522e962ecfdf1812be91 cc=ar act=ley/2014/7855 words="0 de Diciembre de 2014"
theorem cal_932923d8242ac0bc : ¬ (0 < 2014 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2014 12) :=
  fun h => absurd ((calendar 2014 12 0).mpr h) (by decide)
-- key=r:80e780bbed1773eb942779df14ca1fb3 cc=cr act=municipal/san-rafael-de-heredia/2006/acoge-la-propuesta-de-declaracion-de-zonificacion-del words="lunes 7 de junio del 2006"
theorem wd_ad3e66eec35cfaad : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 6 7 0).mpr h) (by decide)
-- key=r:8ca202d3b5ca61d8637d9d8b82a151fa cc=id act=acts/perwal/2019/15 words="30 Februari 2018"
theorem wd_2e5eb7dcfd77cbe1 : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 24 2).mpr h) (by decide)
-- key=r:acbe5f05f2289ea2e9c1a81937bede27 cc=mx act=acts/reglamento/2008 words="viernes 23 de julio de 2008"
theorem wd_647a218e8823f2ed : ¬ ((0 < 2008 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2008 7) ∧ (byYears (2008-1) + start 2008 7 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 7 23 4).mpr h) (by decide)
-- key=r:2f9f6fcb406634f3c5419156679de30c cc=us act=1997/97-13837 words="Thursday, October 21, 1997"
theorem wd_cbd04853229f3620 : ¬ ((0 < 1997 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1997 10) ∧ (byYears (1997-1) + start 1997 10 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 10 21 3).mpr h) (by decide)
-- key=r:6748a3bf946ff4fd8dc6082e341103f6 cc=py act=acts/ordenanza/2017/76 words="martes 12 de enero\nde 2017"
theorem wd_5ffc444de6b6e084 : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 1 12 1).mpr h) (by decide)
-- key=r:9af5ad2727723045b2f82762b802a21b cc=pe act=acts/acuerdo-de-concejo/2023/acuerdo-de-concejo-136-2023-c-cpp words="00 de noviembre de 2023"
theorem cal_919a0b454348346b : ¬ (0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2023 11) :=
  fun h => absurd ((calendar 2023 11 0).mpr h) (by decide)
-- key=r:4ae69c5e5a3fce70e0ed1ae1eb7e66d4 cc=cr act=municipal/perez-zeledon/2002/descripcion-de-requisitos-y-tramites-que-se-realizan-en-la-m words="martes 30 de diciembre de 1999"
theorem wd_0e7d9bf5bf833e41 : ¬ ((0 < 1999 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1999 12) ∧ (byYears (1999-1) + start 1999 12 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1999 12 30 1).mpr h) (by decide)
-- key=r:7353543f3aad9c24765d89eea22c2f19 cc=ec act=ordenanzas/2016/ordenanza-001-2016-los-tramites-traslaticios-de-dominio words="JUEVES 4 DE MAYO DE 2012"
theorem wd_c61bc5b95fa7e2bb : ¬ ((0 < 2012 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2012 5) ∧ (byYears (2012-1) + start 2012 5 + 4 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 5 4 3).mpr h) (by decide)
-- key=r:1ea171dd599fb004533fa511c34807cf cc=pa act=leyes/1985/0013-aprueba-acuerdo-marco-cooperacion-economica-entre words="jueves 26 de diciembre de 1955"
theorem wd_a9f3b363269e9180 : ¬ ((0 < 1955 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1955 12) ∧ (byYears (1955-1) + start 1955 12 + 26 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1955 12 26 3).mpr h) (by decide)
-- key=r:d16d4358cd96d298401bcd1af6ccd03d cc=tt act=acts/order/1991/23 words="Tuesday 11th February, 1991"
theorem wd_de1eebd8b09ef18a : ¬ ((0 < 1991 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 1991 2) ∧ (byYears (1991-1) + start 1991 2 + 11 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1991 2 11 1).mpr h) (by decide)
-- key=r:df7cca2da8566ff70dde83c275605775 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_7e08c9b94f94d392 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:2d6411a85ab05cab9b9bd28c8946f6ae cc=pa act=leyes/1979/0015-aprueba-convenio-comercial-entre-gobierno-republica words="jueves 24 de abril de 1950"
theorem wd_a5459246a87bd8c9 : ¬ ((0 < 1950 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1950 4) ∧ (byYears (1950-1) + start 1950 4 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1950 4 24 3).mpr h) (by decide)
-- key=r:d88677644828c6f01a8186751829fdf6 cc=cr act=municipal/santo-domingo/2008/manual-de-procedimiento-para-control-de-transferencias-a-org words="Domingo, 21 de julio del 2008"
theorem wd_a45fa3226c8bdcd9 : ¬ ((0 < 2008 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2008 7) ∧ (byYears (2008-1) + start 2008 7 + 21 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2008 7 21 6).mpr h) (by decide)
-- key=r:f57d3448ee514af886c85a89ce616d66 cc=cr act=municipal/heredia/2022/reglamento-para-el-cobro-de-tarifas-y-multas-por-omisiones-a words="0 de abril de 1998"
theorem cal_2d73a4e96f62548f : ¬ (0 < 1998 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 1998 4) :=
  fun h => absurd ((calendar 1998 4 0).mpr h) (by decide)
-- key=r:213863e0b76aea808e639d132f4d9079 cc=pe act=acts/decreto-de-alcaldia/2026/decreto-de-alcaldia-1-2026-mph-a words="jueves 19 de febrero de 2023"
theorem wd_37b9854f9a473304 : ¬ ((0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2023 2) ∧ (byYears (2023-1) + start 2023 2 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 2 19 3).mpr h) (by decide)
-- key=r:3c2e632eba16ac64f91a16017604484e cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_8f1ae902c4a0f1ad : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:618b68ceca30347b84307c16aedcdf81 cc=be act=ordonnance/brussels-capital/2003/2003031641 words="mardi 17 décembre 2003"
theorem wd_3d990161b4331237 : ¬ ((0 < 2003 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2003 12) ∧ (byYears (2003-1) + start 2003 12 + 17 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 12 17 1).mpr h) (by decide)
-- key=r:2fcdd23f3d4ac21df85e5842da8ea801 cc=ec act=acts/ordenanza/2023/2023-002-op-gadpeo-cb words="miércoles 12 de abril de 2001"
theorem wd_bd28c3f84ea2b720 : ¬ ((0 < 2001 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2001 4) ∧ (byYears (2001-1) + start 2001 4 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2001 4 12 2).mpr h) (by decide)
-- key=r:8241bb77a50731787fcda6d2c92b6fe5 cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_c26513475c8f0fb3 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:3300ee18b6d7a458b453cedad58c5d82 cc=be act=besl/minister/2015/06-17-1025521/text words="31 juni 2014"
theorem cal_3d2d22354f4d3e0f : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:56de1c9fd47724264669a0e1a6dc4bb9 cc=us act=2004/04-21742 words="Friday, September 2, 2004"
theorem wd_b77875dc5bbf6697 : ¬ ((0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2004 9) ∧ (byYears (2004-1) + start 2004 9 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 9 2 4).mpr h) (by decide)
-- key=r:5cbac175e8bd04c4d85a33fd285750e0 cc=cr act=municipal/santo-domingo-de-heredia/2023/reforma-reglamento-de-sesiones-concejo-municipal-d words="martes 12 de enero de 2023"
theorem wd_ca9b9dcbdf1a2288 : ¬ ((0 < 2023 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2023 1) ∧ (byYears (2023-1) + start 2023 1 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 1 12 1).mpr h) (by decide)
-- key=r:bda548a66995909b1c953e9f308ce091 cc=mx act=acts/reglamento/2020/8626 words="JUEVES 07 ENERO DE 2020"
theorem wd_fca82fc47f6c5a0c : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 1 7 3).mpr h) (by decide)
-- key=r:d6e4de21aac77a7e5b524b36d5bde569 cc=sm act=decreti/1955/41-emissione-di-una-serie-di-francobolli-celebrativi words="Martedì 15 dicembre 1955"
theorem wd_4cec9775f465c4fc : ¬ ((0 < 1955 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1955 12) ∧ (byYears (1955-1) + start 1955 12 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1955 12 15 1).mpr h) (by decide)
-- key=r:d8b6387575023126ecd2f6e6fdacf824 cc=in act=central/gazette/1955/12/30/e.1955.145 words="32th September, 1953"
theorem cal_99073f2332e2aed3 : ¬ (0 < 1953 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1953 9) :=
  fun h => absurd ((calendar 1953 9 32).mpr h) (by decide)
-- key=r:7375df93063363401a29882987e4189f cc=mx act=acts/reglamento/1977 words="sábado 26 de abril de 1977"
theorem wd_57934a3a599fc9c8 : ¬ ((0 < 1977 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1977 4) ∧ (byYears (1977-1) + start 1977 4 + 26 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1977 4 26 5).mpr h) (by decide)
-- key=r:385cbaade9f82dd870fc510990694a1c cc=fr act=acts/deliberation/2020/1859-20 words="lundi 15 septembre 2017"
theorem wd_6997acf64dd24343 : ¬ ((0 < 2017 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2017 9) ∧ (byYears (2017-1) + start 2017 9 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2017 9 15 0).mpr h) (by decide)
-- key=r:5f118e875e50774ff098b359590110a6 cc=mx act=ley/2001/ley-sobre-los-derechos-de-las-personas-con-discapacidad words="miércoles 1 de junio de 2001"
theorem wd_196e9863a6fa6260 : ¬ ((0 < 2001 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2001 6) ∧ (byYears (2001-1) + start 2001 6 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2001 6 1 2).mpr h) (by decide)
-- key=r:43c59e9ab5b4136ce8e8ff71eeb6c76e cc=lr act=acts/2014/an-act-against-criminal-conveyance-of-land-cap-95 words="Thursday, September 9,\n2012"
theorem wd_91447c07460e0744 : ¬ ((0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2012 9) ∧ (byYears (2012-1) + start 2012 9 + 9 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2012 9 9 3).mpr h) (by decide)
-- key=r:472583d36c34d85f0086e5aef6bc5fe2 cc=ec act=resoluciones/2016/resolucion-no-257-manual-general-de-cuarentena-animal words="Viernes 30 de diciembre de 2017"
theorem wd_8c6de8d9cf90390b : ¬ ((0 < 2017 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2017 12) ∧ (byYears (2017-1) + start 2017 12 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 12 30 4).mpr h) (by decide)
-- key=r:7a1231e778cb976f69d631f47d37932e cc=au act=acts/instrument/2023/F2023L00919 words="31 November 2026"
theorem cal_3a5571b58d747743 : ¬ (0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 11) :=
  fun h => absurd ((calendar 2026 11 31).mpr h) (by decide)
-- key=r:560b358bfbb4c709fc4580913179426d cc=sb act=regulations/2013/tobacco-control-regulations-2013-legal-notice-no-921-of-2013 words="Friday 12th December, 2013"
theorem wd_34bbb06e4e775db7 : ¬ ((0 < 2013 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2013 12) ∧ (byYears (2013-1) + start 2013 12 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 12 12 4).mpr h) (by decide)
-- key=r:cfce83baf89849709e34dc12d9b1f43e cc=pe act=decretos-de-urgencia/2021/055-2021-decreto-de-urgencia-que-establece-medidas-extraordinari words="sábado 01 de junio de 2021"
theorem wd_f955e5580956e9f8 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2021 6 1 5).mpr h) (by decide)
-- key=r:399dbd42690e1adf2f7c082975895753 cc=ec act=resoluciones/2016/resolucion-no-arcsa-de-002-2016-modifica-la-resolucion-no words="Viernes 26 de enero de 2016"
theorem wd_28ebe72eeabec67b : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 1 26 4).mpr h) (by decide)
-- key=r:e3809dfab5b2aaea307d507f3a1fcdce cc=lu act=acts/rc/1903/1903-03-13-n1 words="31 novembre\n\n1902"
theorem cal_d1262fd189a2e03b : ¬ (0 < 1902 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1902 11) :=
  fun h => absurd ((calendar 1902 11 31).mpr h) (by decide)
-- key=r:f012742f96764d5bb9faa56c5dcfdba1 cc=ec act=resoluciones/2025/resolucion-123-so-26-caces-2024-el-objeto-de-la-presente words="viernes 22 de marzo de 2023"
theorem wd_2b4c9a7d3581c8b0 : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2023 3 22 4).mpr h) (by decide)
-- key=r:cb95be4860298b36f9ee87f36db1f204 cc=au act=acts/regulation/2008/F2008L02216 words="29 February 2007"
theorem cal_28f1f8e47202679e : ¬ (0 < 2007 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2007 2) :=
  fun h => absurd ((calendar 2007 2 29).mpr h) (by decide)
-- key=r:36f6853105b83d95b534714785847017 cc=de act=teil-2/1985/027-11 words="Dienstag, 15. September 1972"
theorem wd_4ec7089daaa09ec2 : ¬ ((0 < 1972 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1972 9) ∧ (byYears (1972-1) + start 1972 9 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1972 9 15 1).mpr h) (by decide)
-- key=r:6c85e6511a99302ab005773d702b4bd5 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_3ce77c546fed0ca1 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:74ecf05249625785acfbf3194d6901e5 cc=br act=decreto-lei/1946/01/decreto-lei-8546-de-1946 words="32 de dezembro de 1937"
theorem cal_6ddbe468a7bca49f : ¬ (0 < 1937 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1937 12) :=
  fun h => absurd ((calendar 1937 12 32).mpr h) (by decide)
-- key=r:56933031654b5ed648cd1dce798639b3 cc=cr act=municipal/escazu/2004/reforma-al-reglamento-para-el-otorgamiento-de-becas-para-est words="lunes 5 de agosto del 2004"
theorem wd_0774561f56d41dcf : ¬ ((0 < 2004 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2004 8) ∧ (byYears (2004-1) + start 2004 8 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2004 8 5 0).mpr h) (by decide)
-- key=r:a1366bf47d82088c8f29f37e9077ec76 cc=im act=statutory-documents/2007/sd-0439-creg-ny-baa-back-road-onchan-temporary-clearway-order-2oo words="Wednesday 23 May 2017"
theorem wd_0619e718133934e0 : ¬ ((0 < 2017 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2017 5) ∧ (byYears (2017-1) + start 2017 5 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 5 23 2).mpr h) (by decide)
-- key=r:f2f64fe742ec46f83e246ee8014a8f21 cc=ec act=resoluciones/2016/resolucion-no-arcsa-de-002-2016-modifica-la-resolucion-no words="Viernes 26 de enero de 2016"
theorem wd_ffd67a9d4fc8d708 : ¬ ((0 < 2016 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2016 1) ∧ (byYears (2016-1) + start 2016 1 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 1 26 4).mpr h) (by decide)
-- key=r:d46d2b78acc310003807783396c2b427 cc=cr act=municipal/santo-domingo/2003/reglamento-del-archivo-central words="Domingo, 9 de julio del 2003"
theorem wd_32270e88f50b8c9b : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2003 7 9 6).mpr h) (by decide)
-- key=r:94bbe9c52c5227061f508abd155a1586 cc=fr act=acts/deliberation/2025/deliberation-2025-25-0812 words="samedi 24 mai 2024"
theorem wd_c3695a89e78c9193 : ¬ ((0 < 2024 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2024 5) ∧ (byYears (2024-1) + start 2024 5 + 24 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2024 5 24 5).mpr h) (by decide)
-- key=r:d21d881c96dd265fa8383578118ca644 cc=cr act=municipal/carrillo/2009/reglamento-para-la-realizacion-de-fiestas-civicas-ferias-min words="martes 16 de diciembre del 2007"
theorem wd_6301789596dc41da : ¬ ((0 < 2007 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2007 12) ∧ (byYears (2007-1) + start 2007 12 + 16 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2007 12 16 1).mpr h) (by decide)
-- key=r:e0abee3631e4d8be7fa98d0cba827d68 cc=ar act=ordenanza/2026/6800 words="martes 24 de marzo de 1976"
theorem wd_defc823a3de97400 : ¬ ((0 < 1976 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1976 3) ∧ (byYears (1976-1) + start 1976 3 + 24 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1976 3 24 1).mpr h) (by decide)
-- key=r:78832cc302cb0e2ca745c8fee5878b3f cc=au act=acts/instrument/2025/F2025L00213 words="31 June 2025"
theorem cal_c4a8b2e0b1d6c2d4 : ¬ (0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 6) :=
  fun h => absurd ((calendar 2025 6 31).mpr h) (by decide)
-- key=r:529f30aab4ca56f36db97a2b5071d1aa cc=fr act=acts/reglement/2017/03268_PLU_20170407 words="31\n\nAvril 2017"
theorem cal_659f32d092ded073 : ¬ (0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 4) :=
  fun h => absurd ((calendar 2017 4 31).mpr h) (by decide)
-- key=r:59155bcf4b366ae82023146e637edd31 cc=cr act=municipal/la-union/2020/reglamento-para-el-uso-de-estacionamientos-autorizados-de-la words="martes 21 de marzo del 2020"
theorem wd_be60ffdfc1172985 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 3 21 1).mpr h) (by decide)
-- key=r:a0bf1746d7d6e3aa8d7504d1e047d111 cc=us act=presidential-documents/1999/99-13326 words="Monday, May 24, 1998"
theorem wd_0c443f7cb0f5415f : ¬ ((0 < 1998 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 1998 5) ∧ (byYears (1998-1) + start 1998 5 + 24 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 5 24 0).mpr h) (by decide)
-- key=r:194b0cf91f7221722c5d9df0e488c46a cc=lu act=acts/rc/1904/1904-08-23-n1 words="32 août 1904"
theorem cal_de9e492722b31def : ¬ (0 < 1904 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1904 8) :=
  fun h => absurd ((calendar 1904 8 32).mpr h) (by decide)
-- key=r:a98270d1d138d38f3621f9271cb22529 cc=pr act=acts/ordinance/2026/2025-2026-06 words="0 de junio de 2026"
theorem cal_74d6c7e87ed08b25 : ¬ (0 < 2026 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2026 6) :=
  fun h => absurd ((calendar 2026 6 0).mpr h) (by decide)
-- key=r:f0b069a8cce43f1ad8e4e9eeeab85993 cc=pa act=leyes/2008/0067-desarrolla-jurisdiccion-cuentas-reforma-ley-32 words="jueves 20 de noviembre de 2006"
theorem wd_81edc69c849c810b : ¬ ((0 < 2006 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2006 11) ∧ (byYears (2006-1) + start 2006 11 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 11 20 3).mpr h) (by decide)
-- key=r:c884faf349333cf6899f2b1b6f9e9c4a cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_0303ff43da4024d0 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:488f67132964b301aa7d681993909fdb cc=pa act=constituciones/1983/0001-constitucion-politica-republica-panama-1972-reformada words="viernes, 20 de mayo de 1985"
theorem wd_cce1a9ce8f04d2e2 : ¬ ((0 < 1985 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1985 5) ∧ (byYears (1985-1) + start 1985 5 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1985 5 20 4).mpr h) (by decide)
-- key=r:56d558b705d62dbc7f170bddd68f2b73 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_8d8b7cc79879f53c : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:1afc3c1624da79622f4b15cb1a2c932e cc=be act=loi/economie-pme-classes-moyennes-energie/2016/2016011493 words="00 décembre 2016"
theorem cal_507364c9d448e090 : ¬ (0 < 2016 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2016 12) :=
  fun h => absurd ((calendar 2016 12 0).mpr h) (by decide)
-- key=r:31c1dd2cbbe9a16e1fe2403352885ee3 cc=cr act=municipal/canas/2007/reglamento-de-organizacion-y-funcionamiento-de-la-auditoria words="viernes 18 de setiembre, 2007"
theorem wd_a5b616b8052b2251 : ¬ ((0 < 2007 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2007 9) ∧ (byYears (2007-1) + start 2007 9 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 9 18 4).mpr h) (by decide)
-- key=r:52075e8c9bf75756f9500ef2effeb0c2 cc=nl act=acts/regeling/2013/regeling-2013-CVDR322376 words="29 februari 2011"
theorem cal_87b2e6d2a7b74e3e : ¬ (0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2011 2) :=
  fun h => absurd ((calendar 2011 2 29).mpr h) (by decide)
-- key=r:97002d2b2a9a3732703da706c92f0bf2 cc=ar act=ordenanza/2024/8086 words="domingo 22 de noviembre de 2024"
theorem wd_b8b5067b6125ac07 : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 22 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 11 22 6).mpr h) (by decide)
-- key=r:a7bd053db6dbd2f13e9e87fa42bb543a cc=mc act=ordonnances-souveraines/1993/10.870-rendant-executoires-les-amendements-aux-annexes-i words="0 octobre 1989"
theorem cal_f446139f9a20fa7f : ¬ (0 < 1989 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 1989 10) :=
  fun h => absurd ((calendar 1989 10 0).mpr h) (by decide)
-- key=r:f92f838ea638bdcdbca1caf6b56f90a1 cc=it act=lr-1993-015 words="32 dicembre 1990"
theorem cal_df7c1e7c2654da3a : ¬ (0 < 1990 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1990 12) :=
  fun h => absurd ((calendar 1990 12 32).mpr h) (by decide)
-- key=r:376870b1e6882ffaaacc4007dde8c9c3 cc=mx act=acts/reglamento/2021/scjn-150956 words="miércoles 3 de septiembre de 2021"
theorem wd_740e5301dd6eab28 : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 9 3 2).mpr h) (by decide)
-- key=r:1f6e71be37d2613719c74b0bf594fe52 cc=be act=besl/vlaamse-regering/2010/09-24-1019700/text words="31 juni 1990"
theorem cal_c152d2a0cf86ebf5 : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=r:5856b6e9526f8ac9d3f068cff82910f0 cc=mx act=ley-de-agua-potable-y-alcantarillado words="miércoles 6 de octubre de 1981"
theorem wd_a912cacbd36a8aca : ¬ ((0 < 1981 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1981 10) ∧ (byYears (1981-1) + start 1981 10 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1981 10 6 2).mpr h) (by decide)
-- key=r:5ebd8a58135b3325352672191aac9c87 cc=au act=acts/instrument/2025/F2025L00213 words="31 June 2025"
theorem cal_c8142903ffef129e : ¬ (0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 6) :=
  fun h => absurd ((calendar 2025 6 31).mpr h) (by decide)
-- key=r:8a3e3435fed817b391c62b1104f7facf cc=mx act=acts/ley/2023/scjn-170212 words="martes 30 de diciembre de 2023"
theorem wd_82b4189ebcb20ffe : ¬ ((0 < 2023 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2023 12) ∧ (byYears (2023-1) + start 2023 12 + 30 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 12 30 1).mpr h) (by decide)
-- key=r:507343f33fb5622d9c50b3730fed3b92 cc=mx act=acts/ley/2018 words="jueves 29 de septiembre de 2018"
theorem wd_2e46428893f878d2 : ¬ ((0 < 2018 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2018 9) ∧ (byYears (2018-1) + start 2018 9 + 29 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 9 29 3).mpr h) (by decide)
-- key=r:86bfd78d132655910112b6d71ddf3fe5 cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_b2fef5ca6c0fd8e2 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:f5006da06ef587e485229065bb13d113 cc=mx act=ley-de-hacienda words="miércoles 01 de noviembre del 2020"
theorem wd_2dd557b2a8798f23 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2020 11 1 2).mpr h) (by decide)
-- key=r:da260632bb6de7d2337a5740c6dc60fb cc=nl act=zbo/2024/33023 words="31 november 2024"
theorem cal_0d5a91ca009cd4d7 : ¬ (0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 11) :=
  fun h => absurd ((calendar 2024 11 31).mpr h) (by decide)
-- key=r:33e2f64b55f479dde23b2c0cd182a997 cc=be act=besl/minister/2015/06-15-1025648/text words="31 juni 2014"
theorem cal_e19628c34692f4c6 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:0a86798d6c29368a962df52435cc393f cc=mx act=acts/reglamento/2008/AGU-reglamento-de-la-comision-de-honor-y-justicia-de-la-64210 words="miércoles 6 de octubre de 2008"
theorem wd_755411c4cd5819d3 : ¬ ((0 < 2008 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2008 10) ∧ (byYears (2008-1) + start 2008 10 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 10 6 2).mpr h) (by decide)
-- key=r:58ecce64594815c8018692b2f3d44f8e cc=be act=gecod-decr/2016/10-28-1027707/text words="31 juni 1990"
theorem cal_049fdadffdc3b6a8 : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=r:9132716c7e9dac53646960f2a454d92b cc=ar act=ordenanza/2025/10070 words="Martes 9 de mayo de 2025"
theorem wd_9e031ed705878def : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 5 9 1).mpr h) (by decide)
-- key=r:fca9267fcfd9ab897dff12cd5a55dfbf cc=mx act=acts/reglamento/2006 words="domingo 30 de junio de 2006"
theorem wd_c4d0a2ddfe6b99b0 : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 30 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 6 30 6).mpr h) (by decide)
-- key=r:cfaaa4c431cde57c66b4316064229e1b cc=cr act=municipal/san-rafael-de-heredia/2006/se-instruye-al-alcalde-para-que-cada-vez-que-un-admin words="jueves 7 de abril de 1997"
theorem wd_34718042d2aa1c11 : ¬ ((0 < 1997 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1997 4) ∧ (byYears (1997-1) + start 1997 4 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 4 7 3).mpr h) (by decide)
-- key=r:159afe1fc03a967f7405b44125e16e04 cc=lu act=acts/rc/1920/1920-08-08-n1 words="Samedi, 20 février 1921"
theorem wd_43fa905bfdd491f4 : ¬ ((0 < 1921 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1921 2) ∧ (byYears (1921-1) + start 1921 2 + 20 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1921 2 20 5).mpr h) (by decide)
-- key=r:5307b41a5a980b88ec52ba8ce413d06e cc=mx act=acts/reglamento/2013 words="viernes 10 de septiembre de 2013"
theorem wd_12d6c5fddc30e520 : ¬ ((0 < 2013 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2013 9) ∧ (byYears (2013-1) + start 2013 9 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 9 10 4).mpr h) (by decide)
-- key=r:42d6f029863fd588bfeba495c50c794b cc=in act=states/goa/gazette/2009/06/04 words="29th February, 2010"
theorem cal_94bbd04fac52e520 : ¬ (0 < 2010 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2010 2) :=
  fun h => absurd ((calendar 2010 2 29).mpr h) (by decide)
-- key=r:7100c1d544bcbd3fcffa02df6f4d4745 cc=ec act=acts/resolucion/1997/168 words="viernes 20 de febrero de 1997"
theorem wd_98706e40c2af357f : ¬ ((0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1997 2) ∧ (byYears (1997-1) + start 1997 2 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1997 2 20 4).mpr h) (by decide)
-- key=r:eccf5aff49ddf4a637c8b054e3be3702 cc=ec act=leyes/2022/ley-reformatoria-de-la-ley-de-seguridad-social-referent words="Martes 19 de noviembre de 2022"
theorem wd_d466044c2af9008b : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 11 19 1).mpr h) (by decide)
-- key=r:9d2441ad27eb3b7b25afb48416d12824 cc=tz act=subsidiary/2021/regulations/0671-the-law-reform-review-of-laws-regulations-2021 words="Tuesday, 20th March, 2019"
theorem wd_62105a669c69838c : ¬ ((0 < 2019 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2019 3) ∧ (byYears (2019-1) + start 2019 3 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2019 3 20 1).mpr h) (by decide)
-- key=r:7f2ececf11e6fd61f9a7d695ae60b240 cc=pe act=acts/acuerdo-de-concejo/2023/acuerdo-de-concejo-102-2023-acss words="lunes 01 de octubre de 2023"
theorem wd_24ddfdb9a8a163e0 : ¬ ((0 < 2023 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 10) ∧ (byYears (2023-1) + start 2023 10 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 10 1 0).mpr h) (by decide)
-- key=r:f5ad7b38be883e155acc4357b5e0708c cc=ni act=codigos/codigo-civil-de-la-republica-de-nicaragua words="viernes 6 de febrero de 1904"
theorem wd_dba3a4b943b07b43 : ¬ ((0 < 1904 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1904 2) ∧ (byYears (1904-1) + start 1904 2 + 6 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1904 2 6 4).mpr h) (by decide)
-- key=r:4ba66a96b310b2828e0838fdfa7993df cc=lu act=acts/rc/1934/1934-05-27-n1 words="Samedi, 8 octobre 1934"
theorem wd_0dca57f1a84bede0 : ¬ ((0 < 1934 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1934 10) ∧ (byYears (1934-1) + start 1934 10 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1934 10 8 5).mpr h) (by decide)
-- key=r:c56bb2176091afbbdbbfc341dadd3dbc cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_325cefc23b7a09eb : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:24f293976b66cfe47749540e3688483e cc=pe act=acts/acuerdo-de-concejo/2023/acuerdo-de-concejo-124-2023-c-cpp words="sábado 13 de noviembre de 2023"
theorem wd_5d03e71edb4b23c8 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 13 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 11 13 5).mpr h) (by decide)
-- key=r:8c0fb732738b03f998c9725c93fa1fbc cc=mx act=ley-del-centro-de-investigaciones-bibliograficas-de-zacateca words="sábado 12 de julio del 2006"
theorem wd_aabf9e241b7a2ac1 : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 12 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2006 7 12 5).mpr h) (by decide)
-- key=r:3665b22198c1378fbe22216d9e9a85e7 cc=mx act=acts/ley/2021 words="martes 12 de octubre de 2022"
theorem wd_bedb564bb740e1e9 : ¬ ((0 < 2022 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2022 10) ∧ (byYears (2022-1) + start 2022 10 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 10 12 1).mpr h) (by decide)
-- key=r:aa164a33050fb6d0dc3a58ac6cc48a6a cc=us act=proclamations/proc-6845 words="Thursday, October 25, 1995"
theorem wd_2bf0f2cbf4dbc4de : ¬ ((0 < 1995 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1995 10) ∧ (byYears (1995-1) + start 1995 10 + 25 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1995 10 25 3).mpr h) (by decide)
-- key=r:44bebdca0199a9f33472051157cec707 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_9e219fbf99b4f39d : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:8a511132e8540f44b4e0f8274ada2a99 cc=cr act=municipal/san-pablo/2009/declara-la-micro-cuenca-del-rio-bermudez-que-este-dentro-de words="jueves 7 de abril de 1997"
theorem wd_e9286bd7f8880c1e : ¬ ((0 < 1997 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 1997 4) ∧ (byYears (1997-1) + start 1997 4 + 7 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1997 4 7 3).mpr h) (by decide)
-- key=r:8585d3872af017cc6e4e6c98d05f78d6 cc=in act=central/gazette/1957/09/30/e.1957.218 words="31th September, 1957"
theorem cal_b0588bc580be6108 : ¬ (0 < 1957 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1957 9) :=
  fun h => absurd ((calendar 1957 9 31).mpr h) (by decide)
-- key=r:91ed64e393dc83f71f0e96e2705a76cb cc=tn act=lois/1983/015-ratification-de-l-accord-de-siege-conclu-a-tunis-le-9-juin/fr words="mardi 22 février 1989"
theorem wd_e922c72ee98eaba8 : ¬ ((0 < 1989 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1989 2) ∧ (byYears (1989-1) + start 1989 2 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1989 2 22 1).mpr h) (by decide)
-- key=r:b73564d291e57e8507e6a8159c3a2306 cc=cl act=acts/ordenanza/1996/737-1996-12-24-9802b8d3 words="miércoles 6 de diciembre de 1996"
theorem wd_7ca3436fd14df04f : ¬ ((0 < 1996 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 1996 12) ∧ (byYears (1996-1) + start 1996 12 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1996 12 6 2).mpr h) (by decide)
-- key=r:16356c6280ac8903dcb390fd00416054 cc=lr act=regulations/2016/regulation-no-cbl-rsd-ins-005-2016-concerning-prudential-req words="MONDAY, MARCH 23, 2016"
theorem wd_b2d5552ddbd031e9 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 23 0).mpr h) (by decide)
-- key=r:03f5f1fbeff8a50784aed356afd3db37 cc=ec act=resoluciones/2026/resolucion-mae-png-dir-2026-0012-rm-disponer-la-suspension words="jueves 19 de marzo de 2019"
theorem wd_6794b0e461a2d85d : ¬ ((0 < 2019 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2019 3) ∧ (byYears (2019-1) + start 2019 3 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2019 3 19 3).mpr h) (by decide)
-- key=r:df2425b1de693e91f664a5ff03e789e9 cc=lu act=acts/a/1939/1939-05-25-n3 words="vendredi, 30 juin 1930"
theorem wd_8935d1aad8737f1d : ¬ ((0 < 1930 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1930 6) ∧ (byYears (1930-1) + start 1930 6 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1930 6 30 4).mpr h) (by decide)
-- key=r:5508bbde1a78d302486ebe5979ea5526 cc=mx act=ley/2000/ley-de-proteccion-ambiental words="lunes 4 de febrero de 2000"
theorem wd_37438f3c79e4b582 : ¬ ((0 < 2000 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2000 2) ∧ (byYears (2000-1) + start 2000 2 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2000 2 4 0).mpr h) (by decide)
-- key=r:541d0865be7e6f40d6e09c5b954b7e5a cc=gb act=acts/uksi/2013/2841 words="Monday 23rd November 2013"
theorem wd_b29867f48ad8aba0 : ¬ ((0 < 2013 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2013 11) ∧ (byYears (2013-1) + start 2013 11 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 11 23 0).mpr h) (by decide)
-- key=r:e535102f8d63dd68228922d3215f1b7f cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_ff4195bed2a8bd6d : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:b30a09d1d66274e4a7189f886ff90ba4 cc=cr act=municipal/san-jose/2026/reforma-reglamento-registro-unico-municipal-del-canton-centr words="lunes 17 de julio del 2026"
theorem wd_5871f695c7747547 : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 7 17 0).mpr h) (by decide)
-- key=r:2fa20f27059cf9b171e7be8a3ededc1e cc=cr act=municipal/heredia/2026/reglamento-sobre-el-refrendo-interno-de-las-contrataciones-p words="lunes 01 Setiembre del 2026"
theorem wd_fdc30807a7f27c9b : ¬ ((0 < 2026 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2026 9) ∧ (byYears (2026-1) + start 2026 9 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 9 1 0).mpr h) (by decide)
-- key=r:7275c13aa3c724c8f98872053f296e6e cc=nl act=zbo/2024/42684 words="maandag 31 januari 2024"
theorem wd_944e36098318af91 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 31 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 1 31 0).mpr h) (by decide)
-- key=r:e2a09b1d80535533855376bd23478d37 cc=mx act=acts/reglamento/2019 words="lunes 21 de junio de 2019"
theorem wd_7fb00abbf05ba1cc : ¬ ((0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2019 6) ∧ (byYears (2019-1) + start 2019 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 6 21 0).mpr h) (by decide)
-- key=r:7e6acbed136482f687abe101ba9e718a cc=br act=acts/decreto/2021/9.561 words="31 de junho de 2014"
theorem cal_7fadc6c0587d2bf2 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:3e7d70ade47d4a42cf2b30d6122560f7 cc=cl act=acts/decreto-alcaldicio/2024/nunoa-1875-2024-09-12 words="jueves 5 de abril 2023"
theorem wd_29da6702f4a3b60b : ¬ ((0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2023 4) ∧ (byYears (2023-1) + start 2023 4 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 4 5 3).mpr h) (by decide)
-- key=r:405c059073df1fdd469a5091cd114a64 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_e62c27122cb94c29 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:01eb7f3b15b4c7c06023e4e049bd8ff5 cc=lu act=acts/a/1921/1921-06-06-n1 words="vendredi, 1er juillet 1920"
theorem wd_af4c01998ed81ad2 : ¬ ((0 < 1920 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1920 7) ∧ (byYears (1920-1) + start 1920 7 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1920 7 1 4).mpr h) (by decide)
-- key=r:f2985a7860d6d5f54abdc722acd70557 cc=us act=proclamations/proc-7219 words="Wednesday, August 8, 1999"
theorem wd_c5fea71cf2f4eca0 : ¬ ((0 < 1999 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1999 8) ∧ (byYears (1999-1) + start 1999 8 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1999 8 8 2).mpr h) (by decide)
-- key=r:f12f5b1baad80680511016b6721b32cb cc=mx act=ley-de-prevencion-y-asistencia-para-la-atencion-de-las-adicc words="domingo 17 de abril de 2001"
theorem wd_463082fac3442a10 : ¬ ((0 < 2001 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2001 4) ∧ (byYears (2001-1) + start 2001 4 + 17 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2001 4 17 6).mpr h) (by decide)
-- key=r:f9f2fb3743846b40478f058fdc94a42f cc=mx act=codigo/2020/codigo-urbano/encabezado words="martes 20 de diciembre de 2020"
theorem wd_aadfe276cf060346 : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 12 20 1).mpr h) (by decide)
-- key=r:ff7c3eb3e536d4c69d42fdb34b7c88b2 cc=lu act=acts/rc/1921/1921-10-14-n2 words="Samedi, 4 janvier 1922"
theorem wd_7dbd7ce01dfeccfd : ¬ ((0 < 1922 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1922 1) ∧ (byYears (1922-1) + start 1922 1 + 4 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1922 1 4 5).mpr h) (by decide)
-- key=r:70b98ad79cb1e0c37f6ae267927fc9b9 cc=lu act=acts/rc/1939/1939-03-31-n2 words="Lundi, 29 août 1939"
theorem wd_ebc4ee93230d5b11 : ¬ ((0 < 1939 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1939 8) ∧ (byYears (1939-1) + start 1939 8 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1939 8 29 0).mpr h) (by decide)
-- key=r:faf5ad0c95b215b8427b5e58404347d2 cc=it act=acts/gu/2022/22A06022 words="32 maggio 2021"
theorem cal_5706e5f091b3b6ee : ¬ (0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2021 5) :=
  fun h => absurd ((calendar 2021 5 32).mpr h) (by decide)
-- key=r:4b863c6005df75dfd8d754d6dc78241c cc=be act=besl/minister/2014/12-09-1024813/text words="31 juni 2014"
theorem cal_cda1bbd6c9f7984b : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:d9388a653347606efb7771953c742c5e cc=lu act=acts/rc/1907/1907-12-14-n1 words="mercredi, 21 février 1909"
theorem wd_64e528b490ecd728 : ¬ ((0 < 1909 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1909 2) ∧ (byYears (1909-1) + start 1909 2 + 21 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1909 2 21 2).mpr h) (by decide)
-- key=r:fe431062264af4ee46e8a7bab64d84ea cc=nl act=acts/regeling/undated/regeling-2026-CVDR447484 words="donderdag 20 november 2015"
theorem wd_08ecb582e48574c6 : ¬ ((0 < 2015 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2015 11) ∧ (byYears (2015-1) + start 2015 11 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2015 11 20 3).mpr h) (by decide)
-- key=r:be05cb850efd94802f1ed8a76c3021ca cc=pa act=constituciones/1983/0001-constitucion-politica-republica-panama-1972-reformada words="viernes, 20 de mayo de 1903"
theorem wd_fa58fd2d6429af0d : ¬ ((0 < 1903 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1903 5) ∧ (byYears (1903-1) + start 1903 5 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1903 5 20 4).mpr h) (by decide)
-- key=r:3a348ed026f1ff542249e214f99b283d cc=pe act=ordenanza-regional-07-2011-grp-crp words="jueves 05 de abril del 2011"
theorem wd_d6d35928be283fa6 : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2011 4 5 3).mpr h) (by decide)
-- key=r:48f6ed7ded29cfdcd5a92171c37580e7 cc=pk act=acts/act/2013/2013-0bf54f5c words="TUESDAY, 29TH JANUARY, 2018"
theorem wd_c0826d155d214a0a : ¬ ((0 < 2018 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2018 1) ∧ (byYears (2018-1) + start 2018 1 + 29 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2018 1 29 1).mpr h) (by decide)
-- key=r:fc27407d5164f7f7ed76f50a908fb31a cc=tt act=acts/order/1997/27 words="Sunday, 9th February, 1996"
theorem wd_59e9f8d7c8f2dd6c : ¬ ((0 < 1996 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 1996 2) ∧ (byYears (1996-1) + start 1996 2 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1996 2 9 6).mpr h) (by decide)
-- key=r:6d5859ed3c3a4bc2aefc4e0afddfa4ec cc=be act=besl/minister/2014/12-09-1024813/text words="31 juni 2014"
theorem cal_805cdd5a4e7cb3f5 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:f2e86e2040877983f89ee90416c2e926 cc=cr act=municipal/puerto-jimenez/2025/reglamento-de-eleccion-organizacion-y-funcionamiento-del-com words="martes 01 de octubre de 2025"
theorem wd_e03f0a07434c6c66 : ¬ ((0 < 2025 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2025 10) ∧ (byYears (2025-1) + start 2025 10 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 10 1 1).mpr h) (by decide)
-- key=r:5ee30dd9922132c4f167c67da9d1f1f6 cc=cl act=acts/decreto/2018/san-antonio-7379-2018-12-04 words="martes 2 de febrero del 2018"
theorem wd_e44f6b19dd154d97 : ¬ ((0 < 2018 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2018 2) ∧ (byYears (2018-1) + start 2018 2 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2018 2 2 1).mpr h) (by decide)
-- key=r:f24a156eb31860672c2ed9e0ed059ffa cc=pe act=ordenanza-regional/2010/001 words="viernes 29 de enero del 2009"
theorem wd_f960945d4b01d814 : ¬ ((0 < 2009 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 1) ∧ (byYears (2009-1) + start 2009 1 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2009 1 29 4).mpr h) (by decide)
-- key=r:9a6cc7f4d58975c34f25cff0ca617cb5 cc=nl act=ministeriele-regeling/2024/1057 words="29 februari 2029"
theorem cal_23c5e943fa96e55d : ¬ (0 < 2029 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2029 2) :=
  fun h => absurd ((calendar 2029 2 29).mpr h) (by decide)
-- key=r:746409f20f6a82e53b6e02cc040e10e6 cc=cr act=municipal/turrialba/2017/reglamento-para-la-operacion-y-administracion-de-los-acueduc words="jueves 05 de mayo del 2017"
theorem wd_c4528940427a7d7d : ¬ ((0 < 2017 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2017 5) ∧ (byYears (2017-1) + start 2017 5 + 5 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 5 5 3).mpr h) (by decide)
-- key=r:d35d6daed18020d73b6a262509948395 cc=ar act=ordenanza/2025/4332 words="viernes 16 de Agosto de 2025"
theorem wd_5d70b4ebc0e60c44 : ¬ ((0 < 2025 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2025 8) ∧ (byYears (2025-1) + start 2025 8 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 8 16 4).mpr h) (by decide)
-- key=r:d1f83fa0b96d8c8e3912836812a89aa4 cc=lr act=regulations/2016/amended-regulation-concerning-banking-hours-2016 words="MONDAY, MARCH 23, 2016"
theorem wd_eaa26eee1d091a68 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 23 0).mpr h) (by decide)
-- key=r:edbca55301e137465cb27d4973fd0609 cc=be act=arrete/mobilite-transports/2011/2011014030 words="00 février 2011"
theorem cal_1e2c9f03d83998a2 : ¬ (0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2011 2) :=
  fun h => absurd ((calendar 2011 2 0).mpr h) (by decide)
-- key=r:5d69640dc1acc3a9930d17e92509a8f0 cc=br act=federal/decretos-leis/1946/decreto-lei-8546-de-1946 words="32 de dezembro de 1937"
theorem cal_0e196081e410fe25 : ¬ (0 < 1937 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1937 12) :=
  fun h => absurd ((calendar 1937 12 32).mpr h) (by decide)
-- key=r:c0536cc062f85804bc4173b3576e38b4 cc=be act=besl/minister/2016/01-22-1026675/text words="31 juni 2014"
theorem cal_37dc3a89b7ccba5e : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:a270c2f7a74dd453e542a5f942c7147d cc=pa act=leyes/1995/0037-aprueba-convenio-integracion-cinematografica-iberoamericana words="viernes 14 de julio de 1985"
theorem wd_c6f604af72423bc5 : ¬ ((0 < 1985 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 1985 7) ∧ (byYears (1985-1) + start 1985 7 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1985 7 14 4).mpr h) (by decide)
-- key=r:ef502e3e4941d9b4d352597b71363ab9 cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_27ebd8cbd2a58930 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:2e9c69417a74c99bb3ddbd4d5b62342a cc=ec act=resoluciones/1998/resolucion-no-3-inda-reglamento-del-instituto-nacional-de words="Jueves 21 de Mayo de 1993"
theorem wd_f1f0908a085f5e19 : ¬ ((0 < 1993 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 1993 5) ∧ (byYears (1993-1) + start 1993 5 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1993 5 21 3).mpr h) (by decide)
-- key=r:0cd8f68aeaa59b89fbb2419b7d9393bf cc=pa act=leyes/2008/0045-aprueba-acuerdo-servicios-aereos-entre-gobierno words="miércoles 16 de julio de 2006"
theorem wd_c396e404d97a86d3 : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 16 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 7 16 2).mpr h) (by decide)
-- key=r:0b33af5f0a88f58c8b3113881ff1d54b cc=mx act=ley/1992/ley-del-instituto-de-capacitacion-para-el-trabajo words="martes 8 de julio de 1992"
theorem wd_0dfeb9ec068cee02 : ¬ ((0 < 1992 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1992 7) ∧ (byYears (1992-1) + start 1992 7 + 8 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1992 7 8 1).mpr h) (by decide)
-- key=r:36390a311c4b5a15692893204ae6c840 cc=mx act=acts/reglamento/2020/8907 words="JUEVES 27 DE MARZO DE 2020"
theorem wd_e836c9f52b4142e7 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 27 3).mpr h) (by decide)
-- key=r:e2b25cc27262f965378716317e49a848 cc=mx act=ley-de-seguridad-escolar-integral words="viernes 27 de abril de 2022"
theorem wd_9efc864e114ebc9b : ¬ ((0 < 2022 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2022 4) ∧ (byYears (2022-1) + start 2022 4 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 4 27 4).mpr h) (by decide)
-- key=r:179fdeaacf8aa600b73274f0deb9c31d cc=pa act=leyes/1973/0043-le-da-uso-asociacion-teatro-circulo words="Miércoles 11 de Julio de 1975"
theorem wd_95d1c7c68dcefd1b : ¬ ((0 < 1975 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 1975 7) ∧ (byYears (1975-1) + start 1975 7 + 11 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1975 7 11 2).mpr h) (by decide)
-- key=r:08a2167b6ac3323d5d6f73b393ca086e cc=ec act=resoluciones/2017/resolucion-no-42-modifica-la-resolucion-no-99-instructivo-de words="Miércoles 24 de marzo de 2017"
theorem wd_80118d3ab331fdf1 : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 24 2).mpr h) (by decide)
-- key=r:4ca68367bdbfa45b18e2316fa1c5b034 cc=mx act=acts/reglamento/2001/AGU-reglamento-interno-del-organismo-operador-de-servicios-de-22001 words="viernes 20 de agosto de 2001"
theorem wd_a6cfa3b18a167c51 : ¬ ((0 < 2001 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2001 8) ∧ (byYears (2001-1) + start 2001 8 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2001 8 20 4).mpr h) (by decide)
-- key=r:5b9df24e6af6522a56f89a2edace2f9a cc=pa act=textos-unicos/2003/0001-ordenado-asamblea-legislativa-comprende-ley-n words="sábado 12 de febrero de 2003"
theorem wd_7e5ebcb013e7cd8d : ¬ ((0 < 2003 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2003 2) ∧ (byYears (2003-1) + start 2003 2 + 12 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2003 2 12 5).mpr h) (by decide)
-- key=r:8142618519f8910396d3e4b84a977dc4 cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_acb83506113ddc6d : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:ab1f1c57e460856f0362a7fa3ebd746a cc=ec act=resoluciones/2017/resolucion-no-40-actualiza-los-requisitos-fitosanitarios words="Miércoles 24 de marzo de 2017"
theorem wd_b49274e4c8289b0a : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 24 2).mpr h) (by decide)
-- key=r:a72035490b124079a709d5477524a3af cc=mx act=acts/reglamento/2002 words="domingo 3 de mayo de 2002"
theorem wd_868e8d77a0b95e5c : ¬ ((0 < 2002 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2002 5) ∧ (byYears (2002-1) + start 2002 5 + 3 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2002 5 3 6).mpr h) (by decide)
-- key=r:690303cbaf92c257b82c2c6ab9e3b6ce cc=cr act=municipal/san-ramon/2014/reforma-reglamento-general-para-licencias-municipales-en-tel words="lunes 14 de enero del 2014"
theorem wd_49f4a29473821c67 : ¬ ((0 < 2014 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2014 1) ∧ (byYears (2014-1) + start 2014 1 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2014 1 14 0).mpr h) (by decide)
-- key=r:3a5dd491df28356af4923b8793d52e9a cc=cr act=municipal/santa-cruz/2023/plan-de-condonacion-de-conformidad-con-los-parametros-dispue words="jueves 13 de octubre de 2023"
theorem wd_752be171cc8a5d61 : ¬ ((0 < 2023 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2023 10) ∧ (byYears (2023-1) + start 2023 10 + 13 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2023 10 13 3).mpr h) (by decide)
-- key=r:30889f3abfb4eeffb4fc2d7c4668a2c6 cc=cr act=municipal/santo-domingo/2014/reglamento-interno-de-organizacion-y-funcionamiento-de-la-co words="Domingo, 9 de marzo del 2015"
theorem wd_501f02b70800b33d : ¬ ((0 < 2015 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2015 3) ∧ (byYears (2015-1) + start 2015 3 + 9 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2015 3 9 6).mpr h) (by decide)
-- key=r:6964917d389bc6b7a81827cf05256c8b cc=pa act=leyes/1998/0096-aprueba-protocolo-1992-enmienda-convenio-internacional words="lunes 4 de enero de 1998"
theorem wd_a01472b6900f49cb : ¬ ((0 < 1998 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1998 1) ∧ (byYears (1998-1) + start 1998 1 + 4 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1998 1 4 0).mpr h) (by decide)
-- key=r:d4d92cff514053ea170368204d222019 cc=lu act=acts/rc/1887/1887-09-04-n4 words="31 juin 1887"
theorem cal_1266117252ebcf21 : ¬ (0 < 1887 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1887 6) :=
  fun h => absurd ((calendar 1887 6 31).mpr h) (by decide)
-- key=r:886b3dd978b35f7c6b870eaadbf2a1e2 cc=pa act=leyes/2008/0047-aprueba-todas-partes-convenio-cooperacion-cientifica words="miércoles 18 de julio de 2008"
theorem wd_e6437c098b6d9f69 : ¬ ((0 < 2008 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2008 7) ∧ (byYears (2008-1) + start 2008 7 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2008 7 18 2).mpr h) (by decide)
-- key=r:acb1952f4dee265701def4805411a04d cc=mx act=codigo-de-disciplina-del-cuerpo-de-bomberos-del-municipio-de words="viernes 18 de Junio del 2006"
theorem wd_f23fbd1c04790e14 : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 18 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2006 6 18 4).mpr h) (by decide)
-- key=r:5f719074eba9f1a510014b3c540969d3 cc=mx act=acts/reglamento/2009 words="jueves 11 de julio de 2009"
theorem wd_bfa283f8ecfd1e4d : ¬ ((0 < 2009 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2009 7) ∧ (byYears (2009-1) + start 2009 7 + 11 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2009 7 11 3).mpr h) (by decide)
-- key=r:9ec4ef687a28deabd0071f60f3458f77 cc=de act=laender/baden-wuerttemberg/gvbl/2022/041 words="Freitag, 29. Dezember 2022"
theorem wd_4c6225c014876f27 : ¬ ((0 < 2022 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2022 12) ∧ (byYears (2022-1) + start 2022 12 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 12 29 4).mpr h) (by decide)
-- key=r:fa4078388d1578e95377bfa4777ebdd1 cc=md act=law/2015/152 words="29 februarie 1998"
theorem cal_58772bc767b17b2c : ¬ (0 < 1998 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1998 2) :=
  fun h => absurd ((calendar 1998 2 29).mpr h) (by decide)
-- key=r:d0c43e51c05c8ab3dc0ee5206383f0ed cc=cr act=municipal/turrialba/2019/reglamento-para-el-control-de-activos-fijos words="viernes 10 de enero del 2019"
theorem wd_6091738cb9c4938f : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 1 10 4).mpr h) (by decide)
-- key=r:6cf01132c2b193256b5155e13c28c4e2 cc=br act=acts/lei-ordinaria/2014/4111 words="32 de dezembro de 2014"
theorem cal_d61c6ad222ea2de6 : ¬ (0 < 2014 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 2014 12) :=
  fun h => absurd ((calendar 2014 12 32).mpr h) (by decide)
-- key=r:d10b72e0b1b18191f8d427a8f3a0c081 cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_c6fe28190204def1 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:789ad50f6916a09b8689f381dd1d4e3a cc=tt act=acts/order/2012/26 words="Sunday 20th February,\n2012"
theorem wd_1b4472be9fcbe6fe : ¬ ((0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2012 2) ∧ (byYears (2012-1) + start 2012 2 + 20 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2012 2 20 6).mpr h) (by decide)
-- key=r:7193169d30afe530b3ab687dd4d18036 cc=id act=acts/kep-dprd/2014/34 words="Selasa, 22 Oktober 2014"
theorem wd_b5a01a1be3646281 : ¬ ((0 < 2014 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2014 10) ∧ (byYears (2014-1) + start 2014 10 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 10 22 1).mpr h) (by decide)
end FY.D00
