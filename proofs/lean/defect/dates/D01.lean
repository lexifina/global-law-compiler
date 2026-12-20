-- proof-id: pf-8b831bd403dd
import Week
-- formal-yield 17 Dec 2026: defect theorems for confirmed errors found first by scripts (proved_by, never found_by).
-- Each states that the printed date words cannot be right, and follows from the proved general theorem `weekday` or `calendar`.
namespace FY.D01
-- key=r:9539dc5a795e008c8267e82df65520d0 cc=cr act=municipal/leon-cortes/2003/la-municipalidad-de-leon-cortes-aprueba-y-aplica-el-manual-d words="martes 23 de marzo 2003"
theorem wd_64f7b8d21b682b3d : ¬ ((0 < 2003 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2003 3) ∧ (byYears (2003-1) + start 2003 3 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 3 23 1).mpr h) (by decide)
-- key=r:eae621e9ebb8940e5469857dbb6f5bbd cc=pt act=legislacao/portaria/1969/23xxx/23838 words="0 de Janeiro de 1969"
theorem cal_6856971078f8a88f : ¬ (0 < 1969 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 1969 1) :=
  fun h => absurd ((calendar 1969 1 0).mpr h) (by decide)
-- key=r:42c843aa0b4eef136421f12dba1f045a cc=cr act=municipal/talamanca/2015/adhesion-de-la-municipalidad-de-talamanca-al-manual-de-valor words="viernes 11 de febrero del 2015"
theorem wd_bd1efc4ca2adb94c : ¬ ((0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2015 2) ∧ (byYears (2015-1) + start 2015 2 + 11 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 2 11 4).mpr h) (by decide)
-- key=r:35ef9b2f14a755d7d5965954b74a5753 cc=fr act=2024/05/decision-2024-40-565712 words="31 avril 2023"
theorem cal_867d075c1c9e5065 : ¬ (0 < 2023 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 4) :=
  fun h => absurd ((calendar 2023 4 31).mpr h) (by decide)
-- key=r:c9cb5c962abb1a58ad94c8283a0ee81f cc=ar act=ordenanza/2025/159 words="martes 2 de Julio de 2025"
theorem wd_01f1a8b24c693dbb : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 7 2 1).mpr h) (by decide)
-- key=r:247a56aed9964874179def93ca33a3f5 cc=pe act=acts/decreto-de-alcaldia/2014/decreto-de-alcaldia-036-2014-mph-a words="jueves 06 de septiembre de 2014"
theorem wd_86732ed4b39ddbd4 : ¬ ((0 < 2014 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2014 9) ∧ (byYears (2014-1) + start 2014 9 + 6 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 9 6 3).mpr h) (by decide)
-- key=r:76b4fd57762044485e467b35b0f4712a cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_7d75e4b57654d715 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:a30ece6e360a7db1f704cd690be76c2e cc=cr act=municipal/turrialba/2020/politicas-para-el-uso-del-salon-de-sesiones-y-equipo-mobilia words="viernes 03 de marzo del 2020"
theorem wd_1947e0ddbdf37c1b : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 3 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 3 3 4).mpr h) (by decide)
-- key=r:75a6b1d2c7966438cd9fcbe70ebd6fd0 cc=pe act=acts/acuerdo-de-concejo/2010/acuerdo-de-concejo-0021-2010-mpch-a words="miércoles 03 de junio del 2010"
theorem wd_a50298808afc72b1 : ¬ ((0 < 2010 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2010 6) ∧ (byYears (2010-1) + start 2010 6 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 6 3 2).mpr h) (by decide)
-- key=r:61a5a492bf9d77dfb230e877bd9fa4c7 cc=cr act=municipal/limon/2023/reglamento-para-el-uso-de-vehiculos-de-la-municipalidad-de-l words="miércoles 18 de mayo del 2023"
theorem wd_6bb76ff2d4615c01 : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2023 5 18 2).mpr h) (by decide)
-- key=r:b1ca6c546b0163151eee3ac4ffa592bf cc=mx act=acts/reglamento/2007 words="miércoles 14 de mayo de 2007"
theorem wd_1ccb898ad2af205b : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2007 5 14 2).mpr h) (by decide)
-- key=r:aa152eaf923ae49c11d908e1647be013 cc=cu act=decretos-leyes/1994/153-regulaciones-de-la-sanidad-vegetal words="LUNES 12 DE OCTUBRE DE 1996"
theorem wd_d7e8227728708cad : ¬ ((0 < 1996 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1996 10) ∧ (byYears (1996-1) + start 1996 10 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1996 10 12 0).mpr h) (by decide)
-- key=r:ec2e19a20d5c3e0a9ac693928db64a3d cc=cr act=tratados/2007/tratado-de-libre-comercio-republica-dominicana words="sábado 07 de octubre de 2005"
theorem wd_ca3fbbed35707c57 : ¬ ((0 < 2005 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2005 10) ∧ (byYears (2005-1) + start 2005 10 + 7 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2005 10 7 5).mpr h) (by decide)
-- key=r:a5e35e8795f30a77f246f841bcd55e6f cc=mx act=ley/2001/ley-que-regula-la-venta-distribucion-y-consumo-de-bebidas-al words="jueves 21 de diciembre de 2001"
theorem wd_b216c41a52dce183 : ¬ ((0 < 2001 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2001 12) ∧ (byYears (2001-1) + start 2001 12 + 21 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2001 12 21 3).mpr h) (by decide)
-- key=r:5c25c2df7512a4ed627e182e32591827 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_c5b147d31bbd2af6 : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:e1d8bec55319acba108447b171eb2249 cc=br act=acts/decreto/2019/8.077 words="31 de junho de 2014"
theorem cal_383e48670995e9de : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:e2765a179a07e8c5b054ce5a846b8258 cc=mx act=ley/2004/ley-para-el-fomento-y-desarrollo-artesanal words="miércoles 7 de Octubre de 2004"
theorem wd_240a7cc235ee767a : ¬ ((0 < 2004 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2004 10) ∧ (byYears (2004-1) + start 2004 10 + 7 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2004 10 7 2).mpr h) (by decide)
-- key=r:5a32f5463d0159bbaf463f0caf47a980 cc=in act=central/gazette/1958/08/16/e.1958.647 words="32nd July 1958"
theorem cal_88b7af6a1ff3425e : ¬ (0 < 1958 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 32 ∧ 32 ≤ lengthOf 1958 7) :=
  fun h => absurd ((calendar 1958 7 32).mpr h) (by decide)
-- key=r:256695752a9ead3295144ecda2c7f463 cc=be act=besl/minister/2015/06-17-1025521/text words="31 juni 2014"
theorem cal_bc56651289f7fce2 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:d422400f54d43b8f108f52422c4031bd cc=be act=besl/minister/2009/11-30-1018760/text words="31 november 2003"
theorem cal_0ec051da56d5a2f5 : ¬ (0 < 2003 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 11) :=
  fun h => absurd ((calendar 2003 11 31).mpr h) (by decide)
-- key=r:81f0533d042ee153a662fd96ef14386f cc=cr act=municipal/san-jose/2020/lineamientos-para-el-analisis-de-denuncias-de-presuntos-hech words="lunes 11 de enero del 2009"
theorem wd_a0d3609ee89277ab : ¬ ((0 < 2009 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2009 1) ∧ (byYears (2009-1) + start 2009 1 + 11 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 1 11 0).mpr h) (by decide)
-- key=r:44b19dd7209e262e270debf700db2b75 cc=mx act=acts/reglamento/2024/15686 words="VIERNES 01 DE OCTUBRE DE 2024"
theorem wd_18693a404e796cea : ¬ ((0 < 2024 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2024 10) ∧ (byYears (2024-1) + start 2024 10 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 10 1 4).mpr h) (by decide)
-- key=r:2387e2351929e108768fba75e4f702a6 cc=mx act=acts/reglamento/2004 words="viernes 29 de diciembre de 2004"
theorem wd_f45026c7d2ab01a2 : ¬ ((0 < 2004 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2004 12) ∧ (byYears (2004-1) + start 2004 12 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2004 12 29 4).mpr h) (by decide)
-- key=r:b65528777886cfae80513ab73be10adb cc=br act=acts/decreto/2025/539 words="Sábado, 01 de Setembro de 2025"
theorem wd_9994a9940346d7fa : ¬ ((0 < 2025 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2025 9) ∧ (byYears (2025-1) + start 2025 9 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2025 9 1 5).mpr h) (by decide)
-- key=r:19b728933b5f3f9401823414bcf5788d cc=mx act=ley/2007/ley-de-cultura-fisica-y-deporte words="lunes 30 de enero de 2007"
theorem wd_b883e4e03c225da4 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 1 30 0).mpr h) (by decide)
-- key=r:67a43635f62cee3bb40150d9509d0338 cc=cr act=municipal/santa-barbara/2018/reglamento-para-el-tramite-ante-la-auditoria-interna-de-la-m words="jueves 19 de noviembre del 2018"
theorem wd_ccec250da097b913 : ¬ ((0 < 2018 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2018 11) ∧ (byYears (2018-1) + start 2018 11 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 11 19 3).mpr h) (by decide)
-- key=r:7669fd9540cf546fb5b86253c4bdf5f7 cc=ec act=acts/ordenanza/2023/reforma-estacionamiento-rotativo-serotac words="miércoles 09 de mayo del 2020"
theorem wd_29b169064355d164 : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 9 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2020 5 9 2).mpr h) (by decide)
-- key=r:5858be4e88f41ae319b2ca076e8b6d85 cc=lu act=acts/rc/1885/1885-05-28-n1 words="samedi,\n25 janvier 1886"
theorem wd_eecc4ad0ed77cc02 : ¬ ((0 < 1886 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1886 1) ∧ (byYears (1886-1) + start 1886 1 + 25 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1886 1 25 5).mpr h) (by decide)
-- key=r:ca12e6ffd4d188219d88fb5e10dfc885 cc=lu act=acts/a/1901/1901-04-16-n1 words="mardi, 23 avril 1904"
theorem wd_86e3267285a37ce2 : ¬ ((0 < 1904 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1904 4) ∧ (byYears (1904-1) + start 1904 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1904 4 23 1).mpr h) (by decide)
-- key=r:675134dc3910a88ff2f3cf8be9f0dbb6 cc=mx act=acts/reglamento/2009 words="domingo 31 de marzo de 2009"
theorem wd_e90a1fd9c7adb0a8 : ¬ ((0 < 2009 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 3) ∧ (byYears (2009-1) + start 2009 3 + 31 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2009 3 31 6).mpr h) (by decide)
-- key=r:9b57008dd2fb76e427d1ebf3ab72d69e cc=us act=1997/97-30948 words="Friday, September 25, 1997"
theorem wd_3a02f3b07d76c109 : ¬ ((0 < 1997 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 1997 9) ∧ (byYears (1997-1) + start 1997 9 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1997 9 25 4).mpr h) (by decide)
-- key=r:c28ac08f00b3480ec6b9a06fda47968a cc=ar act=dnu-320-2020 words="31 de abril de 2021"
theorem cal_b701a8766f6c4ace : ¬ (0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 4) :=
  fun h => absurd ((calendar 2021 4 31).mpr h) (by decide)
-- key=r:9ad99a7cc9cc5e949e092e99b5aac10a cc=pe act=acts/acuerdo-de-concejo/2025/acuerdo-de-concejo-104-2025-mph-cm words="viernes 13 de mayo de 2025"
theorem wd_caa5ef52e46096c0 : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 13 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 5 13 4).mpr h) (by decide)
-- key=r:17caf98689031c91a62ff1de41a60eac cc=be act=besl/vlaamse-regering/2010/09-24-1019700/text words="31 juni 1990"
theorem cal_3deeb09e82a1e08a : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=r:8b4f9f76de6bd1cdca8f2651d63b9fb6 cc=ar act=acts/ordenanza/2001/5528 words="VIERNES 16 DE DICIEMBRE DE 2000"
theorem wd_a8c96370158f69f7 : ¬ ((0 < 2000 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2000 12) ∧ (byYears (2000-1) + start 2000 12 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2000 12 16 4).mpr h) (by decide)
-- key=r:f2ba5a4d874dd699bf425d84b5a95b7a cc=ar act=ordenanza/2024/10056 words="domingo 25 de marzo de 2024"
theorem wd_92434a1ef344c73b : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 25 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2024 3 25 6).mpr h) (by decide)
-- key=r:f1fb93958d8c079e5043edb88c1522b4 cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_6c9d6b1ffd0368fc : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:30d58b6ebb2c6e123abd3ef24bf122a3 cc=pe act=acts/acuerdo-de-concejo/2025/acuerdo-de-concejo-269-2025-mph-cm words="lunes 05 de diciembre del\n2026"
theorem wd_b3b9972c934ad10d : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 12 5 0).mpr h) (by decide)
-- key=r:217b031b4acafb93b931c585573c9164 cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_20d07ec0b538c9f2 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:5da534cbff0b25cce6a3c80da4be79ac cc=mx act=acts/reglamento/2020/9467 words="MARTES 28 DE OCTUBRE DE 2020"
theorem wd_104410936456775a : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 28 1).mpr h) (by decide)
-- key=r:18d8f10563b4ab51132690911f9bd99f cc=lu act=acts/rc/1921/1921-01-29-n1 words="Vendredi, 26 mars 1921"
theorem wd_aa3ef231917feb77 : ¬ ((0 < 1921 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1921 3) ∧ (byYears (1921-1) + start 1921 3 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1921 3 26 4).mpr h) (by decide)
-- key=r:52add257cc3c9d1df309877430e573f4 cc=cr act=municipal/santo-domingo-de-heredia/2021/reglamento-interno-para-uso-de-tarjetas-y-marchamo words="Domingo, 04 de noviembre 2021"
theorem wd_70308d8849bb88bf : ¬ ((0 < 2021 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2021 11) ∧ (byYears (2021-1) + start 2021 11 + 4 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2021 11 4 6).mpr h) (by decide)
-- key=r:cc3a41740026ec460f23974ff97e4a13 cc=us act=2006/06-2007 words="Thursday, December 20, 2005"
theorem wd_1e6e12f75c2a5ba1 : ¬ ((0 < 2005 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2005 12) ∧ (byYears (2005-1) + start 2005 12 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2005 12 20 3).mpr h) (by decide)
-- key=r:1fa4c39479e18da5d23cf441cc36854b cc=ec act=leyes/2022/ley-organica-de-carrera-sanitaria words="Jueves 19 de septiembre de 2022"
theorem wd_70c813aa830bda61 : ¬ ((0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2022 9) ∧ (byYears (2022-1) + start 2022 9 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 9 19 3).mpr h) (by decide)
-- key=r:a8c7ac7d04d019f991c3a563f90edc0b cc=ec act=resoluciones/2017/resolucion-no-40-actualiza-los-requisitos-fitosanitarios words="Miércoles 24 de marzo de 2017"
theorem wd_a929a6caac58fe08 : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 24 2).mpr h) (by decide)
-- key=r:20253f5b773267150cf942b5bb5291a5 cc=pe act=acts/acuerdo-de-concejo/2022/acuerdo-de-concejo-83-2022-mph-acm words="jueves 12 de agosto de 2022"
theorem wd_2aa8e8d6f730a66f : ¬ ((0 < 2022 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2022 8) ∧ (byYears (2022-1) + start 2022 8 + 12 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2022 8 12 3).mpr h) (by decide)
-- key=r:ef02b0b41c96427eea711b78e1337608 cc=fr act=acts/arrete/2026/2026-12-02-pm2026-236 words="dimanche 14 décembre 2026"
theorem wd_e96f0a897304276b : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 14 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2026 12 14 6).mpr h) (by decide)
-- key=r:398c58c472373c34aa6975f071b77b5f cc=be act=arrete/brussels-capital/2015/2015031436 words="00 juillet 2015"
theorem cal_39fdaca108401565 : ¬ (0 < 2015 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 0 ∧ 0 ≤ lengthOf 2015 7) :=
  fun h => absurd ((calendar 2015 7 0).mpr h) (by decide)
-- key=r:ac49b49943dae4fed4c07f2c075ebddc cc=zw act=subsidiary/2022/132-collective-bargaining-agreement-ferro-alloy-industry-in-zimb words="31ST OF JUNE, 2022"
theorem cal_a945a955d7b98200 : ¬ (0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 6) :=
  fun h => absurd ((calendar 2022 6 31).mpr h) (by decide)
-- key=r:19f3dd5ccc08eff22330d06db9b83d16 cc=pa act=constituciones/1983/0001-constitucion-politica-republica-panama-1972-reformada words="viernes, 26 de mayo de 1983"
theorem wd_a59d0dabc353e748 : ¬ ((0 < 1983 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1983 5) ∧ (byYears (1983-1) + start 1983 5 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1983 5 26 4).mpr h) (by decide)
-- key=r:29da6d61b7e23a7a4d136109e6f846b5 cc=ec act=acuerdos/2016/acuerdo-no-146-procedimientos-para-la-gestion-integral-y words="Martes 5 de enero de 2015"
theorem wd_b66daa49accbb0f9 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 5 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 1 5 1).mpr h) (by decide)
-- key=r:70e7ae44cb3aeb9e806f39e588013d0d cc=cl act=acts/decreto-alcaldicio/2024/maipu-5664-2024-09-10 words="lunes 19 de enero de 2024"
theorem wd_32dbcb3b646fc15f : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 19 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 1 19 0).mpr h) (by decide)
-- key=r:3624befcb00a2c605126e28feda42935 cc=be act=besl/minister/2015/06-17-1025521/text words="31 juni 2014"
theorem cal_2be05b68eb8cf3f5 : ¬ (0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2014 6) :=
  fun h => absurd ((calendar 2014 6 31).mpr h) (by decide)
-- key=r:eeff9629d18ef9ed2730bc5f9a408862 cc=fr act=acts/deliberation/2025/deliberation-2025-ct-25-4314 words="mardi 19 mars 2025"
theorem wd_6976a14694073657 : ¬ ((0 < 2025 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2025 3) ∧ (byYears (2025-1) + start 2025 3 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 3 19 1).mpr h) (by decide)
-- key=r:4cb4a899f1f2fc03700ab397929877a3 cc=br act=acts/decreto/2014/7.541 words="31 setembro de 2009"
theorem cal_34ae6b7323bf014c : ¬ (0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 9) :=
  fun h => absurd ((calendar 2009 9 31).mpr h) (by decide)
-- key=r:e9399dca580e91792e507c3269b02496 cc=pe act=ordenanza-regional/2016/011 words="martes 27 de diciembre del 2015"
theorem wd_a6151562d6322e56 : ¬ ((0 < 2015 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2015 12) ∧ (byYears (2015-1) + start 2015 12 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 12 27 1).mpr h) (by decide)
-- key=r:0a72475bc56e4b4b18b856d218126a27 cc=cr act=municipal/esparza/2020/adhesion-de-la-municipalidad-de-esparza-al-manual-de-valores words="jueves 20 de julio del 2020"
theorem wd_9926b0b4759543ce : ¬ ((0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2020 7) ∧ (byYears (2020-1) + start 2020 7 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 7 20 3).mpr h) (by decide)
-- key=r:461e81255789c4a27c1fd9e1298f6565 cc=us act=2014/2014-06244 words="Tuesday, December 23, 2013"
theorem wd_f00a8373e7cb1406 : ¬ ((0 < 2013 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2013 12) ∧ (byYears (2013-1) + start 2013 12 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 12 23 1).mpr h) (by decide)
-- key=r:818e069b4103283f3827958d6d968684 cc=pe act=acts/decreto-de-alcaldia/2018/decreto-de-alcaldia-019-2018-mss words="Miércoles 14 de noviembre de 2048"
theorem wd_24a15cdaa4064edd : ¬ ((0 < 2048 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2048 11) ∧ (byYears (2048-1) + start 2048 11 + 14 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2048 11 14 2).mpr h) (by decide)
-- key=r:9696888a6a5968f787bb481445f4caad cc=fr act=acts/deliberation/2015/2441-15 words="vendredi 19 juillet 2015"
theorem wd_dc615aa246c8b2e7 : ¬ ((0 < 2015 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2015 7) ∧ (byYears (2015-1) + start 2015 7 + 19 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 7 19 4).mpr h) (by decide)
-- key=b86e996fb82ed5a64b1e8236c0cd cc=fr act=2017/12/arrete-2017-11-28-162167 words="jeudi 8 février 2017"
theorem wd_443ce991fc833bb9 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 8 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2017 2 8 3).mpr h) (by decide)
-- key=0dfacf0bb6773be3cb6f121b03aa cc=fr act=2021/12/decret-2021-1931-792809 words="mercredi 28 septembre 2021"
theorem wd_f31e5d366397a52c : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 28 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 9 28 2).mpr h) (by decide)
-- key=11295365b61ead98e6cba4f386e9 cc=ro act=hg/2005/448 words="31 aprilie 2006"
theorem cal_1746c8954426b225 : ¬ (0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 4) :=
  fun h => absurd ((calendar 2006 4 31).mpr h) (by decide)
-- key=398a0caaf8c12e4365228fe04f9f cc=bj act=decrets/2007/2007-245-chargeant-monsieur-albert-agossou-ministre words="lundi 06 mars 2007"
theorem wd_eb114387803b6e77 : ¬ ((0 < 2007 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2007 3) ∧ (byYears (2007-1) + start 2007 3 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 3 6 0).mpr h) (by decide)
-- key=353973b7a86be3bbc3a994ad061a cc=dj act=decisions/2004/2004-0460-pr-menesup-periodes-des-vacances-interruptives-des-cours-po words="vendredi 8 mars 2005"
theorem wd_c86740d140c00c0e : ¬ ((0 < 2005 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2005 3) ∧ (byYears (2005-1) + start 2005 3 + 8 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 3 8 4).mpr h) (by decide)
-- key=a85a94b33bf41f1f4af948ff3045 cc=ga act=decrets/1975/04/41-menrs-sg-de-2d-ex-du-04-03-1975-portant-modification-du words="vendredi 4 juin 1975"
theorem wd_27ba40573dfbcd9a : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1975 6 4 4).mpr h) (by decide)
-- key=c8a988284098458467627d8a6a97 cc=br act=acts/decreto/2018/527 words="31 DE JUNHO DE 2018"
theorem cal_fe3a0b6c18b828eb : ¬ (0 < 2018 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 6) :=
  fun h => absurd ((calendar 2018 6 31).mpr h) (by decide)
-- key=bce5349909f47cdb07dcdf4107e9 cc=mg act=arretes/2013/2264-2013-abrogeant-l-arrete-n-29504-2012-mincom-du-8 words="mardi 27 février 2013"
theorem wd_8fea4c52ff70e28b : ¬ ((0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2013 2) ∧ (byYears (2013-1) + start 2013 2 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 2 27 1).mpr h) (by decide)
-- key=2b44667bcceb6d8b16e9ec4b2e11 cc=be act=arrete/finances/2008/2008003419 words="vendredi 31 décembre 2008"
theorem wd_256c7712a78824e5 : ¬ ((0 < 2008 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 12) ∧ (byYears (2008-1) + start 2008 12 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 12 31 4).mpr h) (by decide)
-- key=145feaf046d7f810bc20c70bee69 cc=fr act=1995/08/arrete-1995-07-24-736717 words="dimanche 12 août 1995"
theorem wd_7cd29431c49f31ea : ¬ ((0 < 1995 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1995 8) ∧ (byYears (1995-1) + start 1995 8 + 12 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1995 8 12 6).mpr h) (by decide)
-- key=f35b0f37ab760d97f92990459354 cc=be act=arrete/emploi-travail/1982/1982000536 words="31 juin 1990"
theorem cal_a0a588f5098d1692 : ¬ (0 < 1990 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 6) :=
  fun h => absurd ((calendar 1990 6 31).mpr h) (by decide)
-- key=be69b808a50fe9f82290d1f72927 cc=bj act=decrets/2014/2014-106-chargeant-madame-naomie-azaria-honhoui-ministre words="lundi 26 janvier 2014"
theorem wd_f7b0ce1ba5cd4849 : ¬ ((0 < 2014 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2014 1) ∧ (byYears (2014-1) + start 2014 1 + 26 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2014 1 26 0).mpr h) (by decide)
-- key=352f2d1826e649d078f6ab3bee77 cc=fr act=2002/02/decision-2002-46-226041 words="mardi 9 mars 2002"
theorem wd_7ee499cca211e83d : ¬ ((0 < 2002 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2002 3) ∧ (byYears (2002-1) + start 2002 3 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2002 3 9 1).mpr h) (by decide)
-- key=6a7d90af5b884d476efe984cdb3d cc=bz act=si/2024/13 words="29 February 2023"
theorem cal_b60f05c01a51efd2 : ¬ (0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2023 2) :=
  fun h => absurd ((calendar 2023 2 29).mpr h) (by decide)
-- key=837e7b9bb375639b9d85139a1171 cc=fr act=2024/05/arrete-2024-05-03-503585 words="vendredi 17 juin 2024"
theorem wd_bb3810dd5544d579 : ¬ ((0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2024 6) ∧ (byYears (2024-1) + start 2024 6 + 17 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 6 17 4).mpr h) (by decide)
-- key=38c5f55a7eb0e2d0d4cb7288e467 cc=fr act=2026/09/arrete-2026-09-22-913359 words="jeudi 24 mars 2027"
theorem wd_3a7d15be1a2f4af2 : ¬ ((0 < 2027 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2027 3) ∧ (byYears (2027-1) + start 2027 3 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2027 3 24 3).mpr h) (by decide)
-- key=49c74a025e96f11ddebbf3722372 cc=bj act=decrets/2012/2012-350-chargeant-monsieur-raphael-edou-ministre-de-la words="Vendredi 22 Septembre 2012"
theorem wd_477374b65f219e72 : ¬ ((0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2012 9) ∧ (byYears (2012-1) + start 2012 9 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2012 9 22 4).mpr h) (by decide)
-- key=0c86e9e9459979d262a04b7daf7b cc=fr act=textes/arrete/2012/arrete-2012-09-01-288121 words="31 septembre 2012"
theorem cal_f88a73fd564329d6 : ¬ (0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 9) :=
  fun h => absurd ((calendar 2012 9 31).mpr h) (by decide)
-- key=41b176ab701dc070da691fceea88 cc=bi act=ordonnances/2007/610/610-10124-sanctions-administratives-et-mesures-destinees-a words="vendredi 12 octobre 2008"
theorem wd_740543284c38dee6 : ¬ ((0 < 2008 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2008 10) ∧ (byYears (2008-1) + start 2008 10 + 12 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 10 12 4).mpr h) (by decide)
-- key=75aab81f91c3321b167043a40938 cc=bj act=decrets/2014/2014-441-autorisant-mademoiselle-eynonam-agatha-dakla-a words="30 février 2012"
theorem cal_fb6b75ec3ed6f791 : ¬ (0 < 2012 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2012 2) :=
  fun h => absurd ((calendar 2012 2 30).mpr h) (by decide)
-- key=283d7596d4b5630c151a6dc24e9c cc=lr act=regulations/2016/regulation-no-cbl-rsd-ins-007-2016-concerning-notifications words="MONDAY, MARCH 23, 2016"
theorem wd_e1fde55288570759 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 23 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 23 0).mpr h) (by decide)
-- key=d9f8a813de31d631783b5109ff4e cc=fr act=2003/01/arrete-2003-01-17-601390 words="mardi 27 mars 2003"
theorem wd_f377d72e20cdd312 : ¬ ((0 < 2003 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2003 3) ∧ (byYears (2003-1) + start 2003 3 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 3 27 1).mpr h) (by decide)
-- key=d8aead2fa7b95820f8657cf1cc4c cc=pt act=legislacao/decreto-lei/1948/36xxx/36793 words="31 de Setembro de 1951"
theorem cal_f348d4053774de7e : ¬ (0 < 1951 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1951 9) :=
  fun h => absurd ((calendar 1951 9 31).mpr h) (by decide)
-- key=9383eaf5a9b0fa8c00ecd0328b68 cc=us act=code/ilcs-10-5-article-0006 words="Tuesday, January 15, 1970"
theorem wd_9afbd4ebb66689a8 : ¬ ((0 < 1970 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1970 1) ∧ (byYears (1970-1) + start 1970 1 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1970 1 15 1).mpr h) (by decide)
-- key=869b43bb77cfc6fd73ea1921ad82 cc=br act=acts/lei-complementar/2018/350 words="31 de junho de 2018"
theorem cal_71748a9198458ffb : ¬ (0 < 2018 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 6) :=
  fun h => absurd ((calendar 2018 6 31).mpr h) (by decide)
-- key=7e7f33ff4d61dbd222ebdc53fa04 cc=mg act=arretes/2013/9896-2013-portant-ouverture-d-un-concours-direct-et words="Vendredi 29 Juillet 2013"
theorem wd_5f933121d4cc0cb2 : ¬ ((0 < 2013 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2013 7) ∧ (byYears (2013-1) + start 2013 7 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 7 29 4).mpr h) (by decide)
-- key=a7dab6e06df75ff59f9a8fb1f09c cc=fr act=2007/08/arrete-2007-06-26-278783 words="lundi 25 octobre 2007"
theorem wd_8e069a0af8a7dbec : ¬ ((0 < 2007 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2007 10) ∧ (byYears (2007-1) + start 2007 10 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 10 25 0).mpr h) (by decide)
-- key=43794c2f0270e32ded78e40f2981 cc=fr act=2024/12/arrete-2024-12-11-771323 words="lundi 16 décembre 2025"
theorem wd_3ce1fd6c395f2082 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 12 16 0).mpr h) (by decide)
-- key=17fcb6613ea70aeb13c20d2ec07c cc=be act=autre/brussels-capital/2006/2006031447 words="lundi 29 août 2006"
theorem wd_cd7354126b346d09 : ¬ ((0 < 2006 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2006 8) ∧ (byYears (2006-1) + start 2006 8 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2006 8 29 0).mpr h) (by decide)
-- key=c01edd401c5cd9070c10755c9cea cc=br act=federal/leis/1920/lei-4230-de-1920 words="31 de junho de 1913"
theorem cal_5159cbbc5c50c875 : ¬ (0 < 1913 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1913 6) :=
  fun h => absurd ((calendar 1913 6 31).mpr h) (by decide)
-- key=81a8162909754e06585956167f7f cc=fr act=2016/02/arrete-2015-12-08-000205 words="mercredi 29 septembre 2016"
theorem wd_933c40b9f9f845b4 : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 29 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 9 29 2).mpr h) (by decide)
-- key=27ea25c8904f0852fa3070bbc735 cc=sn act=decrets/2007/decret-2007-1154-jo6467 words="mardi 31 juillet 2008"
theorem wd_ed66ff91c33ac953 : ¬ ((0 < 2008 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 7) ∧ (byYears (2008-1) + start 2008 7 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 7 31 1).mpr h) (by decide)
-- key=1c8d622b38fc97705511addad931 cc=be act=arrete/agence-federale-medicaments-produits-sante/2021/2021031923 words="31 avril 2021"
theorem cal_350baa6f0d6e79fd : ¬ (0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 4) :=
  fun h => absurd ((calendar 2021 4 31).mpr h) (by decide)
-- key=ecd85d4fa7915e2fd7d19ec20190 cc=fr act=2018/12/arrete-2018-11-28-738686 words="lundi 17 janvier 2019"
theorem wd_72555570fec0a999 : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 1 17 0).mpr h) (by decide)
-- key=9b7b601ebbc5e5ad972b13a222b8 cc=fr act=1997/09/arrete-1997-08-25-201737 words="mercredi 12 novembre 1998"
theorem wd_20db8afe91207eca : ¬ ((0 < 1998 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 1998 11) ∧ (byYears (1998-1) + start 1998 11 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1998 11 12 2).mpr h) (by decide)
-- key=e178a44df39626da386e4f30e059 cc=be act=arrete/brussels-capital/2007/2007031376 words="lundi 2 juillet 2008"
theorem wd_4c7d8872271732fa : ¬ ((0 < 2008 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2008 7) ∧ (byYears (2008-1) + start 2008 7 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 7 2 0).mpr h) (by decide)
-- key=34e6937bc412c7651df0fb663282 cc=br act=lei/1953/lei-2009-de-1953 words="31 de setembro de 1951"
theorem cal_7fb0767a5bb4c13d : ¬ (0 < 1951 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1951 9) :=
  fun h => absurd ((calendar 1951 9 31).mpr h) (by decide)
-- key=e43c825d522d9799bd33aa16f184 cc=im act=statutory-documents/2006/sd-0409-regulation-of-traffic-tt-races-one-way-mountain-road-no-1 words="Thursday 1 June 2005"
theorem wd_bf417d57fbb4bc37 : ¬ ((0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2005 6) ∧ (byYears (2005-1) + start 2005 6 + 1 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2005 6 1 3).mpr h) (by decide)
-- key=5b434fda7472b36c4a24a63dd56b cc=fr act=2026/01/arrete-2026-01-02-346095 words="jeudi 10 juillet 2026"
theorem wd_2be17306f18997ee : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 10 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 7 10 3).mpr h) (by decide)
-- key=4e379569107498c5c48694c5d329 cc=fr act=2005/03/arrete-2005-03-08-805982 words="mardi 25 juillet 2005"
theorem wd_1d03b6ff242fe9ed : ¬ ((0 < 2005 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2005 7) ∧ (byYears (2005-1) + start 2005 7 + 25 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2005 7 25 1).mpr h) (by decide)
-- key=6f4744a0e8e1ec1a9c3ba8cba656 cc=br act=acts/lei-ordinaria/2024/6888 words="31 de junho de 1994"
theorem cal_06beb16cb1482de6 : ¬ (0 < 1994 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1994 6) :=
  fun h => absurd ((calendar 1994 6 31).mpr h) (by decide)
-- key=e486bf32947abf4e47163abfd40b cc=dj act=decisions/2002/2002-0470-pr-menes-periodes-dinterruption-des-classes-pour-lannee-2 words="Lundi 05 Juillet 2003"
theorem wd_f44471220bf8671b : ¬ ((0 < 2003 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2003 7) ∧ (byYears (2003-1) + start 2003 7 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2003 7 5 0).mpr h) (by decide)
-- key=03faa90680c692949fb9372e5bc9 cc=us act=code/title-46 words="Monday, June 22, 1975"
theorem wd_6d7cd9817ac20827 : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 22 0).mpr h) (by decide)
-- key=688626e3a52fbd77782da4840958 cc=fr act=2017/08/reglement-2017-08-29-463412 words="vendredi 22 octobre 2017"
theorem wd_58e33a5fa6e03808 : ¬ ((0 < 2017 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2017 10) ∧ (byYears (2017-1) + start 2017 10 + 22 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 10 22 4).mpr h) (by decide)
-- key=e053c17a11272b90a4e7b442576e cc=be act=arrete/securite-sociale/2013/2013022550 words="29 février 2013"
theorem cal_751d867c1e75954c : ¬ (0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2013 2) :=
  fun h => absurd ((calendar 2013 2 29).mpr h) (by decide)
-- key=edefaae3cea15eb8a8926109c6be cc=fr act=2015/11/arrete-2015-10-19-425867 words="mercredi 19 mai 2016"
theorem wd_23527ff8dac6a9f1 : ¬ ((0 < 2016 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2016 5) ∧ (byYears (2016-1) + start 2016 5 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 5 19 2).mpr h) (by decide)
-- key=ac76bd1a3751f2b011997de32432 cc=fr act=2004/07/arrete-2004-05-18-442345 words="31 juin 2005"
theorem cal_6ae306d5e67196d7 : ¬ (0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 6) :=
  fun h => absurd ((calendar 2005 6 31).mpr h) (by decide)
-- key=f0a346e04ca4f6b0f1cbb35a641c cc=fr act=2012/10/arrete-2012-10-01-457565 words="samedi 14 octobre 2012"
theorem wd_e1591b43cf6213c9 : ¬ ((0 < 2012 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2012 10) ∧ (byYears (2012-1) + start 2012 10 + 14 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2012 10 14 5).mpr h) (by decide)
-- key=9db68a9d6abffdd6c72472d83c74 cc=dj act=decisions/1986/86-1247-pr-enjs-periodes-dinterruption-des-classes-pour-lannee-1 words="dimanche 20 septembre 1988"
theorem wd_9bb9ceb7dff78f62 : ¬ ((0 < 1988 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1988 9) ∧ (byYears (1988-1) + start 1988 9 + 20 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1988 9 20 6).mpr h) (by decide)
-- key=28f5854d858e3f7f84efa3088499 cc=fr act=2023/12/arrete-2023-12-15-621653 words="mercredi 12 février 2024"
theorem wd_e9e2e48ca52b047f : ¬ ((0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2024 2) ∧ (byYears (2024-1) + start 2024 2 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 2 12 2).mpr h) (by decide)
-- key=a6dbb6c97bae7aad442af8d3d4b0 cc=fr act=2012/05/arrete-2012-04-30-802371 words="lundi 1er juin 2012"
theorem wd_19d8c074ed051132 : ¬ ((0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2012 6) ∧ (byYears (2012-1) + start 2012 6 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 6 1 0).mpr h) (by decide)
-- key=2d861b7f54bd034744065f61b171 cc=fr act=2006/02/arrete-2006-02-16-269011 words="31 novembre 2004"
theorem cal_ea1b2d26edb1b97d : ¬ (0 < 2004 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 11) :=
  fun h => absurd ((calendar 2004 11 31).mpr h) (by decide)
-- key=20da32feeca37ed7c8691c8b26e8 cc=in act=central/gazette/2017/01/02/central.e.2018-01-02.181553 words="TUESDAY, JANUARY 2, 2017"
theorem wd_5d4a0d6168703ca4 : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 1 2 1).mpr h) (by decide)
-- key=bad13ad5f04754f960df90f6e147 cc=ro act=ordin/cncan/2015/1 words="31 noiembrie 2017"
theorem cal_5866cfd2a01b90a9 : ¬ (0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 11) :=
  fun h => absurd ((calendar 2017 11 31).mpr h) (by decide)
-- key=6f5a04c5546d469118b7b85a0c1a cc=fr act=2018/05/arrete-2018-04-09-868747 words="lundi 15 juin 2018"
theorem wd_40306361638249d9 : ¬ ((0 < 2018 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2018 6) ∧ (byYears (2018-1) + start 2018 6 + 15 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 6 15 0).mpr h) (by decide)
-- key=987a3e750363a13af8fcbde82628 cc=be act=arrete/autorite-flamande/2020/2020044669 words="lundi 21 janvier 2021"
theorem wd_cadd9664a8a8662a : ¬ ((0 < 2021 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2021 1) ∧ (byYears (2021-1) + start 2021 1 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2021 1 21 0).mpr h) (by decide)
-- key=fc3657ec1168fc916d9d1012cf01 cc=be act=arrete/mobilite-transports/2003/2003014274 words="31 novembre 2003"
theorem cal_b70223cd5a9175b3 : ¬ (0 < 2003 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 11) :=
  fun h => absurd ((calendar 2003 11 31).mpr h) (by decide)
-- key=2b093f2d7125b6e23823b9ea4f17 cc=sn act=decrets/2007/decret-2007-419 words="31 septembre 2000"
theorem cal_3c4d087a315b0e6f : ¬ (0 < 2000 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2000 9) :=
  fun h => absurd ((calendar 2000 9 31).mpr h) (by decide)
-- key=00593594ae700ee51e4d7a5b324c cc=it act=normativa/dpr/1959/1204 words="31 settembre 1924"
theorem cal_5a0f011f8bbe7ba9 : ¬ (0 < 1924 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1924 9) :=
  fun h => absurd ((calendar 1924 9 31).mpr h) (by decide)
-- key=f9fd4cb9e30e1cc6a50469df1aeb cc=fr act=2020/02/arrete-2020-01-31-521550 words="mercredi 20 mars 2020"
theorem wd_28c9dc48fc7f5192 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2020 3 20 2).mpr h) (by decide)
-- key=cd60f3320a86bc968183933af3a4 cc=mg act=arretes/2019/4904-2019-fixant-les-dates-des-examens-nationaux-de-la words="Lundi 17 Septembre 2019"
theorem wd_fe0b6f6b2fa1d0e2 : ¬ ((0 < 2019 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2019 9) ∧ (byYears (2019-1) + start 2019 9 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 9 17 0).mpr h) (by decide)
-- key=b9561fce9f007a42036ba59a37e2 cc=dj act=decrets/2017/2017-072-pr-mi-requisition-des-vehicules-administratifs-a-locca words="samedi 25 avril 2017"
theorem wd_c46bb4bec3a610a1 : ¬ ((0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2017 4) ∧ (byYears (2017-1) + start 2017 4 + 25 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2017 4 25 5).mpr h) (by decide)
-- key=2683e8ce91459c08a7257f8ae430 cc=fr act=2017/10/arrete-2017-09-27-699342 words="31 septembre 2022"
theorem cal_8121c532ee9c0ba9 : ¬ (0 < 2022 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2022 9) :=
  fun h => absurd ((calendar 2022 9 31).mpr h) (by decide)
-- key=817ab9bbf1a3866864a106ca543a cc=fr act=2017/05/arrete-2017-04-28-566093 words="dimanche 25 juin 2015"
theorem wd_0347c9e2a90ba190 : ¬ ((0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2015 6) ∧ (byYears (2015-1) + start 2015 6 + 25 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2015 6 25 6).mpr h) (by decide)
-- key=7406ecee4b065e1d7f0b15c6248f cc=mg act=decrets/2022/2022-590-declarant-d-utilite-publique-les-travaux-de words="31 juin 2021"
theorem cal_c02dcb28dafbb6ef : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=3bc67ee318fed0d3ba5e82d0990c cc=fr act=2021/04/arrete-2021-04-16-401412 words="31 avril 2021"
theorem cal_06686b1cebfc01da : ¬ (0 < 2021 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 4) :=
  fun h => absurd ((calendar 2021 4 31).mpr h) (by decide)
-- key=32bb22bba02d170ad737185430fe cc=fr act=2004/12/decret-2004-1389-606257 words="jeudi 6 janvier 2004"
theorem wd_64b816d87fc279f8 : ¬ ((0 < 2004 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2004 1) ∧ (byYears (2004-1) + start 2004 1 + 6 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 1 6 3).mpr h) (by decide)
-- key=5004c0f7649c93346a8df41ed559 cc=gb act=acts/uksi/2012/2129 words="Friday 17th August 2011"
theorem wd_8cce86eb026dd6b0 : ¬ ((0 < 2011 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2011 8) ∧ (byYears (2011-1) + start 2011 8 + 17 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 8 17 4).mpr h) (by decide)
-- key=59c7e24bdcc9bb59ac364e33eb2c cc=co act=acts/resolution/1998/resolucion-creg-35-1998 words="31 de septiembre de 1998"
theorem cal_c2078a2a14f6cd9c : ¬ (0 < 1998 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1998 9) :=
  fun h => absurd ((calendar 1998 9 31).mpr h) (by decide)
-- key=40a0af26d3bc35b4a552df0fa6be cc=mg act=decrets/2023/2023-865-fixant-les-modalites-d-organisation-de-l-election words="lundi 07 novembre 2023"
theorem wd_91758da6fe1c68a5 : ¬ ((0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2023 11) ∧ (byYears (2023-1) + start 2023 11 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 11 7 0).mpr h) (by decide)
-- key=c52f7c8539c0acbcdf515045fc1a cc=fr act=2010/01/arrete-2010-01-04-720448 words="mardi 15 avril 2010"
theorem wd_ee2a3f34aace1fb7 : ¬ ((0 < 2010 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2010 4) ∧ (byYears (2010-1) + start 2010 4 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 4 15 1).mpr h) (by decide)
-- key=f4c8f9f8e500148fa1798e3e184c cc=fr act=2022/10/arrete-2022-10-14-442084 words="dimanche 5 mars 2022"
theorem wd_856a1089ad048ce6 : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 5 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2022 3 5 6).mpr h) (by decide)
-- key=fa04ec0d817b2d78e0b04c0df87b cc=fr act=2010/02/arrete-2010-01-05-822513 words="mercredi 3 septembre 2010"
theorem wd_171b1a3dedb33805 : ¬ ((0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2010 9) ∧ (byYears (2010-1) + start 2010 9 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 9 3 2).mpr h) (by decide)
-- key=0fe61f53b82b4fc4f67b2ab8a15d cc=fr act=2014/01/arrete-2013-12-20-429507 words="mardi 28 avril 2014"
theorem wd_335aa8b3985b4403 : ¬ ((0 < 2014 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2014 4) ∧ (byYears (2014-1) + start 2014 4 + 28 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 4 28 1).mpr h) (by decide)
-- key=f61607bb2f555783b714cdc80c8e cc=ro act=ordin/finante/2008/2969 words="31 iunie 2006"
theorem cal_fb18e7a989bced0c : ¬ (0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 6) :=
  fun h => absurd ((calendar 2006 6 31).mpr h) (by decide)
-- key=e9fcee9a9b86862e8506119df9b2 cc=in act=union-territories/lakshadweep/gazette/2022/04/25/lakshadweep-2022042599 words="SATURDAY, 5th MAY, 2021"
theorem wd_c6cfa574014fd35c : ¬ ((0 < 2021 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2021 5) ∧ (byYears (2021-1) + start 2021 5 + 5 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2021 5 5 5).mpr h) (by decide)
-- key=9f77a989d985833e23978f5ea2ec cc=dj act=arretes/1924/16-326-1924-convocation-du-college-electoral-de-la-chambre-d words="dimanche 27 Janvier 1994"
theorem wd_e585ca27352d55f0 : ¬ ((0 < 1994 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 1994 1) ∧ (byYears (1994-1) + start 1994 1 + 27 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 1994 1 27 6).mpr h) (by decide)
-- key=2a7d2832ee75aed83c892bbf0c69 cc=fr act=2022/10/arrete-2022-10-28-503787 words="mardi 2 novembre 2022"
theorem wd_87ba01d5cd3caca0 : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2022 11 2 1).mpr h) (by decide)
-- key=6c666040697ec6e0a6b1a24f1d38 cc=be act=arrete/justel/1980/1980111808 words="31 septembre 1983"
theorem cal_a96ceb392aae67b3 : ¬ (0 < 1983 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1983 9) :=
  fun h => absurd ((calendar 1983 9 31).mpr h) (by decide)
-- key=835c7e5b0c27883a75ee98e23f86 cc=fr act=2024/12/arrete-2024-11-29-690981 words="mardi 27 février 2025"
theorem wd_f9d91b495a79de1b : ¬ ((0 < 2025 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2025 2) ∧ (byYears (2025-1) + start 2025 2 + 27 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 2 27 1).mpr h) (by decide)
-- key=2ac5bad811fe5684dd91d48dd85c cc=tg act=arretes/1970/42-mfep-portant-fixation-du-bareme-des-taux-d-interets-applicables-p words="30 février 1949"
theorem cal_f82ed9b752cad699 : ¬ (0 < 1949 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1949 2) :=
  fun h => absurd ((calendar 1949 2 30).mpr h) (by decide)
-- key=b8b4d11a42ac5dd9a9bfc9aa42ad cc=fr act=textes/arrete/2010/arrete-2010-01-28-804743 words="mardi 22 mars 2010"
theorem wd_87193491d574166d : ¬ ((0 < 2010 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2010 3) ∧ (byYears (2010-1) + start 2010 3 + 22 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2010 3 22 1).mpr h) (by decide)
-- key=1a2a484d341c167ef522b2b5f266 cc=bi act=decrets/2013/100-218-reglementation-d-octroi-et-de-gestion-des words="31 septembre 2009"
theorem cal_9cf9cc2a332f4e01 : ¬ (0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 9) :=
  fun h => absurd ((calendar 2009 9 31).mpr h) (by decide)
-- key=a29d6981b7316dd1753f4b3ce790 cc=bj act=decrets/2003/2003-350-chargeant-monsieur-gregoire-laourou-ministre-des words="vendredi 05 août 2003"
theorem wd_2b5f3726001a9294 : ¬ ((0 < 2003 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2003 8) ∧ (byYears (2003-1) + start 2003 8 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2003 8 5 4).mpr h) (by decide)
-- key=ac6329ceda31a55fc5f5aa7a3df4 cc=ga act=decrets/2010/06/0256-pr-portant-ouverture-et-cloture-d-une-session words="mercredi 20 juillet 2010"
theorem wd_0b814b56efebabce : ¬ ((0 < 2010 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2010 7) ∧ (byYears (2010-1) + start 2010 7 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 7 20 2).mpr h) (by decide)
-- key=7b4e7430108760e64aba1d4080e5 cc=it act=normativa/dpr/1965/72 words="31 febbraio 1965"
theorem cal_79b18ddec56521d2 : ¬ (0 < 1965 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1965 2) :=
  fun h => absurd ((calendar 1965 2 31).mpr h) (by decide)
-- key=14d3d156846ff0584635441ab4fc cc=fr act=2016/05/arrete-2016-05-11-547666 words="samedi 10 juillet 2016"
theorem wd_c35eb02bb54d1ec9 : ¬ ((0 < 2016 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2016 7) ∧ (byYears (2016-1) + start 2016 7 + 10 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2016 7 10 5).mpr h) (by decide)
-- key=1c3f7bbdf71cb720852fa1e3cff8 cc=fr act=2015/02/arrete-2015-02-13-257862 words="lundi 3 mars 2015"
theorem wd_0fc5e495f10676ee : ¬ ((0 < 2015 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2015 3) ∧ (byYears (2015-1) + start 2015 3 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2015 3 3 0).mpr h) (by decide)
-- key=57ed34d80a5dbb0c76a46136f783 cc=be act=arrete/cocof/1998/1999031025 words="29 février 1997"
theorem cal_ae7ac5e8253b115a : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=ef1f44085999d685bebc42f596b3 cc=fr act=2011/07/arrete-2011-07-12-403978 words="vendredi 30 novembre 2011"
theorem wd_9433f610cdcc6518 : ¬ ((0 < 2011 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2011 11) ∧ (byYears (2011-1) + start 2011 11 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 11 30 4).mpr h) (by decide)
-- key=d6cefef186cccb00ca506f314dbe cc=fr act=2004/01/arrete-2004-01-06-797926 words="lundi 5 mars 2004"
theorem wd_f6843e21476a5398 : ¬ ((0 < 2004 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2004 3) ∧ (byYears (2004-1) + start 2004 3 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2004 3 5 0).mpr h) (by decide)
-- key=93a0a6112ed3e87afc255f618332 cc=fr act=2020/02/arrete-2020-02-27-661637 words="lundi 14 avril 2020"
theorem wd_676b77c90f3db07d : ¬ ((0 < 2020 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2020 4) ∧ (byYears (2020-1) + start 2020 4 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 4 14 0).mpr h) (by decide)
-- key=1d40da8eebc835145f67b6a8eb83 cc=ar act=ordenanza/2023/5382 words="31 de junio de 2024"
theorem cal_541fb2e8ba95e98d : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=d5f2bd2998285e4fce5d5561cabb cc=ro act=ordin/munca/2005/71 words="31 iunie 2005"
theorem cal_831448a5793eab4a : ¬ (0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 6) :=
  fun h => absurd ((calendar 2005 6 31).mpr h) (by decide)
-- key=012a4177582b6800d4718914a40a cc=fr act=2009/07/arrete-2009-07-20-880676 words="Mardi 23 avril 2012"
theorem wd_0924a7b8e520e7a2 : ¬ ((0 < 2012 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2012 4) ∧ (byYears (2012-1) + start 2012 4 + 23 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 4 23 1).mpr h) (by decide)
-- key=98b0aab17c42bc6b911db4aabd35 cc=fr act=2021/11/arrete-2021-10-27-289695 words="vendredi 25 février 2021"
theorem wd_e47cd5549da8e9d6 : ¬ ((0 < 2021 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2021 2) ∧ (byYears (2021-1) + start 2021 2 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 2 25 4).mpr h) (by decide)
-- key=cbc03dbefa6e5bcfb8b66b40193d cc=bj act=decrets/2011/2011-737-chargeant-monsieur-lambert-koty-ministre-des words="vendredi 30 octobre 2011"
theorem wd_d2382c4817e01d19 : ¬ ((0 < 2011 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2011 10) ∧ (byYears (2011-1) + start 2011 10 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2011 10 30 4).mpr h) (by decide)
-- key=ca1b9d140f070744311608c12b32 cc=mg act=arretes/2008/17225-2008-portant-ouverture-et-organisation-du-concours-d words="Lundi 06 Août 2008"
theorem wd_99b6247ea833506b : ¬ ((0 < 2008 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2008 8) ∧ (byYears (2008-1) + start 2008 8 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 8 6 0).mpr h) (by decide)
-- key=33e9ff4176587f8eea3bae3a4258 cc=fr act=textes/arrete/2007/arrete-2007-06-27-056568 words="29 février 1963"
theorem cal_ad61aaf545589f56 : ¬ (0 < 1963 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1963 2) :=
  fun h => absurd ((calendar 1963 2 29).mpr h) (by decide)
-- key=8e185cbf468c9178c3fb02d64cc7 cc=fr act=2012/03/arrete-2012-03-08-491394 words="mardi 2 mai 2012"
theorem wd_ff4756d9f4dcdc5d : ¬ ((0 < 2012 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2012 5) ∧ (byYears (2012-1) + start 2012 5 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2012 5 2 1).mpr h) (by decide)
-- key=279cc07606dc25a3ab63d76cff52 cc=fr act=2025/03/arrete-2025-02-26-292801 words="31 novembre 2025"
theorem cal_2113f41584c4bc49 : ¬ (0 < 2025 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 11) :=
  fun h => absurd ((calendar 2025 11 31).mpr h) (by decide)
-- key=52d230a77c5abcd33adac1af51fa cc=fr act=textes/arrete/2026/arrete-2026-10-28-113096 words="Samedi 31 décembre 2026"
theorem wd_f3f6a60cdbd9b6aa : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 31 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2026 12 31 5).mpr h) (by decide)
-- key=4c72a85837f7f21f71bba8bf5ec1 cc=dj act=decrets/2020/2020-320-pr-mi-organisation-du-scrutin-presidentiel-du-09-avril words="MARDI 15 MARS 2021"
theorem wd_8df2cc02b7ddd6a3 : ¬ ((0 < 2021 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2021 3) ∧ (byYears (2021-1) + start 2021 3 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 3 15 1).mpr h) (by decide)
-- key=3142fc4dd05f9157e4e3c3d06b37 cc=bi act=ordonnances/2020/610/610-1688-calendrier-academique-2020-2021-de-l-universite words="Mardi 20 octobre 2021"
theorem wd_a4329c462fd3b6b3 : ¬ ((0 < 2021 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2021 10) ∧ (byYears (2021-1) + start 2021 10 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 10 20 1).mpr h) (by decide)
-- key=039fabbd0a0a0d03edba902a4a00 cc=fr act=textes/arrete/2024/arrete-2024-07-18-030536 words="mercredi 23 juillet 2024"
theorem wd_775c658a690058dd : ¬ ((0 < 2024 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2024 7) ∧ (byYears (2024-1) + start 2024 7 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 7 23 2).mpr h) (by decide)
-- key=5c714b841ae11d5ad6e2774ae5b9 cc=it act=normativa/dpr/1961/1514 words="31 settembre 1944"
theorem cal_0af07326c52522b3 : ¬ (0 < 1944 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1944 9) :=
  fun h => absurd ((calendar 1944 9 31).mpr h) (by decide)
-- key=7f9b493a623a3ee0e2567ff5a73f cc=fr act=2012/08/arrete-2012-08-27-321479 words="lundi 20 septembre 2012"
theorem wd_c0cf01d8fb736cef : ¬ ((0 < 2012 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2012 9) ∧ (byYears (2012-1) + start 2012 9 + 20 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 9 20 0).mpr h) (by decide)
-- key=fbfc59d53a4365869a12f861c808 cc=fr act=2024/12/arrete-2024-12-20-842644 words="vendredi 14 février 2024"
theorem wd_4a07c404885dd492 : ¬ ((0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2024 2) ∧ (byYears (2024-1) + start 2024 2 + 14 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 2 14 4).mpr h) (by decide)
-- key=b68b8454ba99a76cc9ef7c96bd22 cc=lc act=statutory-instruments/2005/123-tourism-incentives-holiday-guide-inc-order words="31st June, 2006"
theorem cal_81167493f6c0cb54 : ¬ (0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 6) :=
  fun h => absurd ((calendar 2006 6 31).mpr h) (by decide)
-- key=66a6d680414c9b2f9eff77cc5cf1 cc=fr act=2011/06/arrete-2011-05-30-145823 words="jeudi 1er septembre 2001"
theorem wd_13ee965f8edbafaf : ¬ ((0 < 2001 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2001 9) ∧ (byYears (2001-1) + start 2001 9 + 1 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2001 9 1 3).mpr h) (by decide)
-- key=301bbe45b9dc671b351ee55f866e cc=fr act=2025/09/arrete-2025-09-08-212457 words="31 juin 2024"
theorem cal_6041a3ca8054fd29 : ¬ (0 < 2024 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 6) :=
  fun h => absurd ((calendar 2024 6 31).mpr h) (by decide)
-- key=ec17784ac60030678a3948923416 cc=fr act=2022/11/arrete-2022-11-03-538244 words="mercredi 5 décembre 2022"
theorem wd_596b69c441dc8c65 : ¬ ((0 < 2022 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 12) ∧ (byYears (2022-1) + start 2022 12 + 5 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2022 12 5 2).mpr h) (by decide)
-- key=a9e4cf1d39c128c500e70a7a3fb4 cc=ro act=ordin/agricultura/2009/230 words="31 septembrie 2009"
theorem cal_d8e8060cf3069961 : ¬ (0 < 2009 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 9) :=
  fun h => absurd ((calendar 2009 9 31).mpr h) (by decide)
-- key=aefd269044266efbe4375c459b30 cc=be act=decret/wallonia-service/2021/2021031757 words="31 septembre 2021"
theorem cal_9ef2818e63eea950 : ¬ (0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 9) :=
  fun h => absurd ((calendar 2021 9 31).mpr h) (by decide)
-- key=475d11ce3d8d778892c1157790db cc=fr act=2021/08/arrete-2021-07-20-914203 words="lundi 16 mars 2022"
theorem wd_fa31c80899a9cb0f : ¬ ((0 < 2022 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2022 3) ∧ (byYears (2022-1) + start 2022 3 + 16 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 3 16 0).mpr h) (by decide)
-- key=3710386b8a3dea0ff2f753bf41e2 cc=im act=statutory-documents/2005/sd-0043-temporary-suspension-of-parking-places-order-2005 words="Friday 7th February 2005"
theorem wd_3430a9f9afd4c10a : ¬ ((0 < 2005 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2005 2) ∧ (byYears (2005-1) + start 2005 2 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 2 7 4).mpr h) (by decide)
-- key=e1abb22857ddf095d95aaeb2b982 cc=fr act=2014/04/decision-2014-0230-820248 words="jeudi 16 janvier 2015"
theorem wd_0bfe37630f380514 : ¬ ((0 < 2015 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2015 1) ∧ (byYears (2015-1) + start 2015 1 + 16 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2015 1 16 3).mpr h) (by decide)
-- key=7ca397c1d01df5a140e0f1bfeb8b cc=mg act=arretes/2013/9895-2013-portant-ouverture-d-un-concours-direct-et words="Vendredi 29 Juillet 2013"
theorem wd_75343f964205f5db : ¬ ((0 < 2013 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2013 7) ∧ (byYears (2013-1) + start 2013 7 + 29 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 7 29 4).mpr h) (by decide)
-- key=aa52d0d0cc89120dc931a0daab68 cc=mx act=acts/reglamento/1932 words="31 de noviembre de 1929"
theorem cal_0f4f7f07d3b2bab1 : ¬ (0 < 1929 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1929 11) :=
  fun h => absurd ((calendar 1929 11 31).mpr h) (by decide)
-- key=f8d4cae63413aafd466cbd273f4b cc=pt act=legislacao/decreto-lei/1985/458 words="31 de Setembro de 1985"
theorem cal_e98f2d70836931c6 : ¬ (0 < 1985 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1985 9) :=
  fun h => absurd ((calendar 1985 9 31).mpr h) (by decide)
-- key=c120519814107358f07f245d74d1 cc=fr act=2018/12/arrete-2018-11-24-789972 words="vendredi 1er mars 2017"
theorem wd_3e36da35df5441ea : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 1 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 3 1 4).mpr h) (by decide)
-- key=69a071149e9f84c0a0a410013527 cc=fr act=2000/12/arrete-2000-11-21-754522 words="vendredi 16 mars 2000"
theorem wd_32d95a343cb8bdbf : ¬ ((0 < 2000 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2000 3) ∧ (byYears (2000-1) + start 2000 3 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2000 3 16 4).mpr h) (by decide)
-- key=d512b8860afbc52d4478869a2911 cc=fr act=2006/04/arrete-2006-03-29-637075 words="mercredi 12 juin 2006"
theorem wd_18e6c55bd4cd3e98 : ¬ ((0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2006 6) ∧ (byYears (2006-1) + start 2006 6 + 12 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 6 12 2).mpr h) (by decide)
-- key=7d43853454df7e64927f07378bc7 cc=fr act=2014/12/arrete-2014-12-23-993000 words="lundi 5 février 2015"
theorem wd_89c4609e08b0ad51 : ¬ ((0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2015 2) ∧ (byYears (2015-1) + start 2015 2 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2015 2 5 0).mpr h) (by decide)
-- key=9d86eddda59593af203ce3f70ad6 cc=in act=states/punjab/gazette/2026/01/10 words="FRIDAY, JANUARY 10, 2026"
theorem wd_97b7ae0085d1c0a0 : ¬ ((0 < 2026 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2026 1) ∧ (byYears (2026-1) + start 2026 1 + 10 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 1 10 4).mpr h) (by decide)
-- key=0df3d26edbdc529e8112feb25095 cc=fr act=2004/03/arrete-2004-02-16-249419 words="jeudi 13 mai 2003"
theorem wd_ca0d2f18aa51e2ae : ¬ ((0 < 2003 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2003 5) ∧ (byYears (2003-1) + start 2003 5 + 13 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2003 5 13 3).mpr h) (by decide)
-- key=defd8525ca747e323b296f64574a cc=dj act=decrets/2017/2017-040-pr-mi-dates-douverture-et-de-fermeture-de-la-campagne words="samedi 08 Février 2017"
theorem wd_200494b1e93fae9c : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2017 2 8 5).mpr h) (by decide)
-- key=a15c3b793d53492a3773cc372031 cc=fr act=2015/12/arrete-2015-12-11-644508 words="mercredi 5 février 2016"
theorem wd_8d61bb7b31875d22 : ¬ ((0 < 2016 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2016 2) ∧ (byYears (2016-1) + start 2016 2 + 5 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 2 5 2).mpr h) (by decide)
-- key=ee4cedc8547879bb42fd09089e2c cc=fr act=2024/11/arrete-2024-11-21-655280 words="jeudi 4 juillet 2025"
theorem wd_b1d758b6d9e0140f : ¬ ((0 < 2025 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2025 7) ∧ (byYears (2025-1) + start 2025 7 + 4 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 7 4 3).mpr h) (by decide)
-- key=103f8ed46cf8de5ea477d6b511ae cc=fr act=2014/01/arrete-2014-01-02-443150 words="vendredi 27 mai 2014"
theorem wd_7da585b32a363b78 : ¬ ((0 < 2014 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2014 5) ∧ (byYears (2014-1) + start 2014 5 + 27 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2014 5 27 4).mpr h) (by decide)
-- key=8e5450af7969497208753bea1c3d cc=mg act=arretes/2016/19397-2016-portant-rectification-de-l-arrete-n2647-2016-men words="Mardi 19 avril 2017"
theorem wd_fec6509b31d8abd1 : ¬ ((0 < 2017 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2017 4) ∧ (byYears (2017-1) + start 2017 4 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 4 19 1).mpr h) (by decide)
-- key=be9acbb69730d260258c0665e034 cc=fr act=2005/12/arrete-2005-11-29-787950 words="jeudi 24 mai 2006"
theorem wd_50f99217f519bc01 : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 24 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 5 24 3).mpr h) (by decide)
-- key=899946f77e4767f4e6518c88d378 cc=im act=statutory-documents/2005/sd-0043-ballaquane-road-peel-temporary-suspension-of-parking-plac words="Friday 7th February 2005"
theorem wd_22e917318eef4f7e : ¬ ((0 < 2005 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2005 2) ∧ (byYears (2005-1) + start 2005 2 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2005 2 7 4).mpr h) (by decide)
-- key=b828e153fda800faae815ac9a33d cc=fr act=2010/06/arrete-2010-06-08-374345 words="mercredi 3 septembre 2010"
theorem wd_8c2e30f43c6ea22f : ¬ ((0 < 2010 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2010 9) ∧ (byYears (2010-1) + start 2010 9 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2010 9 3 2).mpr h) (by decide)
-- key=fa730c9bca93ebbce8697d553967 cc=in act=states/tamil-nadu/gazette/2012/11/06 words="MONDAY, NOVEMBER 6, 2012"
theorem wd_fd4322e812e30d60 : ¬ ((0 < 2012 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2012 11) ∧ (byYears (2012-1) + start 2012 11 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 11 6 0).mpr h) (by decide)
-- key=1fce535efddd76b2dc4549eaf7a7 cc=fr act=2008/09/arrete-2008-09-05-460914 words="lundi 30 septembre 2008"
theorem wd_5384884bda7a8dc3 : ¬ ((0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2008 9) ∧ (byYears (2008-1) + start 2008 9 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2008 9 30 0).mpr h) (by decide)
-- key=b052d9502083486657eff25a27af cc=fr act=2023/11/arrete-2023-11-23-480919 words="lundi 5 mars 2024"
theorem wd_ef9cc0fd98ff30d3 : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 5 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 3 5 0).mpr h) (by decide)
-- key=6e485208e28668771d7482c77504 cc=tg act=arretes/1950/802-50-f-portant-creation-d-une-caisse-d-avance words="31 juin 1950"
theorem cal_93995f065b40eb20 : ¬ (0 < 1950 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1950 6) :=
  fun h => absurd ((calendar 1950 6 31).mpr h) (by decide)
-- key=8883e351d958d9bce87c46ff17e6 cc=fr act=2026/04/arrete-2026-04-07-887013 words="mardi 26 mai 2025"
theorem wd_67c6b26fbd6dd438 : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 26 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2025 5 26 1).mpr h) (by decide)
-- key=e9af1113e38ecd3084926ea1d195 cc=fr act=2024/04/arrete-2024-04-08-402297 words="mercredi 24 mai 2024"
theorem wd_b1210a9aeb4f5137 : ¬ ((0 < 2024 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2024 5) ∧ (byYears (2024-1) + start 2024 5 + 24 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 5 24 2).mpr h) (by decide)
-- key=3c22ad6b4d3d9b4ebdce031e8006 cc=be act=arrete/commission-communautaire-francaise-region-bruxel/2004/2004031370 words="29 février 1997"
theorem cal_2a4555862249021a : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 29).mpr h) (by decide)
-- key=5ce33d44e28e6180554657e130f8 cc=fr act=2006/08/decision-2006-07-13-270594 words="31 avril 2006"
theorem cal_ab9a2d4cc0211231 : ¬ (0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 4) :=
  fun h => absurd ((calendar 2006 4 31).mpr h) (by decide)
-- key=5d642551d10240ead6dcbf49231a cc=nl act=acts/regeling/2025/regeling-2025-CVDR749271 words="31 november 2026"
theorem cal_fac7592bfe10c0de : ¬ (0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 11) :=
  fun h => absurd ((calendar 2026 11 31).mpr h) (by decide)
-- key=2505f2d0e7e39d54335fc8071375 cc=bi act=ordonnances/2021/610/610-1189-calendrier-academique-2021-2022-de-l-universite words="Lundi 21 juin 2022"
theorem wd_e7e1dcd76aeb8416 : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 6 21 0).mpr h) (by decide)
-- key=88277786f7606d2896bedd123c5b cc=im act=statutory-documents/2006/sd-0178-fainryay-drive-ramsey-temporary-footway-closure-order-200 words="Sunday 1 April 2006"
theorem wd_c784f1f92405a5ee : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 4 1 6).mpr h) (by decide)
-- key=b28112ccb5c2c83561a332617dc8 cc=fr act=2016/12/arrete-2016-12-14-623675 words="mercredi 8 juin 2017"
theorem wd_c90f6705aee4ec46 : ¬ ((0 < 2017 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 6) ∧ (byYears (2017-1) + start 2017 6 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 6 8 2).mpr h) (by decide)
-- key=c179e9e069d0b9bd910a1dbb6d1c cc=ro act=acts/hotarare/2026/148 words="31 februarie 2023"
theorem cal_04d59b10af80241b : ¬ (0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 2) :=
  fun h => absurd ((calendar 2023 2 31).mpr h) (by decide)
-- key=bc4bb7465901b1de1f9c76a6f596 cc=ro act=anexa/ordin-finante-2103-2001/anexa-1 words="31 septembrie 2001"
theorem cal_08d7bd9b6c743528 : ¬ (0 < 2001 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 9) :=
  fun h => absurd ((calendar 2001 9 31).mpr h) (by decide)
-- key=0db438cd1b0b5f3693f74c3dea3e cc=fr act=1996/07/arrete-1996-07-11-170511 words="31 avril 1997"
theorem cal_446add089c3b6376 : ¬ (0 < 1997 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1997 4) :=
  fun h => absurd ((calendar 1997 4 31).mpr h) (by decide)
-- key=da2db88da3b5c9b971de5dab8fe7 cc=dj act=arretes/1947/2163-date-de-la-reunion-et-lordre-du-jour-de-la-commi words="mercredi 4 décembre 1947"
theorem wd_5f8b8dfd2d4ead11 : ¬ ((0 < 1947 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 1947 12) ∧ (byYears (1947-1) + start 1947 12 + 4 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1947 12 4 2).mpr h) (by decide)
-- key=5202cf8ea7f29cf5893bc4e31875 cc=sn act=arretes/2006/arrete-ministeriel-306-2006-01-19 words="31 février 2004"
theorem cal_08f7f9eaf393188e : ¬ (0 < 2004 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 2) :=
  fun h => absurd ((calendar 2004 2 31).mpr h) (by decide)
-- key=01e9744613a8dc9c056fca9918b5 cc=de act=bund/gesetze/lngg words="31. Juni 2025"
theorem cal_88ddda0682701364 : ¬ (0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2025 6) :=
  fun h => absurd ((calendar 2025 6 31).mpr h) (by decide)
-- key=f174d08d759bc4ab03b83aa038cd cc=fr act=2026/01/arrete-2026-01-02-346095 words="vendredi 25 avril 2026"
theorem wd_c61fa36e956c8773 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 25 4).mpr h) (by decide)
-- key=973481f31c8c7f3e7d2a1d433de8 cc=in act=states/chhattisgarh/gazette/2023/01/03 words="31 February, 2023"
theorem cal_d4b35ea98c122440 : ¬ (0 < 2023 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 2) :=
  fun h => absurd ((calendar 2023 2 31).mpr h) (by decide)
-- key=0d8aa14be0c875a067675d8a65b1 cc=fr act=2015/12/arrete-2015-12-11-632960 words="lundi 8 mars 2016"
theorem wd_99a0153959a74a14 : ¬ ((0 < 2016 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2016 3) ∧ (byYears (2016-1) + start 2016 3 + 8 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 3 8 0).mpr h) (by decide)
-- key=2b1506755889f2ac61654b6d7337 cc=fr act=2015/11/arrete-2015-11-20-528038 words="vendredi 30 novembre 2015"
theorem wd_b7324fd99461d60c : ¬ ((0 < 2015 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2015 11) ∧ (byYears (2015-1) + start 2015 11 + 30 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 11 30 4).mpr h) (by decide)
-- key=b36cf7c9224f7c22c0c4c314cd8a cc=it act=normativa/decreto-legislativo/2003/71 words="31 settembre 1992"
theorem cal_a88df35bb8be461b : ¬ (0 < 1992 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 9) :=
  fun h => absurd ((calendar 1992 9 31).mpr h) (by decide)
-- key=b063cd379b11868375df69b837f2 cc=be act=arrete/sante-publique-securite-chaine-alimentaire-envir/2014/2014024327 words="31 avril 2009"
theorem cal_40624cf255e7f0b5 : ¬ (0 < 2009 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2009 4) :=
  fun h => absurd ((calendar 2009 4 31).mpr h) (by decide)
-- key=1222921bca8dffab5c6d13eaf114 cc=bi act=decrets/2011/100-30-revocation-d-un-officier-de-la-police-nationale words="30 février 2011"
theorem cal_4dc9e39bf2cc7b51 : ¬ (0 < 2011 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2011 2) :=
  fun h => absurd ((calendar 2011 2 30).mpr h) (by decide)
-- key=234f4763b0f4d6cd541281d51f68 cc=pt act=acts/municipio-vila-franca-de-xira/2008/regulamento-482-2008 words="29 de Fevereiro de 2009"
theorem cal_29d6dd75b637ff8a : ¬ (0 < 2009 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2009 2) :=
  fun h => absurd ((calendar 2009 2 29).mpr h) (by decide)
-- key=0f7d265c66a1cbaf1bc6a88860c8 cc=fr act=2023/08/arrete-2023-07-31-956111 words="samedi 1er septembre 2023"
theorem wd_391d7bd61132914d : ¬ ((0 < 2023 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2023 9) ∧ (byYears (2023-1) + start 2023 9 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2023 9 1 5).mpr h) (by decide)
-- key=3a6a8b6677e8fa01fe1273c07d9c cc=fr act=2004/10/arrete-2004-10-20-804711 words="lundi 28 janvier 2005"
theorem wd_b7deeef5ebc0a8b9 : ¬ ((0 < 2005 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 28 ∧ 28 ≤ lengthOf 2005 1) ∧ (byYears (2005-1) + start 2005 1 + 28 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2005 1 28 0).mpr h) (by decide)
-- key=2dbda9600c42c8b418b9a110b6bb cc=fr act=2021/04/arrete-2021-04-02-359794 words="mardi 6 octobre 2021"
theorem wd_c0fd2e31f19c7ed6 : ¬ ((0 < 2021 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2021 10) ∧ (byYears (2021-1) + start 2021 10 + 6 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 10 6 1).mpr h) (by decide)
-- key=bcd6d4518f6001d126ea3123467d cc=gb act=acts/nisr/2015/291 words="Friday 25th July 2015"
theorem wd_e6a65474e7d91354 : ¬ ((0 < 2015 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2015 7) ∧ (byYears (2015-1) + start 2015 7 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 7 25 4).mpr h) (by decide)
-- key=d9adf2c0cb99e285335e3c2c39de cc=fr act=2011/04/arrete-2011-04-11-866003 words="lundi 6 septembre 2011"
theorem wd_f7075a4b2697f113 : ¬ ((0 < 2011 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2011 9) ∧ (byYears (2011-1) + start 2011 9 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2011 9 6 0).mpr h) (by decide)
-- key=6d8ae735c60ab64ad42f8d9a6d5b cc=be act=arrete/justice/1991/1991010334 words="31 juin 1992"
theorem cal_fbb4cf1abff00d08 : ¬ (0 < 1992 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1992 6) :=
  fun h => absurd ((calendar 1992 6 31).mpr h) (by decide)
-- key=3a3e9c7e19eaff477254d7416665 cc=mg act=arretes/2001/6858-2001-fixant-le-calendrier-de-l-annee-scolaire-2001 words="Samedi 22 juin 2001"
theorem wd_8f989ffac006290e : ¬ ((0 < 2001 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2001 6) ∧ (byYears (2001-1) + start 2001 6 + 22 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2001 6 22 5).mpr h) (by decide)
-- key=4a9ef2266ff2f2a2cdd1c3ad259c cc=fr act=textes/arrete/2025/arrete-2025-11-19-660075 words="vendredi 9 janvier 2025"
theorem wd_5c7182f044a3087e : ¬ ((0 < 2025 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2025 1) ∧ (byYears (2025-1) + start 2025 1 + 9 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2025 1 9 4).mpr h) (by decide)
-- key=e5f1b96e2292bb34fa8e07782a44 cc=fr act=2016/10/arrete-2016-10-21-313031 words="lundi 1er novembre 2016"
theorem wd_0baaec0f2e92efe5 : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2016 11 1 0).mpr h) (by decide)
-- key=95d186f6a33ef93bbcd2dbf32f5e cc=fr act=2016/10/arrete-2016-10-13-273935 words="mardi 20 janvier 2017"
theorem wd_d722c3b3befb2175 : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 20 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2017 1 20 1).mpr h) (by decide)
-- key=0968f9a231b87ef40f013447d08e cc=fr act=2020/02/arrete-2020-01-30-535475 words="dimanche 23 février 2019"
theorem wd_605430f0d572f1b6 : ¬ ((0 < 2019 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2019 2) ∧ (byYears (2019-1) + start 2019 2 + 23 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2019 2 23 6).mpr h) (by decide)
-- key=5e3eddd90dbe0c57d636e2684b3a cc=us act=local/detroit/code/04545-sec-21-2-108-john-j-bagley-fountain-historic-district words="Tuesday, June 26, 1974"
theorem wd_e22a4d985111676f : ¬ ((0 < 1974 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 1974 6) ∧ (byYears (1974-1) + start 1974 6 + 26 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1974 6 26 1).mpr h) (by decide)
-- key=8eafb2e69b82e4a4918948e9d87d cc=fr act=1992/11/arrete-1992-11-03-344741 words="mercredi 1er avril 1993"
theorem wd_c3d20a7d975f2589 : ¬ ((0 < 1993 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 1993 4) ∧ (byYears (1993-1) + start 1993 4 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1993 4 1 2).mpr h) (by decide)
-- key=123ffa9249fb395a1dbebc2a7f3c cc=co act=acts/resolution/1997/resolucion-creg-84-1997 words="31 de septiembre de 1998"
theorem cal_86b2888c3dfe5359 : ¬ (0 < 1998 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1998 9) :=
  fun h => absurd ((calendar 1998 9 31).mpr h) (by decide)
-- key=e6f383d0a4a120e2fbde795c5382 cc=tg act=arretes/1954/1004-54-ae-completant-l-arrete-85-54-ae-du-22-janvier-1954-modifie-par words="mercredi 10 décembre 1954"
theorem wd_89b592137d998604 : ¬ ((0 < 1954 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 1954 12) ∧ (byYears (1954-1) + start 1954 12 + 10 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1954 12 10 2).mpr h) (by decide)
-- key=5b431250e37e0048d21fd70168b7 cc=fr act=2023/10/arrete-2023-10-23-249691 words="mardi 11 janvier 2024"
theorem wd_1e4c319f248429b2 : ¬ ((0 < 2024 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2024 1) ∧ (byYears (2024-1) + start 2024 1 + 11 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2024 1 11 1).mpr h) (by decide)
-- key=450e3be033ed6de24b749ed14559 cc=it act=acts/legge-regionale/2000/1 words="29 febbraio 1973"
theorem cal_3e5c91fb50c77b34 : ¬ (0 < 1973 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1973 2) :=
  fun h => absurd ((calendar 1973 2 29).mpr h) (by decide)
-- key=38fa6f3c267323672ef4bce75ea8 cc=co act=acts/resolution/2014/resolucion-creg-154-2014 words="31 de junio de 2012"
theorem cal_46102bcb52c5c8c7 : ¬ (0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2012 6) :=
  fun h => absurd ((calendar 2012 6 31).mpr h) (by decide)
-- key=93cf944c1c8efe9bcc6585649a41 cc=us act=code/title-46 words="Monday, June 29, 1975"
theorem wd_29af7159c12bfcdf : ¬ ((0 < 1975 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1975 6) ∧ (byYears (1975-1) + start 1975 6 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1975 6 29 0).mpr h) (by decide)
-- key=cf30281b1da2622b4df4887fcc7d cc=fr act=2016/10/arrete-2017-10-14-285762 words="mercredi 23 mars 2017"
theorem wd_a972c9185a21898d : ¬ ((0 < 2017 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2017 3) ∧ (byYears (2017-1) + start 2017 3 + 23 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2017 3 23 2).mpr h) (by decide)
-- key=9c7604fa1e477368f27271ea8e0a cc=dj act=decrets/1984/84-023-pre-convocation-de-lassemblee-nationale-en-session-e words="lundi 3 avril 1984"
theorem wd_4c251f510fa0bc23 : ¬ ((0 < 1984 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 1984 4) ∧ (byYears (1984-1) + start 1984 4 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1984 4 3 0).mpr h) (by decide)
-- key=8037efcf116a0d2f85346a7f5f3e cc=fr act=2023/11/arrete-2023-11-03-347173 words="dimanche 3 mars 2023"
theorem wd_f6a7816f9d962302 : ¬ ((0 < 2023 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2023 3) ∧ (byYears (2023-1) + start 2023 3 + 3 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2023 3 3 6).mpr h) (by decide)
-- key=868acd05d62029a68e7416d746c0 cc=fr act=textes/arrete/2026/arrete-2026-01-02-349366 words="vendredi 25 avril 2026"
theorem wd_f37493ff1f336d66 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 25 4).mpr h) (by decide)
-- key=473ec76b6631a8693719b14a6c39 cc=im act=statutory-documents/2007/sd-0423-borough-of-douglas-promenade-walkway-temporary-closure-no words="Wednesday 30 May 2006"
theorem wd_cd61f8c1b5493bb4 : ¬ ((0 < 2006 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2006 5) ∧ (byYears (2006-1) + start 2006 5 + 30 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2006 5 30 2).mpr h) (by decide)
-- key=96028cbba7a8f4e84d481f6c334f cc=fr act=2000/12/arrete-2000-12-04-208011 words="vendredi 16 mars 2000"
theorem wd_c0eedef9529c0350 : ¬ ((0 < 2000 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2000 3) ∧ (byYears (2000-1) + start 2000 3 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2000 3 16 4).mpr h) (by decide)
-- key=9ba41f01de907c63a319e7f19e9b cc=mg act=arretes/2019/4904-2019-fixant-les-dates-des-examens-nationaux-de-la words="Vendredi 26 Octobre 2019"
theorem wd_8abf64837a4c6b1d : ¬ ((0 < 2019 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2019 10) ∧ (byYears (2019-1) + start 2019 10 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2019 10 26 4).mpr h) (by decide)
-- key=67165a4207c9e85743c8b6e52e67 cc=es act=estatal/acuerdo-internacional/1978/BOE-A-1978-26331 words="30 de febrero de 1938"
theorem cal_a9f3f2a6622aa0a2 : ¬ (0 < 1938 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1938 2) :=
  fun h => absurd ((calendar 1938 2 30).mpr h) (by decide)
-- key=e1f95fef5d5206616b9304895109 cc=fr act=2025/02/decision-2025-01-30-106479 words="lundi 18 avril 2025"
theorem wd_b4b1c560bda4381f : ¬ ((0 < 2025 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2025 4) ∧ (byYears (2025-1) + start 2025 4 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 4 18 0).mpr h) (by decide)
-- key=40d98a2466720ccf050eacae38b4 cc=br act=acts/decreto/2021/51216 words="31 de junho de 2032"
theorem cal_b87cc22bbf567fb0 : ¬ (0 < 2032 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2032 6) :=
  fun h => absurd ((calendar 2032 6 31).mpr h) (by decide)
-- key=39d2a657d018dd648da43f44d7c5 cc=im act=statutory-documents/2007/sd-0505-town-of-ramsey-market-place-temporary-suspension-of-parki words="Sunday 1 July 2006"
theorem wd_49e779fe94ee616a : ¬ ((0 < 2006 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2006 7) ∧ (byYears (2006-1) + start 2006 7 + 1 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 7 1 6).mpr h) (by decide)
-- key=07433d80c6d411c602e426bb9740 cc=in act=states/assam/gazette/2023/09/20 words="31st November, 2023"
theorem cal_0796b5cadc4deb75 : ¬ (0 < 2023 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 11) :=
  fun h => absurd ((calendar 2023 11 31).mpr h) (by decide)
-- key=8a9be77f63fc41390179d056ea7d cc=lu act=acts/rmin/2002/2002-04-03-n1 words="jeudi 14 septembre 2004"
theorem wd_474b4988195e19b1 : ¬ ((0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2004 9) ∧ (byYears (2004-1) + start 2004 9 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2004 9 14 3).mpr h) (by decide)
-- key=5513a03f2d87e7c8acb7f8c0b307 cc=cd act=arretes/2003/2003-12-31-fixation-coefficients-reevaluation-applicables-bilans-clos words="31 avril 2001"
theorem cal_593a58e7d5ac6a75 : ¬ (0 < 2001 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2001 4) :=
  fun h => absurd ((calendar 2001 4 31).mpr h) (by decide)
-- key=ac82a312aa487f45a43b066bfcca cc=fr act=2018/05/arrete-2018-04-09-862973 words="lundi 18 mai 2018"
theorem wd_0a42e251a2d98741 : ¬ ((0 < 2018 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2018 5) ∧ (byYears (2018-1) + start 2018 5 + 18 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2018 5 18 0).mpr h) (by decide)
-- key=8c85854ca045f4fc4208dbb92f09 cc=fr act=2022/07/arrete-2022-07-22-082755 words="mercredi 1er novembre 2022"
theorem wd_10cd7ac0881662f8 : ¬ ((0 < 2022 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2022 11) ∧ (byYears (2022-1) + start 2022 11 + 1 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2022 11 1 2).mpr h) (by decide)
-- key=db4e3367680eaa204af2a2ddee96 cc=cr act=municipal/esparza/2020/reglamento-teletrabajo-municipalidad-de-esparza words="31 de setiembre del 2008"
theorem cal_6b4b5cb8ff8577e8 : ¬ (0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 9) :=
  fun h => absurd ((calendar 2008 9 31).mpr h) (by decide)
-- key=ac3dfe03e5a44dd00157bfea4cee cc=in act=union-territories/lakshadweep/gazette/2024/02/20/lakshadweep-2024022027 words="THURSDAY, 14 FEBRUARY, 2024"
theorem wd_2bf1a9daa333d66d : ¬ ((0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2024 2) ∧ (byYears (2024-1) + start 2024 2 + 14 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 2 14 3).mpr h) (by decide)
-- key=c632121b84f5a7af0f43bcdb1a1e cc=fr act=2024/01/arrete-2024-01-17-999411 words="jeudi 29 mars 2024"
theorem wd_85b5d63e86d63e92 : ¬ ((0 < 2024 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2024 3) ∧ (byYears (2024-1) + start 2024 3 + 29 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2024 3 29 3).mpr h) (by decide)
-- key=40f6dba10abd93fe45715a97ff7b cc=br act=acts/decreto/2017/45075 words="31 de setembro de 2024"
theorem cal_942d45b13dd86a18 : ¬ (0 < 2024 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 9) :=
  fun h => absurd ((calendar 2024 9 31).mpr h) (by decide)
-- key=c40114fb95a53ae539b6952b9488 cc=ga act=arretes/2014/03/14003-mph-sg-dgh-daejf-portant-renouvellement-de-l-autorisation words="29 février 2017"
theorem cal_d214cf326b34648d : ¬ (0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2017 2) :=
  fun h => absurd ((calendar 2017 2 29).mpr h) (by decide)
-- key=76bd4c810a830a94a37582bc7427 cc=fr act=2015/02/arrete-2015-02-19-289935 words="mercredi 18 novembre 2014"
theorem wd_ee1f373ed0c17e89 : ¬ ((0 < 2014 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2014 11) ∧ (byYears (2014-1) + start 2014 11 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2014 11 18 2).mpr h) (by decide)
-- key=cd4b9f83c651fbfdb0351250f689 cc=ar act=acts/disposition/2023/341-4c565a3b2b1a words="31 de junio de 2023"
theorem cal_2b06e4140d0bc240 : ¬ (0 < 2023 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 6) :=
  fun h => absurd ((calendar 2023 6 31).mpr h) (by decide)
-- key=ab3d0be5a47f9c6f2896cdcbf146 cc=im act=statutory-documents/2008/sd-0493-a3-lezaye-to-ramsey-road-temporary-imposition-of-30-mph-s words="Saturday 27 June 2008"
theorem wd_8fb819d6df0b70e2 : ¬ ((0 < 2008 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2008 6) ∧ (byYears (2008-1) + start 2008 6 + 27 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2008 6 27 5).mpr h) (by decide)
-- key=9d4df3b2364b366aa1fa885ff18f cc=ro act=ordin/mediu/2002/279 words="31 septembrie 2002"
theorem cal_aa11ddc041b8a14e : ¬ (0 < 2002 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2002 9) :=
  fun h => absurd ((calendar 2002 9 31).mpr h) (by decide)
-- key=47b276102afb543a1579107d5dae cc=tn act=decrets/2003/0000-0999/0186-decret-n-94-822-du-11-avril-1994-portant-determination-de/fr words="30 février 1997"
theorem cal_11a7b2385030fb96 : ¬ (0 < 1997 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1997 2) :=
  fun h => absurd ((calendar 1997 2 30).mpr h) (by decide)
-- key=c2f64d201f5b3bf6ef4fbb90546b cc=no act=for-2022-06-29-1241 words="30. februar 2024"
theorem cal_6463741992c4d14e : ¬ (0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2024 2) :=
  fun h => absurd ((calendar 2024 2 30).mpr h) (by decide)
-- key=c587c747528c215b2506a04d969b cc=fr act=2020/01/arrete-2020-01-17-439499 words="lundi 30 janvier 2020"
theorem wd_d923a292b9db5d23 : ¬ ((0 < 2020 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2020 1) ∧ (byYears (2020-1) + start 2020 1 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2020 1 30 0).mpr h) (by decide)
-- key=aa5193765c4ba51ab4ba91477b99 cc=im act=statutory-documents/2007/sd-0426-tt-motorcycle-show-order-2007 words="Monday 7 June 2007"
theorem wd_ec2525121d01a172 : ¬ ((0 < 2007 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2007 6) ∧ (byYears (2007-1) + start 2007 6 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 6 7 0).mpr h) (by decide)
-- key=4c28d73b49bb3b1a5c46f67a5dde cc=sn act=decrets/2002/decret-2002-1191 words="31 février 1970"
theorem cal_fad961964fb3d5ab : ¬ (0 < 1970 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1970 2) :=
  fun h => absurd ((calendar 1970 2 31).mpr h) (by decide)
-- key=51777e1c9aa6b0cda4fd8034e976 cc=ro act=ordin/munca/2005/73 words="31 iunie 2005"
theorem cal_1dc3370b0fee8640 : ¬ (0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 6) :=
  fun h => absurd ((calendar 2005 6 31).mpr h) (by decide)
-- key=361de951e544ba051fb1fc4f3102 cc=br act=acts/decreto/2025/58039 words="31 de novembro de 2026"
theorem cal_b4e69dd272e6cedf : ¬ (0 < 2026 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 11) :=
  fun h => absurd ((calendar 2026 11 31).mpr h) (by decide)
-- key=cd98466c2ae0c00eb870078babec cc=fr act=2020/05/arrete-2020-05-27-936967 words="jeudi 15 juillet 2020"
theorem wd_e57bbb8a83b942dc : ¬ ((0 < 2020 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2020 7) ∧ (byYears (2020-1) + start 2020 7 + 15 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 7 15 3).mpr h) (by decide)
-- key=50b8c5d852584199e238dbede586 cc=fr act=2018/12/arrete-2018-12-11-815263 words="lundi 17 janvier 2019"
theorem wd_992c46000705df3c : ¬ ((0 < 2019 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2019 1) ∧ (byYears (2019-1) + start 2019 1 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 1 17 0).mpr h) (by decide)
-- key=f879859ec3d18fc55be026c342d5 cc=be act=arrete/communaute-flamande/2000/2000036001 words="31 novembre 2000"
theorem cal_92932866eec5d4d4 : ¬ (0 < 2000 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2000 11) :=
  fun h => absurd ((calendar 2000 11 31).mpr h) (by decide)
-- key=fca9438ac6dc08f87f4860871132 cc=fr act=2013/08/arrete-2013-08-20-899841 words="mardi 2 octobre 2013"
theorem wd_169030a26319a00c : ¬ ((0 < 2013 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2013 10) ∧ (byYears (2013-1) + start 2013 10 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 10 2 1).mpr h) (by decide)
-- key=15bdfc00f63db9ee634169d654eb cc=ar act=ordenanza/2021/29218 words="31 de noviembre del 2020"
theorem cal_17772882a7aea822 : ¬ (0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 11) :=
  fun h => absurd ((calendar 2020 11 31).mpr h) (by decide)
-- key=0660fbcce8e8dc0018e28ca064ba cc=fr act=2013/02/arrete-2013-01-24-016792 words="31 novembre 2013"
theorem cal_5593dabcdef0e177 : ¬ (0 < 2013 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2013 11) :=
  fun h => absurd ((calendar 2013 11 31).mpr h) (by decide)
-- key=176d9ba56fb68b13cb025ac61974 cc=fr act=2014/01/decret-2014-55-510870 words="31 juin 2019"
theorem cal_350742142f8c4f83 : ¬ (0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 6) :=
  fun h => absurd ((calendar 2019 6 31).mpr h) (by decide)
-- key=f7de24aed01e438af99b24d41516 cc=be act=arrete/brussels-capital/2007/2007031376 words="vendredi 31 août 2008"
theorem wd_3bb6988cca0c7b1d : ¬ ((0 < 2008 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 8) ∧ (byYears (2008-1) + start 2008 8 + 31 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2008 8 31 4).mpr h) (by decide)
-- key=7d028c18f91f112b405dec140cc8 cc=sz act=subsidiary/2000/099-commission-of-enquiry-into-the-swaziland-electricity-board-n words="31st November, 2000"
theorem cal_5cac65acf487b31f : ¬ (0 < 2000 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2000 11) :=
  fun h => absurd ((calendar 2000 11 31).mpr h) (by decide)
-- key=23e21980e624032db8ad3207748e cc=in act=central/gazette/2026/01/28 words="31st September 2026"
theorem cal_29c165097bd5cf83 : ¬ (0 < 2026 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2026 9) :=
  fun h => absurd ((calendar 2026 9 31).mpr h) (by decide)
-- key=4c504c65e7ab4721738219571338 cc=be act=arrete/mobilite-transports/2003/2003014274 words="31 novembre 2003"
theorem cal_9981a6203d56387b : ¬ (0 < 2003 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 11) :=
  fun h => absurd ((calendar 2003 11 31).mpr h) (by decide)
-- key=68cf864f671f6e0e6c9fc7cc8595 cc=im act=statutory-documents/2006/sd-0277-promenade-walkway-douct-as-temporary-suspenston-of-cyclew words="Sunday 18 April 2006"
theorem wd_97e876301852420f : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 18 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2006 4 18 6).mpr h) (by decide)
-- key=0783677336a2bf6847354e5a861c cc=fr act=2016/11/arrete-2016-11-14-385630 words="vendredi 16 janvier 2017"
theorem wd_bdc7598a48e8a83c : ¬ ((0 < 2017 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2017 1) ∧ (byYears (2017-1) + start 2017 1 + 16 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2017 1 16 4).mpr h) (by decide)
-- key=c973cc0bc1d24988d06cde20f64c cc=mg act=arretes/2016/2647-2016-fixant-les-calendriers-scolaires-et-les-dates-des words="Vendredi 20 novembre 2016"
theorem wd_2a1a6d562f0826f9 : ¬ ((0 < 2016 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2016 11) ∧ (byYears (2016-1) + start 2016 11 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2016 11 20 4).mpr h) (by decide)
-- key=433e456f6dbdd47cbb37a2192df5 cc=no act=for-2004-06-01-922 words="31. juni 2027"
theorem cal_1a05d755b3937f91 : ¬ (0 < 2027 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2027 6) :=
  fun h => absurd ((calendar 2027 6 31).mpr h) (by decide)
-- key=66cc2ba2a89b24d86199552e9685 cc=bj act=decrets/2014/2014-624-chargeant-monsieur-raphael-edou-ministre-de-l words="samedi 08 septembre 2014"
theorem wd_98cf5b30245bcb83 : ¬ ((0 < 2014 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2014 9) ∧ (byYears (2014-1) + start 2014 9 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2014 9 8 5).mpr h) (by decide)
-- key=32f4c2a76a8bdd5e4badbe31ae4b cc=cd act=arretes/2022/2022-06-20-creation-parcelle-terre-usage-agricole-numero-26-238-plan words="31 juin 2021"
theorem cal_5bc821471c0ba733 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=00881255e0407668355ef27c3316 cc=dj act=decrets/2005/2005-0185-pr-mid-modalites-dorganisation-du-scrutin-portant-elect words="mardi 04 janvier 2006"
theorem wd_d6e106fab9463768 : ¬ ((0 < 2006 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2006 1) ∧ (byYears (2006-1) + start 2006 1 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2006 1 4 1).mpr h) (by decide)
-- key=7539ebf0bb4132b645eccac040f6 cc=cr act=municipal/siquirres/2019/reglamento-de-teletrabajo-en-la-municipalidad-de-siquirres words="31 de setiembre de 2008"
theorem cal_7f2209bc0e593943 : ¬ (0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2008 9) :=
  fun h => absurd ((calendar 2008 9 31).mpr h) (by decide)
-- key=b12fcbc69e7906855a38f0ac0c36 cc=it act=normativa/dpcm/2011/231 words="31 giugno 2005"
theorem cal_1cbe03308a34ae6b : ¬ (0 < 2005 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2005 6) :=
  fun h => absurd ((calendar 2005 6 31).mpr h) (by decide)
-- key=29547530627c38397b98d414f964 cc=br act=lc/2020/00157 words="31 de junho de 2003"
theorem cal_236ccdea16372bf3 : ¬ (0 < 2003 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2003 6) :=
  fun h => absurd ((calendar 2003 6 31).mpr h) (by decide)
-- key=f58397f10c4256c7e00415920910 cc=african act=acts/african-charter-maritime-security-and-safety-and-development-africa-lome-charter words="31 April 1989"
theorem cal_47b4ae91833e4de9 : ¬ (0 < 1989 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1989 4) :=
  fun h => absurd ((calendar 1989 4 31).mpr h) (by decide)
-- key=530a7d67c9cbedd31325917feb97 cc=fr act=2024/01/arrete-2024-01-08-911101 words="lundi 22 janvier 2023"
theorem wd_bf36805966dfbe06 : ¬ ((0 < 2023 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 22 ∧ 22 ≤ lengthOf 2023 1) ∧ (byYears (2023-1) + start 2023 1 + 22 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2023 1 22 0).mpr h) (by decide)
-- key=c334568251a0c506622a53364fc6 cc=fr act=2020/09/arrete-2020-09-01-302509 words="mardi 12 novembre 2020"
theorem wd_36e82fc2e6968564 : ¬ ((0 < 2020 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2020 11) ∧ (byYears (2020-1) + start 2020 11 + 12 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 11 12 1).mpr h) (by decide)
-- key=fa2451ee5cc8f7b4aa6ee9a048f0 cc=fr act=2013/02/arrete-2013-02-08-063741 words="lundi 17 juin 2012"
theorem wd_4a0d7eae3d0b06f8 : ¬ ((0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2012 6) ∧ (byYears (2012-1) + start 2012 6 + 17 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 6 17 0).mpr h) (by decide)
-- key=ed792ebf2ad92b12f6c27470a8fc cc=dj act=decrets/2017/2017-039-pr-mi-modalites-de-lorganisation-des-elections-regiona words="Samedi 08 Février 2017"
theorem wd_b4eaf0a05e6c7362 : ¬ ((0 < 2017 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2017 2) ∧ (byYears (2017-1) + start 2017 2 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2017 2 8 5).mpr h) (by decide)
-- key=abb326544dbc7d2ac30953fb4614 cc=tn act=lois/1987/047-restructuration-des-entreprises-publiques/fr words="29 février 1969"
theorem cal_e6ace886c0f016bc : ¬ (0 < 1969 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1969 2) :=
  fun h => absurd ((calendar 1969 2 29).mpr h) (by decide)
-- key=e62ad774aa0dd6fdf711b6be962d cc=ml act=decrets/2007/2007-039-portant-convocation-du-college-electoral-et words="vendredi 20 juin 2007"
theorem wd_51240d9dc6a01b2b : ¬ ((0 < 2007 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2007 6) ∧ (byYears (2007-1) + start 2007 6 + 20 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 6 20 4).mpr h) (by decide)
-- key=865bc9f25bd20f0fb0d9e88af93a cc=ro act=ordin/educatie/2007/634 words="vineri, 26 mai 2007"
theorem wd_52efb2b50fcd2046 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2007 5 26 4).mpr h) (by decide)
-- key=6822c6aca1ad31009f694e2c9282 cc=ro act=hg/2023/87 words="31 iunie 2020"
theorem cal_ab9388363910efb5 : ¬ (0 < 2020 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2020 6) :=
  fun h => absurd ((calendar 2020 6 31).mpr h) (by decide)
-- key=a531cb0283b3c259c671cd886009 cc=in act=acts words="Monday, May 30, 1979"
theorem wd_b9d54d068f081869 : ¬ ((0 < 1979 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1979 5) ∧ (byYears (1979-1) + start 1979 5 + 30 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 1979 5 30 0).mpr h) (by decide)
-- key=c91dbb11dc10e1cd16aaea96e361 cc=fr act=2001/01/reglement-2001-01-28-404521 words="mercredi 3 mars 2001"
theorem wd_6f78553b54b221cd : ¬ ((0 < 2001 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2001 3) ∧ (byYears (2001-1) + start 2001 3 + 3 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2001 3 3 2).mpr h) (by decide)
-- key=fcc194be7fde0e54e6c8c64226a0 cc=fr act=2022/11/arrete-2022-11-08-548641 words="mardi 31 mai 2023"
theorem wd_5ba90e23758923ef : ¬ ((0 < 2023 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2023 5) ∧ (byYears (2023-1) + start 2023 5 + 31 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2023 5 31 1).mpr h) (by decide)
-- key=e3c302145312e36d8a180a04adbd cc=mg act=arretes/2013/2825-2013-portant-ouverture-et-organisation-du-concours-d words="lundi 01 février 2013"
theorem wd_c406c4bad3e35539 : ¬ ((0 < 2013 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2013 2) ∧ (byYears (2013-1) + start 2013 2 + 1 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2013 2 1 0).mpr h) (by decide)
-- key=6ab6abaf896f7483d74cd0474372 cc=bi act=decrets/2021/100-240-nomination-de-l-administrateur-communal-elu-de words="Vendredi 5 mai 2022"
theorem wd_b7cd1aacce9f8cae : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 5 5 4).mpr h) (by decide)
-- key=7f2fc6b2d5b9f24243ab98873d43 cc=fr act=2009/07/arrete-2009-07-20-880676 words="Lundi 6 mai 2012"
theorem wd_f17c35f2c6161e76 : ¬ ((0 < 2012 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2012 5) ∧ (byYears (2012-1) + start 2012 5 + 6 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 5 6 0).mpr h) (by decide)
-- key=1fc8807ef96a70d7332bbf512b28 cc=zw act=subsidiary/2026/080-collective-bargaining-agreement-national-employment-council words="31st April, 2024"
theorem cal_e6dd402e4c8ed25e : ¬ (0 < 2024 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2024 4) :=
  fun h => absurd ((calendar 2024 4 31).mpr h) (by decide)
-- key=24bf65db4f263b0c2c15a1865856 cc=it act=normativa/dpr/2000/396 words="31 giugno 1912"
theorem cal_6d65f683b1a2bd92 : ¬ (0 < 1912 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1912 6) :=
  fun h => absurd ((calendar 1912 6 31).mpr h) (by decide)
-- key=341c8ef062e94aa3e38c3a21f033 cc=bi act=lois/2010/1-21-modification-de-la-loi-n-1-15-du-29-avril-2006 words="Lundi 12 Décembre 2012"
theorem wd_6e6d857e6c033650 : ¬ ((0 < 2012 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2012 12) ∧ (byYears (2012-1) + start 2012 12 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2012 12 12 0).mpr h) (by decide)
-- key=6020ca369ad883d43c8c1821baec cc=mg act=arretes/2023/33551-2023-modifiant-et-completant-certaines-dispositions-de words="Mercredi 20 février 2024"
theorem wd_8cb999c3466a53e3 : ¬ ((0 < 2024 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2024 2) ∧ (byYears (2024-1) + start 2024 2 + 20 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2024 2 20 2).mpr h) (by decide)
-- key=a6f1b1245d34830de94434b6887b cc=fr act=2015/02/arrete-2015-02-23-289820 words="31 juin 2015"
theorem cal_be3e03b75b739f2f : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=85daa91c3e6e8b123464011c3ebe cc=fr act=2013/10/arrete-2013-10-11-104524 words="mardi 9 novembre 2013"
theorem wd_e9e8e999dcfc5841 : ¬ ((0 < 2013 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 9 ∧ 9 ≤ lengthOf 2013 11) ∧ (byYears (2013-1) + start 2013 11 + 9 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 11 9 1).mpr h) (by decide)
-- key=d275dcde8a21314d576f680fbef0 cc=fr act=1999/08/arrete-1999-08-11-212099 words="samedi 8 août 1999"
theorem wd_f22ba522caf159c5 : ¬ ((0 < 1999 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 1999 8) ∧ (byYears (1999-1) + start 1999 8 + 8 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 1999 8 8 5).mpr h) (by decide)
-- key=e334e90eee06a786403eb6abdad0 cc=dj act=decisions/2001/2001-0763-pr-men-periodes-dinterruption-des-classes-pour-lannee-2 words="Samedi 30 Juin 2002"
theorem wd_6e523f7daa8b3d77 : ¬ ((0 < 2002 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 2002 6) ∧ (byYears (2002-1) + start 2002 6 + 30 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2002 6 30 5).mpr h) (by decide)
-- key=d85a82e015a427f1a3af92281199 cc=ro act=ordin/transporturi/2011/315 words="31 iunie 1999"
theorem cal_886b65d3003a4d1a : ¬ (0 < 1999 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1999 6) :=
  fun h => absurd ((calendar 1999 6 31).mpr h) (by decide)
-- key=8a4854320c5b0189fcc784584674 cc=tg act=ordonnances/1985/3-85-portant-fixation-des-dates-d-audience-pour-le-jugement-d-aff words="mercredi 16 août 1985"
theorem wd_173064d78b9d04ae : ¬ ((0 < 1985 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 1985 8) ∧ (byYears (1985-1) + start 1985 8 + 16 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 1985 8 16 2).mpr h) (by decide)
-- key=ef2301b8bbf5b47bb169858dd61b cc=fr act=2024/10/arrete-2024-10-16-395309 words="lundi 12 novembre 2024"
theorem wd_fb34de5b4c8db901 : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 12 ∧ 12 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 12 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2024 11 12 0).mpr h) (by decide)
-- key=bec81bf82f6398bccd66e92b38ec cc=it act=normativa/dpr/1951/1366 words="31 novembre 1936"
theorem cal_29afe8779efeaafd : ¬ (0 < 1936 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1936 11) :=
  fun h => absurd ((calendar 1936 11 31).mpr h) (by decide)
-- key=afeeffe98cc063756f3249260545 cc=fr act=2011/02/arrete-2011-01-28-589231 words="mardi 16 novembre 2011"
theorem wd_93fe6f8a26e6fa9a : ¬ ((0 < 2011 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 16 ∧ 16 ≤ lengthOf 2011 11) ∧ (byYears (2011-1) + start 2011 11 + 16 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 11 16 1).mpr h) (by decide)
-- key=4e9c5ff7ab6ce84ce3855d3738a8 cc=fr act=2025/05/arrete-2025-04-28-549221 words="jeudi 19 décembre 2025"
theorem wd_3628d1676e213cb4 : ¬ ((0 < 2025 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2025 12) ∧ (byYears (2025-1) + start 2025 12 + 19 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2025 12 19 3).mpr h) (by decide)
-- key=cfad4d0a3a3f33282e4f37cadfda cc=ro act=hg/2000/987 words="31 iunie 2000"
theorem cal_975f2de96baa1bf0 : ¬ (0 < 2000 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2000 6) :=
  fun h => absurd ((calendar 2000 6 31).mpr h) (by decide)
-- key=18978c5ffcea826fe976da9108cc cc=in act=states/odisha/gazette/2025/02/27 words="31st September 2016"
theorem cal_9674c972631842d8 : ¬ (0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 9) :=
  fun h => absurd ((calendar 2016 9 31).mpr h) (by decide)
-- key=843c3f0059e7cbcae06b06b15833 cc=in act=states/tamil-nadu/gazette/2013/11/27 words="WEDNESDAY, SEPTEMBER 27, 2013"
theorem wd_8781e1d7d680cdd8 : ¬ ((0 < 2013 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2013 9) ∧ (byYears (2013-1) + start 2013 9 + 27 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 9 27 2).mpr h) (by decide)
-- key=6e49264f42e5b4a82532f2a255e3 cc=nl act=acts/amsterdam/regeling/2019/regeling-2019-CVDR641449 words="31 juni 2021"
theorem cal_6c1b54c0af5696fe : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=0012cc2fc5f2c4c7c39589e7a62f cc=mg act=arretes/2022/1623-2022-portant-ouverture-d-une-enquete-administrative-de words="31 juin 2021"
theorem cal_c427ffd02cdae246 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=fa3eb19561fd8c47c989bd3a72e9 cc=at act=bundesgesetze/1977/alvg words="31. Juni 2018"
theorem cal_e2950fbdd520d73c : ¬ (0 < 2018 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2018 6) :=
  fun h => absurd ((calendar 2018 6 31).mpr h) (by decide)
-- key=7638710649da1b3115fd349ae7ca cc=in act=states/jharkhand/gazette/2018/08/21 words="Thursday, 17th August, 2018"
theorem wd_805ba643c93e6b13 : ¬ ((0 < 2018 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 17 ∧ 17 ≤ lengthOf 2018 8) ∧ (byYears (2018-1) + start 2018 8 + 17 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2018 8 17 3).mpr h) (by decide)
-- key=00fb7f0c952093edf9dd3657163c cc=br act=lei/1952/lei-1722-de-1952 words="31 de fevereiro de 1947"
theorem cal_c3222073848c0b2d : ¬ (0 < 1947 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1947 2) :=
  fun h => absurd ((calendar 1947 2 31).mpr h) (by decide)
-- key=25493487b2b8522ddb3bc28a0377 cc=fr act=2013/08/arrete-2013-07-23-792652 words="mercredi 19 novembre 2013"
theorem wd_60ab4278c1b6c58c : ¬ ((0 < 2013 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2013 11) ∧ (byYears (2013-1) + start 2013 11 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2013 11 19 2).mpr h) (by decide)
-- key=6bac78212eabfa2e5588bb5b4ec1 cc=ro act=hg/1999/394 words="30 februarie 1990"
theorem cal_cd36af172b15486f : ¬ (0 < 1990 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 30 ∧ 30 ≤ lengthOf 1990 2) :=
  fun h => absurd ((calendar 1990 2 30).mpr h) (by decide)
-- key=3cdfef9c1686fbdcd73339cbd52f cc=be act=arrete/brussels-capital/2001/2001031351 words="dimanche 31 août 2002"
theorem wd_8f4db42526218fe1 : ¬ ((0 < 2002 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2002 8) ∧ (byYears (2002-1) + start 2002 8 + 31 - 1) % 7 = 6) :=
  fun h => absurd ((weekday 2002 8 31 6).mpr h) (by decide)
-- key=33f2dad7f2525c79be58a98c0d69 cc=fr act=2016/02/arrete-2016-02-17-101313 words="vendredi 15 avril 2015"
theorem wd_c4446a982dc7876a : ¬ ((0 < 2015 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 2015 4) ∧ (byYears (2015-1) + start 2015 4 + 15 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2015 4 15 4).mpr h) (by decide)
-- key=2d5b0e970f19b10730d96e682bf7 cc=fr act=2014/06/arrete-2014-05-28-009876 words="mardi 2 juillet 2014"
theorem wd_6ad368978e960e86 : ¬ ((0 < 2014 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2014 7) ∧ (byYears (2014-1) + start 2014 7 + 2 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2014 7 2 1).mpr h) (by decide)
-- key=a8782de22bcce4781fbc5506b13c cc=nl act=acts/s-gravenhage/regeling/undated/regeling-2026-CVDR758905 words="31 april 2030"
theorem cal_db440ef29f402907 : ¬ (0 < 2030 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2030 4) :=
  fun h => absurd ((calendar 2030 4 31).mpr h) (by decide)
-- key=60bb1ab84db6ee8c00651db89200 cc=lc act=statutory-instruments/2007/166-national-development-corporation-derriere-morne-1-vieux-for words="29th February, 2006"
theorem cal_72634a2a558a462c : ¬ (0 < 2006 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2006 2) :=
  fun h => absurd ((calendar 2006 2 29).mpr h) (by decide)
-- key=1fa160dd6ae3bb1a710a1c1e7b0c cc=fr act=2014/01/arrete-2013-12-20-425011 words="mardi 14 janvier 2013"
theorem wd_d496c2cb025716df : ¬ ((0 < 2013 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2013 1) ∧ (byYears (2013-1) + start 2013 1 + 14 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 1 14 1).mpr h) (by decide)
-- key=9515bca144d490456e24700f6100 cc=be act=arrete/emploi-travail-affaires-sociales-sante-publique-/2000/2000022425 words="samedi 4 août 2000"
theorem wd_179fb0fa95bfc0f9 : ¬ ((0 < 2000 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2000 8) ∧ (byYears (2000-1) + start 2000 8 + 4 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2000 8 4 5).mpr h) (by decide)
-- key=cd428aca56772217f2f046e77b4e cc=pe act=ordenanza-regional-475-2020-grp-cr words="29 de febrero de 2021"
theorem cal_8a275d0105189cb1 : ¬ (0 < 2021 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2021 2) :=
  fun h => absurd ((calendar 2021 2 29).mpr h) (by decide)
-- key=16cbf4c0b9c607988901fc014627 cc=mg act=arretes/2021/11563-2021-fixant-l-organisation-de-l-election-des-membres words="mardi 07 juin 2021"
theorem wd_923553af3e19a1e1 : ¬ ((0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2021 6) ∧ (byYears (2021-1) + start 2021 6 + 7 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2021 6 7 1).mpr h) (by decide)
-- key=7f00700166ad2cd6a5d9dd2997b0 cc=fr act=2009/07/arrete-2009-07-20-880676 words="Vendredi 4 juillet 2013"
theorem wd_9f0fb15c5c386a25 : ¬ ((0 < 2013 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2013 7) ∧ (byYears (2013-1) + start 2013 7 + 4 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2013 7 4 4).mpr h) (by decide)
-- key=8eed36c4b753cddd3178df2ceaf7 cc=fr act=1999/12/arrete-1999-12-07-213488 words="vendredi 23 décembre 1999"
theorem wd_73f221cd284328ce : ¬ ((0 < 1999 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 1999 12) ∧ (byYears (1999-1) + start 1999 12 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 1999 12 23 4).mpr h) (by decide)
-- key=e0c754f0de2b4c1dd3ee5ab8a423 cc=fj act=regulation/2014/maritime-stcw-convention words="31 February 2015"
theorem cal_13b7cbe49bb6dbb1 : ¬ (0 < 2015 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 2) :=
  fun h => absurd ((calendar 2015 2 31).mpr h) (by decide)
-- key=e7815919766cef2accb85bfef717 cc=im act=statutory-documents/2007/sd-0422-borough-of-douglas-promenade-walkway-temporary-closure-no words="Tuesday 19 May 2007"
theorem wd_5ac964c45b32916e : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 19 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2007 5 19 1).mpr h) (by decide)
-- key=df9c9f0011de6cb09b9ccbe5e5ce cc=fr act=2014/04/arrete-2014-04-03-823835 words="mardi 10 juin 2013"
theorem wd_50bb5bb0b3ee64d5 : ¬ ((0 < 2013 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2013 6) ∧ (byYears (2013-1) + start 2013 6 + 10 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2013 6 10 1).mpr h) (by decide)
-- key=726f92720dedf666fb3fe2561e21 cc=fr act=textes/arrete/2026/arrete-2026-01-02-349366 words="vendredi 25 avril 2026"
theorem wd_ed28ea930932e038 : ¬ ((0 < 2026 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2026 4) ∧ (byYears (2026-1) + start 2026 4 + 25 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2026 4 25 4).mpr h) (by decide)
-- key=e5640d051796aae72a924da286ff cc=cd act=arretes/2003/2003-10-30-convocation-conseil-superieur-magistrature words="mardi 10 décembre 2003"
theorem wd_ff629d35fd1b1418 : ¬ ((0 < 2003 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2003 12) ∧ (byYears (2003-1) + start 2003 12 + 10 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2003 12 10 1).mpr h) (by decide)
-- key=fa9205d3013a4952c59722dad6be cc=fr act=2021/04/arrete-2021-04-08-343927 words="mercredi 8 juillet 2021"
theorem wd_4260cd0057f7d426 : ¬ ((0 < 2021 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2021 7) ∧ (byYears (2021-1) + start 2021 7 + 8 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2021 7 8 2).mpr h) (by decide)
-- key=9f524db206fff83e76fe035cf3d1 cc=mg act=arretes/2006/20033-2006-fixant-les-dates-des-examens-et-concours-relevant words="lundi 07 janvier 2007"
theorem wd_f9d253fdc6c09b04 : ¬ ((0 < 2007 ∧ 1 ≤ 1 ∧ 1 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2007 1) ∧ (byYears (2007-1) + start 2007 1 + 7 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 1 7 0).mpr h) (by decide)
-- key=fcf5c3a5aec295084db660cab2db cc=ro act=ordin/finante/1995/1261 words="joi, 20 iunie 1995"
theorem wd_092af93a0efb2289 : ¬ ((0 < 1995 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 1995 6) ∧ (byYears (1995-1) + start 1995 6 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 1995 6 20 3).mpr h) (by decide)
-- key=794aef5f92c7ffecf6b3308ce6b0 cc=bj act=decrets/2010/2010-201-chargeant-monsieur-gregoire-akofodji-ministre-de words="jeudi 20 mars 2010"
theorem wd_e820e8b9b6af666d : ¬ ((0 < 2010 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2010 3) ∧ (byYears (2010-1) + start 2010 3 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2010 3 20 3).mpr h) (by decide)
-- key=4e2575679379cd3607e21902d7a3 cc=fr act=2019/03/reglement-2019-03-13-224421 words="lundi 14 mars 2019"
theorem wd_1ecf1aed20d1576f : ¬ ((0 < 2019 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 14 ∧ 14 ≤ lengthOf 2019 3) ∧ (byYears (2019-1) + start 2019 3 + 14 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2019 3 14 0).mpr h) (by decide)
-- key=a8f32a04c233bbf755faea37c6c0 cc=fr act=textes/arrete/2026/arrete-2026-01-02-349366 words="jeudi 10 juillet 2026"
theorem wd_4b254aaf40741cc1 : ¬ ((0 < 2026 ∧ 1 ≤ 7 ∧ 7 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2026 7) ∧ (byYears (2026-1) + start 2026 7 + 10 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2026 7 10 3).mpr h) (by decide)
-- key=d71620a3720298d73a246aaf65dd cc=fr act=2008/03/arrete-2008-03-19-389916 words="mardi 4 avril 2008"
theorem wd_d999c610fafc8c5b : ¬ ((0 < 2008 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 4 ∧ 4 ≤ lengthOf 2008 4) ∧ (byYears (2008-1) + start 2008 4 + 4 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2008 4 4 1).mpr h) (by decide)
-- key=176a2ec23cbf038d2b23330c8b66 cc=fr act=2015/12/decret-2015-1877-740740 words="31 novembre 2017"
theorem cal_fbe0c82b69f38cf1 : ¬ (0 < 2017 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2017 11) :=
  fun h => absurd ((calendar 2017 11 31).mpr h) (by decide)
-- key=2c6d3ead4a5346ba5e1adb5d1188 cc=bi act=ordonnances/2021/610/610-1189-calendrier-academique-2021-2022-de-l-universite words="Vendredi 5 mai 2022"
theorem wd_1c09dc9ae8410764 : ¬ ((0 < 2022 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2022 5) ∧ (byYears (2022-1) + start 2022 5 + 5 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2022 5 5 4).mpr h) (by decide)
-- key=0e00b7437d1aaa9ba45f8661663d cc=in act=union-territories/lakshadweep/gazette/2021/03/03/lakshadweep-2021030317 words="TUESDAY, 1st OCTOBER, 2020"
theorem wd_a7b38db856161ff0 : ¬ ((0 < 2020 ∧ 1 ≤ 10 ∧ 10 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2020 10) ∧ (byYears (2020-1) + start 2020 10 + 1 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2020 10 1 1).mpr h) (by decide)
-- key=044f4957b0d35144f4a0fd4a8fac cc=fr act=2014/04/arrete-2014-03-25-814514 words="jeudi 6 juin 2014"
theorem wd_069c4ee613672dff : ¬ ((0 < 2014 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2014 6) ∧ (byYears (2014-1) + start 2014 6 + 6 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2014 6 6 3).mpr h) (by decide)
-- key=79e2712f79446bdfb8da26237220 cc=mc act=arretes-ministeriels/2025/2025-192-reglementant-l-acces-aux-debits-de-boissons-et words="lundi 25 mai 2025"
theorem wd_006d7bec38feccbb : ¬ ((0 < 2025 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2025 5) ∧ (byYears (2025-1) + start 2025 5 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 5 25 0).mpr h) (by decide)
-- key=c65a925f3efaed827eb1a4d2ab7d cc=fr act=2013/02/arrete-2013-02-08-063741 words="mercredi 19 juin 2012"
theorem wd_f74fece8c2a2ecf5 : ¬ ((0 < 2012 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 19 ∧ 19 ≤ lengthOf 2012 6) ∧ (byYears (2012-1) + start 2012 6 + 19 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2012 6 19 2).mpr h) (by decide)
-- key=a006326fef3986b1efa04b8d3932 cc=mg act=arretes/2020/21864-2020-fixant-les-calendriers-scolaires-2020-2021 words="Vendredi 23 décembre 2020"
theorem wd_df2570423aad577d : ¬ ((0 < 2020 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 23 ∧ 23 ≤ lengthOf 2020 12) ∧ (byYears (2020-1) + start 2020 12 + 23 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 12 23 4).mpr h) (by decide)
-- key=6b8ace8a8d07c975614b358df326 cc=fr act=2013/11/decision-2013-09-09-224827 words="29 février 2010"
theorem cal_39ac905604465695 : ¬ (0 < 2010 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2010 2) :=
  fun h => absurd ((calendar 2010 2 29).mpr h) (by decide)
-- key=b2e71968a2e1e81c0e563de5aec9 cc=fr act=2021/05/arrete-2021-04-02-473763 words="vendredi 2 septembre 2021"
theorem wd_bae3908dda0f7ce3 : ¬ ((0 < 2021 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2021 9) ∧ (byYears (2021-1) + start 2021 9 + 2 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2021 9 2 4).mpr h) (by decide)
-- key=1f88ed8207d9e51d371bdf87729e cc=fr act=2025/02/arrete-2025-01-30-107822 words="lundi 11 février 2025"
theorem wd_8109832c26518cb1 : ¬ ((0 < 2025 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 11 ∧ 11 ≤ lengthOf 2025 2) ∧ (byYears (2025-1) + start 2025 2 + 11 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2025 2 11 0).mpr h) (by decide)
-- key=63d2744a10c1579875fca12869df cc=fr act=2020/01/arrete-2019-12-20-772228 words="jeudi 20 mars 2020"
theorem wd_81587a43f4becfc8 : ¬ ((0 < 2020 ∧ 1 ≤ 3 ∧ 3 ≤ 12 ∧ 1 ≤ 20 ∧ 20 ≤ lengthOf 2020 3) ∧ (byYears (2020-1) + start 2020 3 + 20 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2020 3 20 3).mpr h) (by decide)
-- key=374b3f7692b702e05bf3a1658a2a cc=fr act=2015/07/arrete-2015-06-23-824342 words="mardi 8 septembre 2016"
theorem wd_13c28a74123f74de : ¬ ((0 < 2016 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 8 ∧ 8 ≤ lengthOf 2016 9) ∧ (byYears (2016-1) + start 2016 9 + 8 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2016 9 8 1).mpr h) (by decide)
-- key=3359cbb92a2c10e361076393b7c2 cc=bj act=decrets/2013/2013-140-portant-creation-attributions-organisation-et words="mercredi 06 décembre 2007"
theorem wd_b5b53aa47eb2e6bc : ¬ ((0 < 2007 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 6 ∧ 6 ≤ lengthOf 2007 12) ∧ (byYears (2007-1) + start 2007 12 + 6 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2007 12 6 2).mpr h) (by decide)
-- key=0a43a193a39c9f16d70c9b98d546 cc=tn act=decrets/2008/4000-4999/4068-fixation-de-l-augmentation-globale-des-montants-de-l/fr words="31 juin 2006"
theorem cal_095c4dc849a931dd : ¬ (0 < 2006 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2006 6) :=
  fun h => absurd ((calendar 2006 6 31).mpr h) (by decide)
-- key=813b0956dbf7ccb38d1b95472a3f cc=bb act=subsidiary/2014/053-statutory-instrument-2014-53/text words="Saturday, 1st August, 2014"
theorem wd_d145c10081ace610 : ¬ ((0 < 2014 ∧ 1 ≤ 8 ∧ 8 ≤ 12 ∧ 1 ≤ 1 ∧ 1 ≤ lengthOf 2014 8) ∧ (byYears (2014-1) + start 2014 8 + 1 - 1) % 7 = 5) :=
  fun h => absurd ((weekday 2014 8 1 5).mpr h) (by decide)
-- key=e4ef3c723aa3ec535748bd3114e8 cc=tg act=decisions/2025/127-25-anac-dg-portant-amendement-du-reglement-aeronautique-national-togola words="31 juin 2015"
theorem cal_371af0aa26eccbe3 : ¬ (0 < 2015 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2015 6) :=
  fun h => absurd ((calendar 2015 6 31).mpr h) (by decide)
-- key=f95dba1cd441bdb483b2b15bdc69 cc=ro act=ordin/mediu/2016/389 words="31 iunie 2016"
theorem cal_39558401bf61feb2 : ¬ (0 < 2016 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2016 6) :=
  fun h => absurd ((calendar 2016 6 31).mpr h) (by decide)
-- key=060fa7edb8975bb8c8d0ac15d521 cc=fr act=2008/07/arrete-2008-07-21-246206 words="jeudi 27 septembre 2008"
theorem wd_202758377047ec6a : ¬ ((0 < 2008 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 27 ∧ 27 ≤ lengthOf 2008 9) ∧ (byYears (2008-1) + start 2008 9 + 27 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2008 9 27 3).mpr h) (by decide)
-- key=e94ba9361b6a0af10e48ef39ccdf cc=fr act=2004/08/arrete-2004-07-16-235460 words="29 février 1978"
theorem cal_40dc94b75c5110b3 : ¬ (0 < 1978 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1978 2) :=
  fun h => absurd ((calendar 1978 2 29).mpr h) (by decide)
-- key=df36034687c49c41db4495d3e8d9 cc=fr act=2016/04/reglement-2016-04-14-396574 words="mercredi 18 avril 2016"
theorem wd_ff683de688116fcd : ¬ ((0 < 2016 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 18 ∧ 18 ≤ lengthOf 2016 4) ∧ (byYears (2016-1) + start 2016 4 + 18 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2016 4 18 2).mpr h) (by decide)
-- key=b619a99ea4f107509ef0cdd1c9dd cc=br act=lei/1982/lei-7052-de-1982 words="29 de fevereiro de 1967"
theorem cal_2e17fa8e5091a690 : ¬ (0 < 1967 ∧ 1 ≤ 2 ∧ 2 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 1967 2) :=
  fun h => absurd ((calendar 1967 2 29).mpr h) (by decide)
-- key=d002631a0d88275188d3d38cf117 cc=fr act=2015/12/arrete-2015-12-11-638405 words="jeudi 10 juin 2016"
theorem wd_ba393ccf0fa74f32 : ¬ ((0 < 2016 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 10 ∧ 10 ≤ lengthOf 2016 6) ∧ (byYears (2016-1) + start 2016 6 + 10 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2016 6 10 3).mpr h) (by decide)
-- key=f9865bd3106537540a52db01d25a cc=fr act=2006/09/arrete-2006-09-05-271999 words="lundi 29 mai 2007"
theorem wd_1aab08065b596e26 : ¬ ((0 < 2007 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 29 ∧ 29 ≤ lengthOf 2007 5) ∧ (byYears (2007-1) + start 2007 5 + 29 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2007 5 29 0).mpr h) (by decide)
-- key=928a41e8c49c16126324e5f3a0b7 cc=bi act=decrets/2021/100-240-nomination-de-l-administrateur-communal-elu-de words="Lundi 21 juin 2022"
theorem wd_60782b2e74fb6cdc : ¬ ((0 < 2022 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2022 6) ∧ (byYears (2022-1) + start 2022 6 + 21 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2022 6 21 0).mpr h) (by decide)
-- key=cf5c61028bdf0592fd40335b1f44 cc=fr act=2009/01/arrete-2008-12-23-020486 words="lundi 2 juin 2009"
theorem wd_30a2656411d6a61f : ¬ ((0 < 2009 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 2 ∧ 2 ≤ lengthOf 2009 6) ∧ (byYears (2009-1) + start 2009 6 + 2 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2009 6 2 0).mpr h) (by decide)
-- key=0910d1779f4bb1395521bd628cc4 cc=fr act=textes/arrete/1998/arrete-1998-04-14-947670 words="31 septembre 2004"
theorem cal_aad734ae6ba09e8e : ¬ (0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2004 9) :=
  fun h => absurd ((calendar 2004 9 31).mpr h) (by decide)
-- key=e61ad2e426b38b71fb5043d34509 cc=sn act=decrets/2011/decret-2011-1463 words="31 novembre 1970"
theorem cal_dca0182878d840e1 : ¬ (0 < 1970 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1970 11) :=
  fun h => absurd ((calendar 1970 11 31).mpr h) (by decide)
-- key=ea3305f9dca3bf87aeb564ae1679 cc=be act=arrete/region-wallonne/1999/1999027251 words="31 septembre 1997"
theorem cal_3f72b65fa8757bb6 : ¬ (0 < 1997 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1997 9) :=
  fun h => absurd ((calendar 1997 9 31).mpr h) (by decide)
-- key=d8e5b5fb89d0cbacce238bf61cde cc=fr act=2024/12/arrete-2024-11-29-690981 words="mercredi 5 juin 2025"
theorem wd_ba3017da0307a949 : ¬ ((0 < 2025 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 5 ∧ 5 ≤ lengthOf 2025 6) ∧ (byYears (2025-1) + start 2025 6 + 5 - 1) % 7 = 2) :=
  fun h => absurd ((weekday 2025 6 5 2).mpr h) (by decide)
-- key=0077a48966ca4ba78bf11f81252b cc=fr act=2015/04/arrete-2015-04-02-464694 words="mardi 13 mai 2015"
theorem wd_3f6233466cd107b4 : ¬ ((0 < 2015 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 13 ∧ 13 ≤ lengthOf 2015 5) ∧ (byYears (2015-1) + start 2015 5 + 13 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2015 5 13 1).mpr h) (by decide)
-- key=d006a8d57ee66f44a2eb45d2e14e cc=fr act=2004/08/arrete-2004-08-18-805193 words="mardi 24 septembre 2004"
theorem wd_e82e4ee52205b719 : ¬ ((0 < 2004 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 24 ∧ 24 ≤ lengthOf 2004 9) ∧ (byYears (2004-1) + start 2004 9 + 24 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2004 9 24 1).mpr h) (by decide)
-- key=3284d2e44f93d2161aa0e310f7b4 cc=mg act=arretes/2009/50395-2009-fixant-les-dates-des-examens-et-concours-relevant words="Lundi 25 Avril 2010"
theorem wd_b213fc32a6683d8a : ¬ ((0 < 2010 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2010 4) ∧ (byYears (2010-1) + start 2010 4 + 25 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2010 4 25 0).mpr h) (by decide)
-- key=eafd2cbaf02aa6678c5edeee11ac cc=ro act=hg/2009/559 words="31 septembrie 2002"
theorem cal_371f2c41c8da8d16 : ¬ (0 < 2002 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2002 9) :=
  fun h => absurd ((calendar 2002 9 31).mpr h) (by decide)
-- key=b9c71ac1c64a3c9490d5b0d7af2c cc=fr act=2020/02/arrete-2020-02-03-559206 words="vendredi 7 mai 2020"
theorem wd_f681ec778597a9c4 : ¬ ((0 < 2020 ∧ 1 ≤ 5 ∧ 5 ≤ 12 ∧ 1 ≤ 7 ∧ 7 ≤ lengthOf 2020 5) ∧ (byYears (2020-1) + start 2020 5 + 7 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2020 5 7 4).mpr h) (by decide)
-- key=83e70af56f080e522d0b3010dfc7 cc=sn act=decrets/2007/decret-20067 words="31 juin 1970"
theorem cal_d338b8700a459cfa : ¬ (0 < 1970 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1970 6) :=
  fun h => absurd ((calendar 1970 6 31).mpr h) (by decide)
-- key=be26282af58046af94fa6ba1e467 cc=fr act=textes/arrete/2026/arrete-2026-07-30-598772 words="lundi 3 décembre 2026"
theorem wd_ad320457652df652 : ¬ ((0 < 2026 ∧ 1 ≤ 12 ∧ 12 ≤ 12 ∧ 1 ≤ 3 ∧ 3 ≤ lengthOf 2026 12) ∧ (byYears (2026-1) + start 2026 12 + 3 - 1) % 7 = 0) :=
  fun h => absurd ((weekday 2026 12 3 0).mpr h) (by decide)
-- key=da91558bbbf866c5be59c5281b24 cc=esa act=acts/169-20-COL words="31 June 2021"
theorem cal_33a7b3027e464a51 : ¬ (0 < 2021 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2021 6) :=
  fun h => absurd ((calendar 2021 6 31).mpr h) (by decide)
-- key=976586923931af82e09520c88809 cc=lu act=loi/1993/10/07/n1 words="31 avril 1990"
theorem cal_34b049daff35005d : ¬ (0 < 1990 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1990 4) :=
  fun h => absurd ((calendar 1990 4 31).mpr h) (by decide)
-- key=6307f23eb29135787adce6b4f5ee cc=dj act=decisions/1970/70-1304-sg-esj-periodes-dinterruption-des-classes-pour-lannee-s words="mardi 15 avril 1971"
theorem wd_19e6c4154410c148 : ¬ ((0 < 1971 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 15 ∧ 15 ≤ lengthOf 1971 4) ∧ (byYears (1971-1) + start 1971 4 + 15 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 1971 4 15 1).mpr h) (by decide)
-- key=01cadbb0dfc02d1a3a593813d840 cc=fr act=2006/06/decision-2006-0475-460172 words="jeudi 25 avril 2006"
theorem wd_421b546a0e6b5158 : ¬ ((0 < 2006 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 25 ∧ 25 ≤ lengthOf 2006 4) ∧ (byYears (2006-1) + start 2006 4 + 25 - 1) % 7 = 3) :=
  fun h => absurd ((weekday 2006 4 25 3).mpr h) (by decide)
-- key=833a4585b7db8ca34b3ff075c12d cc=nl act=acts/regeling/2017/regeling-2017-CVDR607212 words="31 juni 2019"
theorem cal_aa4b819ab4abf8ea : ¬ (0 < 2019 ∧ 1 ≤ 6 ∧ 6 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2019 6) :=
  fun h => absurd ((calendar 2019 6 31).mpr h) (by decide)
-- key=a224f772472f92a8c802a89c76bf cc=fr act=2011/01/arrete-2010-12-15-336598 words="mardi 21 avril 2011"
theorem wd_532717c5dbe7b7c9 : ¬ ((0 < 2011 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 21 ∧ 21 ≤ lengthOf 2011 4) ∧ (byYears (2011-1) + start 2011 4 + 21 - 1) % 7 = 1) :=
  fun h => absurd ((weekday 2011 4 21 1).mpr h) (by decide)
-- key=b1a9660f24072e38e7976992b04f cc=ar act=ley-11660 words="31 de Abril de 1933"
theorem cal_7c79050ded363735 : ¬ (0 < 1933 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1933 4) :=
  fun h => absurd ((calendar 1933 4 31).mpr h) (by decide)
-- key=96012e169d8dfeb825b575da670d cc=fr act=2024/09/arrete-2024-09-24-279570 words="vendredi 26 novembre 2024"
theorem wd_53b8d29ed912a39d : ¬ ((0 < 2024 ∧ 1 ≤ 11 ∧ 11 ≤ 12 ∧ 1 ≤ 26 ∧ 26 ≤ lengthOf 2024 11) ∧ (byYears (2024-1) + start 2024 11 + 26 - 1) % 7 = 4) :=
  fun h => absurd ((weekday 2024 11 26 4).mpr h) (by decide)
-- key=cbe098d77148d71dbab1e128d5f4 cc=fr act=textes/arrete/2004/arrete-2004-12-30-009039 words="31 septembre 1989"
theorem cal_498be1e4d99947fe : ¬ (0 < 1989 ∧ 1 ≤ 9 ∧ 9 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 1989 9) :=
  fun h => absurd ((calendar 1989 9 31).mpr h) (by decide)
-- key=cd2c961d2ecef46de5fcb7d67ccd cc=lc act=statutory-instruments/2006/096-tourism-incentives-harmony-estates-limited-and-eurobbean-fo words="31st April 2007"
theorem cal_9078b51d9012372d : ¬ (0 < 2007 ∧ 1 ≤ 4 ∧ 4 ≤ 12 ∧ 1 ≤ 31 ∧ 31 ≤ lengthOf 2007 4) :=
  fun h => absurd ((calendar 2007 4 31).mpr h) (by decide)
end FY.D01
