import Nationality.National
namespace Natl

-- r1_ar: Argentina | argentina-law/ley-346/texto.md (Ley 346 de Ciudadanía, texto actualizado InfoLEG 2025-06-07, as amended by Decreto 366/2025); argentina-law/constitucion/art-075.md (art 75 inc 12) | https://www.argentina.gob.ar/normativa/nacional/48854/actualizacion
--   Ley 346 art 1 inc 1: born_in_X
--   Ley 346 art 1 inc 2: not born_in_X and ((M_nat and M_born_X) or (F_nat and F_born_X))
def r1_ar : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, false, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩]⟩
-- r1_bb: Barbados | barbados-law/constitution/sec-004.md, sec-005.md, sec-010.md (Constitution Chapter II); barbados-law/revised-laws/cap-186-barbados-citizenship/sec-004.md (Barbados Citizenship Act Cap 186, OCR text) | 
--   Const s4: born_in_X
--   Const s5(1); s10(2): not born_in_X and ((married and F_nat and not F_desc_abroad) or (not married and M_nat and not M_desc_abroad))
--   Const s5(2): not born_in_X and ((M_nat and M_born_X) or (F_nat and F_born_X))
--   Act Cap 186 s4(1): born_in_X and M_nat and otherwise_stateless
--   Act Cap 186 s4(1): foundling and M_nat and otherwise_stateless
def r1_bb : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.conj (.atom .mNat) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.atom .foundling) (.conj (.atom .mNat) (.atom .otherwise)))⟩]⟩
-- r1_bh: Bahrain | bahrain-law/المراسيم-بقوانين/1989/12.md (Decree-Law 12/1989 substituting arts 4, 5, 6/4 of the Bahraini Nationality Law 1963); base 1963 law not held; Law 21/2014 checked (amends arts 8-11 only) | https://www.lloc.gov.bh/Legislation/HTM/L1289
--   art 4(a) (as substituted 1989): F_nat
--   art 4(b): M_nat and (not F_known or not paternity)
--   art 5: born_in_X and not M_known and not F_known
--   art 5: foundling
--   art 6/4 (as substituted 1989): F_nat
def r1_bh : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .mNat) (.disj (.neg (.atom .fKnown)) (.neg (.atom .paternity))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩]⟩
-- r1_br: Brazil | brazil-law/constituicao/art-012.md (Constitution 1988 art 12, I) | https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm
--   art 12, I, a: born_in_X
--   art 12, I, c: not born_in_X and (M_nat or F_nat) and registered
def r1_br : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩]⟩
-- r1_bs: The Bahamas | bahamas-law/constitution/schedule/art-006.md..art-014.md (Constitution, Chapter II); bahamas-law/acts/1973/018-bahamas-nationality (Bahamas Nationality Act, section headings checked) | 
--   Const art 6: born_in_X and (M_nat or F_nat)
--   Const art 8; art 14(1): not born_in_X and married and F_nat and not F_desc_abroad
--   Const art 14(1): not born_in_X and not married and M_nat and not M_desc_abroad
def r1_bs : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .mDescAbroad)))))⟩]⟩
-- r1_cn: China | china-law/法律/国籍法/第004条.md, 第005条.md, 第006条.md (Nationality Law of the PRC 1980) | 
--   art 4: born_in_X and (M_nat or F_nat)
--   art 5: not born_in_X and (M_nat or F_nat) and otherwise_stateless
--   art 5: not born_in_X and ((M_nat and M_res and not F_nat) or (F_nat and F_res and not M_nat) or (M_nat and F_nat and M_res and F_res))
--   art 6: born_in_X and M_stateless and F_stateless and (M_res or F_res)
def r1_cn : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.conj (.atom .mRes) (.neg (.conj (.atom .fNat) (.atom .paternity))))) (.disj (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .fRes) (.neg (.atom .mNat)))) (.conj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .mRes) (.atom .fRes)))))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.conj (.atom .mStateless) (.conj (.atom .fStateless) (.disj (.atom .mRes) (.atom .fRes)))))⟩]⟩
-- r1_co: Colombia | colombia-law/constitution/constitucion/art-096.md (Constitution 1991 art 96) | 
--   art 96(1)(a): born_in_X and (M_nat or F_nat or M_born_X or F_born_X or M_res or F_res)
--   art 96(1)(b): not born_in_X and (M_nat or F_nat) and registered
def r1_co : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mBornX) (.disj (.atom .fBornX) (.disj (.atom .mRes) (.atom .fRes)))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩]⟩
-- r1_de: Germany | germany-law/bund/gesetze/stag/0004.md (Staatsangehörigkeitsgesetz § 4, current) | https://www.gesetze-im-internet.de/stag/__4.html
--   § 4(1): born_in_X and (M_nat or (F_nat and paternity))
--   § 4(1), § 4(4) S.1: not born_in_X and ((M_nat and not M_desc_abroad) or (F_nat and paternity and not F_desc_abroad))
--   § 4(4) S.2: not born_in_X and (M_nat or (F_nat and paternity)) and (registered or otherwise_stateless)
--   § 4(2): foundling
--   § 4(3): born_in_X and (M_res or F_res)
def r1_de : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .paternity) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity)))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity))) (.disj (.atom .registered) (.atom .otherwise))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mRes) (.atom .fRes)))⟩]⟩
-- r1_eg: Egypt | egypt-law/قوانين/2004/154-قانون-بتعديل-بعض-أحكام-القانون-رقم-26-لسنة-1975-بشأن-الجنسية-المصرية/نص.md (Law 154/2004 replacing art 2 of Nationality Law 26/1975; base law not held); egypt-law/قوانين/2014/0-دستور-جمهورية-مصر-العربية/مادة-006.md (Constitution 2014 art 6) | 
--   Law 26/1975 art 2(1) as replaced 2004; Const art 6: M_nat or F_nat
--   art 2(2): born_in_X and not M_known and not F_known
--   art 2(2): foundling
def r1_eg : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_es: Spain | spain-law/estatal/real-decreto/1889/BOE-A-1889-4763/art17.md (Código Civil art 17, as amended by Ley 18/1990) | https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763
--   art 17.1 a): M_nat or F_nat
--   art 17.1 b): born_in_X and (M_born_X or F_born_X)
--   art 17.1 c): born_in_X and ((M_stateless and F_stateless) or otherwise_stateless)
--   art 17.1 d): born_in_X and not M_known and not F_known
--   art 17.1 d): foundling
def r1_es : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_fr: France | france-law/codes/code-civil/18.md, 18-1.md, 19.md, 19-1.md, 19-2.md, 19-3.md, 19-4.md, 20.md, 20-1.md (Code civil) | https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070721
--   art 18: M_nat or F_nat
--   art 19: born_in_X and not M_known and not F_known
--   art 19-2: foundling
--   art 19-1: born_in_X and ((M_stateless and F_stateless) or otherwise_stateless)
--   art 19-3: born_in_X and (M_born_X or F_born_X)
def r1_fr : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩]⟩
-- r1_gb: United Kingdom | united-kingdom-law/ukpga/1981/61/section/1.md, 2.md (British Nationality Act 1981 ss1-2) | https://www.legislation.gov.uk/ukpga/1981/61
--   s1(1): born_in_X and (M_nat or F_nat or M_res or F_res)
--   s1(2): foundling
--   s2(1)(a): not born_in_X and ((M_nat and not M_desc_abroad) or (F_nat and not F_desc_abroad))
def r1_gb : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes)))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))))⟩]⟩
-- r1_ie: Ireland | ireland-law/acts/1956/26-irish-nationality-and-citizenship-act-1956/section-6.md, section-6A.md, section-7.md, section-10.md (Irish Nationality and Citizenship Act 1956 as amended) | https://www.irishstatutebook.ie/eli/1956/act/26/enacted/en/html
--   s7(1), s7(3): (M_nat or F_nat) and (born_in_X or (M_nat and M_born_X) or (F_nat and F_born_X))
--   s7(3)(a) and proviso: not born_in_X and (M_nat or F_nat) and registered
--   s6(1), s6A(1): born_in_X and (M_nat or F_nat or M_res or F_res)
--   s6(3): born_in_X and otherwise_stateless
--   s10: foundling
def r1_ie : Country := ⟨0, [⟨false, true, (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.atom .bornIn) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX)))))⟩, ⟨false, false, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩, ⟨false, false, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes)))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_in: India | india-law/central/acts/citizenship-act-1955/sec-003.md, sec-004.md (Citizenship Act 1955 as amended by Act 6 of 2004) | https://www.indiacode.nic.in/handle/123456789/1522
--   s3(1)(c): born_in_X and ((M_nat and F_nat) or (M_nat and F_res) or (F_nat and M_res))
--   s4(1)(b) and third proviso: not born_in_X and (M_nat or F_nat) and registered
def r1_in : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.conj (.atom .mNat) (.atom .fRes)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .mRes)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩]⟩
-- r1_ir: Iran | iran-law/قوانین/1307/قانون-مدنی-97937/ماده-976.md (Civil Code art 976, text as crawled 2021-05) | https://rc.majlis.ir/fa/law/show/97937
--   art 976(2): F_nat
--   art 976(3): born_in_X and not M_known and not F_known
--   art 976(4); تبصره: born_in_X and (M_born_X or F_born_X)
--   art 976(1): born_in_X and otherwise_stateless
def r1_ir : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩]⟩
-- r1_it: Italy | italy-law/normativa/legge/1992/91/art-001.md, art-003-bis.md (Legge 5 febbraio 1992 n. 91, as amended by D.L. 36/2025 conv. L. 74/2025) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1992-02-05;91
--   art 1(1)(a): born_in_X and (M_nat or F_nat)
--   art 1(1)(a); art 3-bis(1): not born_in_X and (M_nat or F_nat) and (otherwise_stateless or (M_nat and M_res) or (F_nat and F_res))
--   art 1(1)(b): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless) or otherwise_stateless)
--   art 1(2): foundling and otherwise_stateless
def r1_it : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.atom .otherwise) (.disj (.conj (.atom .mNat) (.atom .mRes)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fRes))))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise))))⟩, ⟨false, true, (.conj (.atom .foundling) (.atom .otherwise))⟩]⟩
-- r1_jp: Japan | japan-law/act/1950/147/art-002.md, art-003.md, art-012.md (国籍法 Nationality Act 1950 No.147) | https://laws.e-gov.go.jp/law/325AC0000000147
--   art 2(1), 2(2): M_nat or (F_nat and paternity)
--   art 2(3): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 12: not born_in_X and (M_nat or F_nat) and not otherwise_stateless and not registered
def r1_jp : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.conj (.neg (.atom .otherwise)) (.neg (.atom .registered)))))⟩]⟩
-- r1_ki: Kiribati | kiribati-law/constitution/sec-025.md and interpretation section (Constitution Chapter III); kiribati-law/revised-laws/cap-8a-citizenship-act (partial: sec 1,3,5,8,11 held) | 
--   Const s25(1): born_in_X and ((married and F_nat) or (not married and M_nat) or otherwise_stateless)
--   Const s25(2): not born_in_X and ((married and F_nat) or (not married and M_nat))
def r1_ki : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .married) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.conj (.neg (.atom .married)) (.atom .mNat)) (.atom .otherwise))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.atom .fNat) (.atom .paternity))) (.conj (.neg (.atom .married)) (.atom .mNat))))⟩]⟩
-- r1_kw: Kuwait | kuwait-law/مراسيم/1959/مرسوم-اميري-15-1959-الجنسية-الكويتية.md (Amiri Decree 15/1959, Kuwaiti Nationality Law, as amended incl. Decree-Law 52/2026 as held) | 
--   art 1 (3rd para); art 7 (3rd para): F_nat
--   art 7 bis A (2nd para): born_in_X and not M_known and not F_known
def r1_kw : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, false, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r1_lb: Lebanon | lebanon-law/قرارات-المفوض-السامي/1925/15-172156.md (High Commissioner Decision 15 of 19 Jan 1925, Lebanese Nationality) | https://legallaw.ul.edu.lb/Law.aspx?lawId=172156&language=ar
--   art 1(1): F_nat
--   art 1(2): born_in_X and otherwise_stateless
--   art 1(3): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 2: not married and M_nat
def r1_lb : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨false, true, (.conj (.neg (.atom .married)) (.atom .mNat))⟩]⟩
-- r1_lr: Liberia | liberia-law/constitution/art-028.md (Constitution 1986 art 28); liberia-law/acts/2022/liberia-aliens-and-nationality-law-amendment-july-2022/sec-20-001.md (Aliens and Nationality Law s20.1 as amended 2022; OCR with scrambled line order) | 
--   Const art 28: M_nat or F_nat
--   ANL s20.1(a): born_in_X
--   ANL s20.1(b): not born_in_X and (M_nat or F_nat)
def r1_lr : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩]⟩
-- r1_mx: Mexico | mexico-law/constitucion/1917/constitucion/art-030.md (Constitution art 30); mexico-law/ley/1998/ley-de-nacionalidad (Ley de Nacionalidad art 7) | 
--   Const art 30 A) I: born_in_X
--   Const art 30 A) II, III: not born_in_X and (M_nat or F_nat)
--   Ley de Nacionalidad art 7: foundling
def r1_mx : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_my: Malaysia | malaysia-law/constitution/art-014.md; malaysia-law/constitution/sch-02.md (Federal Constitution art 14(1)(b), Second Schedule Part II s1-2, Part III ss17, 19B, 19C) | 
--   Sch 2 Pt II s1(a); Pt III s17: born_in_X and ((married and (M_nat or F_nat or M_res or F_res)) or (not married and (M_nat or M_res)))
--   Sch 2 Pt II s1(b): not born_in_X and married and F_nat and F_born_X
--   Sch 2 Pt II s1(c): not born_in_X and married and F_nat and registered
--   Sch 2 Pt III s17: not born_in_X and not married and M_nat and (M_born_X or registered)
--   Sch 2 Pt II s1(e); s2(3): born_in_X and otherwise_stateless
--   Sch 2 Pt III s19B: foundling
def r1_my : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .married) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes))))) (.conj (.neg (.atom .married)) (.disj (.atom .mNat) (.atom .mRes)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .registered))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.disj (.atom .mBornX) (.atom .registered)))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_ng: Nigeria | nigeria-law/constitution/section-025.md (Constitution 1999 s25) | 
--   s25(1)(b): born_in_X and (M_nat or F_nat)
--   s25(1)(c): not born_in_X and (M_nat or F_nat)
def r1_ng : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩]⟩
-- r1_np: Nepal | nepal-law/ऐन/2063/नेपाल-नागरिकता-ऐन (Nepal Citizenship Act 2063) sec-003.md, sec-005.md | 
--   s3(1), s3(2): F_nat or (M_nat and not (married and F_known and not F_nat and not F_stateless))
--   s3(3): foundling
--   s3(5): born_in_X and M_nat and not F_known
def r1_np : Country := ⟨0, [⟨false, true, (.disj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .mNat) (.neg (.conj (.atom .married) (.conj (.atom .fKnown) (.conj (.neg (.conj (.atom .fNat) (.atom .paternity))) (.neg (.atom .fStateless))))))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.atom .mNat) (.neg (.atom .fKnown))))⟩]⟩
-- r1_om: Oman | oman-law/المراسيم-السلطانية/2025/17.md (Royal Decree 17/2025 issuing the Omani Nationality Law, in force 2025-02-10; replaces RD 38/2014) | https://qanoon.om/p/2025/rd2025017/
--   art 12(1): F_nat
--   art 12(3): F_stateless
--   art 15(2): M_nat and not paternity
--   art 15(3): born_in_X and not M_known and not F_known
def r1_om : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.atom .fStateless)⟩, ⟨false, true, (.conj (.atom .mNat) (.neg (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r1_pt: Portugal | portugal-law/legislacao/lei/1981/37/artigo-001.md (Lei da Nacionalidade, Lei 37/81, art 1, as held) | https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1981-34536375
--   art 1(1)(a): born_in_X and (M_nat or F_nat)
--   art 1(1)(c): not born_in_X and (M_nat or F_nat) and registered
--   art 1(1)(e): born_in_X and (M_born_X or F_born_X)
--   art 1(1)(f): born_in_X and (M_res or F_res) and registered
--   art 1(1)(g): born_in_X and otherwise_stateless
--   art 1(2): foundling
def r1_pt : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨false, false, (.conj (.atom .bornIn) (.conj (.disj (.atom .mRes) (.atom .fRes)) (.atom .registered)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_qa: Qatar | qatar-law/law/2005/law-2005-38 (Law No. 38 of 2005 on Qatari Nationality), art-001.md, art-002.md | https://almeezan.qa/legislations/law/2005/38/general
--   art 1(4); art 2 (penultimate para): F_nat
--   art 2 (last para): born_in_X and not M_known and not F_known
--   art 2 (last para): foundling
def r1_qa : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_sy: Syria | syria-law/التشريعات/1969/مرسوم-تشريعي-276.md (Legislative Decree 276/1969 on Syrian Arab Nationality, art 3) | http://parliament.gov.sy/arabic/index.php?node=201&nid=8182
--   art 3(a): F_nat
--   art 3(b): born_in_X and M_nat and not paternity
--   art 3(c): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 3(c): foundling
--   art 3(d): born_in_X and otherwise_stateless
def r1_sy : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.atom .mNat) (.neg (.atom .paternity))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩]⟩
-- r1_sz: Eswatini | eswatini-law/constitution/sec-041.md, sec-043.md, sec-047.md (Constitution of the Kingdom of Swaziland 2005, Chapter IV) | 
--   s43(1), s43(2): F_nat
--   s43(4): not married and M_nat and (not paternity)
--   s47: foundling
--   s41: False
def r1_sz : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .paternity))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, .ff⟩]⟩
-- r1_us: United States | united-states-law/title-8/1401.md, title-8/1409.md (8 U.S.C. 1401, 1409); united-states-law/constitution/amendment-14.md | https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title8-section1401
--   8 USC 1401(a); Const. Amend. XIV s1: born_in_X
--   8 USC 1401(c): not born_in_X and M_nat and F_nat and (M_res or F_res)
--   8 USC 1401(g): not born_in_X and married and ((M_nat and M_res) or (F_nat and F_res))
--   8 USC 1409(a): not born_in_X and not married and F_nat and F_res and paternity
--   8 USC 1409(c): not born_in_X and not married and M_nat and M_res
--   8 USC 1401(f): foundling
def r1_us : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .married) (.disj (.conj (.atom .mNat) (.atom .mRes)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fRes)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.neg (.atom .married)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .fRes) (.atom .paternity)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.atom .mRes))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r1_za: South Africa | south-africa-law/act/2010/17 (South African Citizenship Amendment Act 2010, substituting s2 of Act 88 of 1995; OCR text); south-africa-law/act/1995/88 (South African Citizenship Act 1995, OCR, original text) | 
--   s2(1)(b) as substituted 2010: M_nat or F_nat
--   s2(2) as substituted 2010: born_in_X and otherwise_stateless and registered
def r1_za : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.conj (.atom .otherwise) (.atom .registered)))⟩]⟩
-- r2_ar: Argentina | argentina-law/ley-346/texto.md (Ley 346 de Ciudadanía, art 1; file is double-encoded UTF-8, decoded to read) | not looked up
--   Ley 346 art 1(1): born_in_X
--   Ley 346 art 1(2): not born_in_X and ((M_nat and M_born_X) or (F_nat and F_born_X))
def r2_ar : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, false, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩]⟩
-- r2_bb: Barbados | barbados-law/constitution/sec-004.md, sec-005.md, sec-010.md (Constitution Chapter II); Barbados Citizenship Act not found in acts listing | not looked up
--   Const s4: born_in_X
--   Const s5(1); s10(2): not born_in_X and ((married and F_nat and not F_desc_abroad) or (not married and M_nat and not M_desc_abroad))
--   Const s5(2): not born_in_X and ((M_nat and M_born_X) or (F_nat and F_born_X))
def r2_bb : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩]⟩
-- r2_bh: Bahrain | bahrain-law/المراسيم-بقوانين/1989/12.md (Decree-Law 12/1989 replacing arts 4, 5, 6/4 of the Bahraini Nationality Law 1963; the 1963 base law itself is not held; later amendments 2014/21, 2019/16 checked: they do not touch arts 4-5) | https://www.lloc.gov.bh/Legislation/HTM/L1289 (amending decree-law)
--   art 4(a) (as replaced 1989): F_nat
--   art 4(b) (as replaced 1989): M_nat and (not F_known or not paternity)
--   art 5 (as replaced 1989): born_in_X and not M_known and not F_known
def r2_bh : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .mNat) (.disj (.neg (.atom .fKnown)) (.neg (.atom .paternity))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r2_br: Brazil | brazil-law/constituicao/art-012.md (Constitution art 12) | not looked up
--   Const art 12 I a: born_in_X
--   Const art 12 I b: not born_in_X and (M_nat or F_nat)
--   Const art 12 I c: not born_in_X and (M_nat or F_nat) and registered
def r2_br : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩]⟩
-- r2_bs: Bahamas | bahamas-law/constitution/schedule/art-006.md .. art-014.md (Constitution Chapter II); Bahamas Nationality Act not found in corpus | not looked up
--   Const art 6: born_in_X and (M_nat or F_nat)
--   Const art 8; art 14(1): not born_in_X and ((married and F_nat and not F_desc_abroad) or (not married and M_nat and not M_desc_abroad))
def r2_bs : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))))))⟩]⟩
-- r2_co: Colombia | colombia-law/constitution/constitucion/art-096.md (Constitution art 96); colombia-law/ley/2023/2332/art-0003.md, art-0004.md (Ley 2332 de 2023) | not looked up
--   Const art 96(1)(a); Ley 2332 art 4: born_in_X and (M_nat or F_nat or M_born_X or F_born_X or M_res or F_res)
--   Const art 96(1)(b): not born_in_X and (M_nat or F_nat) and registered
--   Ley 2332 art 4 par 2: born_in_X and otherwise_stateless
def r2_co : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mBornX) (.disj (.atom .fBornX) (.disj (.atom .mRes) (.atom .fRes)))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩, ⟨true, false, (.conj (.atom .bornIn) (.atom .otherwise))⟩]⟩
-- r2_de: Germany | germany-law/bund/gesetze/stag/0004.md (Staatsangehörigkeitsgesetz § 4) | not looked up
--   StAG § 4(1): born_in_X and (M_nat or (F_nat and paternity))
--   StAG § 4(4): not born_in_X and ((M_nat and not M_desc_abroad) or (F_nat and paternity and not F_desc_abroad) or ((M_nat or (F_nat and paternity)) and (registered or otherwise_stateless)))
--   StAG § 4(2): foundling
--   StAG § 4(3): born_in_X and (M_res or F_res)
def r2_de : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))) (.disj (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .paternity) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity))))) (.conj (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity))) (.disj (.atom .registered) (.atom .otherwise))))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mRes) (.atom .fRes)))⟩]⟩
-- r2_es: Spain | spain-law/estatal/real-decreto/1889/BOE-A-1889-4763/art17.md (Código Civil art 17, as amended by Ley 18/1990) | https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763 (BOE id pattern; not checked in DB)
--   CC art 17.1 a): M_nat or F_nat
--   CC art 17.1 b): born_in_X and (M_born_X or F_born_X)
--   CC art 17.1 c): born_in_X and ((M_stateless and F_stateless) or otherwise_stateless)
--   CC art 17.1 d): born_in_X and not M_known and not F_known
def r2_es : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r2_fr: France | france-law/codes/code-civil/18.md, 18-1.md, 19.md, 19-1.md, 19-2.md, 19-3.md, 20.md, 20-1.md (Code civil, nationality by filiation and by birth in France) | not looked up
--   C civ art 18; 20-1: M_nat or (F_nat and paternity)
--   C civ art 19; 19-2: born_in_X and not M_known and not F_known
--   C civ art 19-2: foundling
--   C civ art 19-1: born_in_X and ((M_stateless and F_stateless) or otherwise_stateless)
--   C civ art 19-3: born_in_X and (M_born_X or F_born_X)
def r2_fr : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩]⟩
-- r2_gb: United Kingdom | united-kingdom-law/ukpga/1981/61/section/1.md, 2.md, 50.md (British Nationality Act 1981) | not looked up
--   BNA 1981 s1(1); s50(9A): born_in_X and (M_nat or M_res or ((married or paternity) and (F_nat or F_res)))
--   BNA 1981 s1(2): foundling
--   BNA 1981 s2(1)(a); s50(9A): not born_in_X and ((M_nat and not M_desc_abroad) or ((married or paternity) and F_nat and not F_desc_abroad))
def r2_gb : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.atom .mRes) (.conj (.disj (.atom .married) (.atom .paternity)) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fRes))))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.neg (.atom .mDescAbroad))) (.conj (.disj (.atom .married) (.atom .paternity)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.neg (.conj (.atom .fDescAbroad) (.atom .paternity)))))))⟩]⟩
-- r2_ie: Ireland | ireland-law/acts/1956/26-irish-nationality-and-citizenship-act-1956/section-6.md, section-6A.md, section-7.md, section-10.md | not looked up
--   s7(1): born_in_X and (M_nat or F_nat)
--   s7(1),(3): not born_in_X and ((M_nat and M_born_X) or (F_nat and F_born_X))
--   s7(3)(a) and proviso: not born_in_X and (M_nat or F_nat) and registered
--   s6(1),(2); s6A(1): born_in_X and (M_nat or F_nat or M_res or F_res)
--   s6(3): born_in_X and otherwise_stateless
--   s10: foundling
def r2_ie : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .mNat) (.atom .mBornX)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))))⟩, ⟨false, false, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩, ⟨false, false, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes)))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r2_ir: Iran | iran-law/قوانین/1307/قانون-مدنی-97937/ماده-976.md (Civil Code art 976); iran-law/قوانین/1398/قانون-اصلاح-قانون-تعیین-تکلیف-تابعیت-فرزندان-حاصل-از-ازدواج-زنان-ایرانی-با-مردان-خارجی/متن.md | not looked up
--   Civil Code art 976(2): F_nat
--   Civil Code art 976(3): born_in_X and not M_known and not F_known
--   Civil Code art 976(4): born_in_X and (M_born_X or F_born_X)
--   Law of 1385 as amended 1398, single article: M_nat and married and not F_nat
def r2_ir : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨false, false, (.conj (.atom .mNat) (.conj (.atom .married) (.neg (.conj (.atom .fNat) (.atom .paternity)))))⟩]⟩
-- r2_it: Italy | italy-law/normativa/legge/1992/91/art-001.md, art-002.md, art-003-bis.md (Legge 5 febbraio 1992 n. 91, as amended by DL 36/2025 conv. L 74/2025) | not looked up
--   art 1(1)(a); art 3-bis: (M_nat or F_nat) and (born_in_X or otherwise_stateless or M_res or F_res)
--   art 1(1)(b): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless) or otherwise_stateless)
--   art 1(2): foundling and otherwise_stateless
def r2_it : Country := ⟨0, [⟨false, true, (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.atom .bornIn) (.disj (.atom .otherwise) (.disj (.atom .mRes) (.atom .fRes)))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.disj (.conj (.atom .mStateless) (.atom .fStateless)) (.atom .otherwise))))⟩, ⟨false, true, (.conj (.atom .foundling) (.atom .otherwise))⟩]⟩
-- r2_jp: Japan | japan-law/act/1950/147/art-002.md, art-003.md, art-012.md (国籍法, Nationality Act 1950 No.147) | not looked up
--   art 2(1),(2): M_nat or (F_nat and paternity)
--   art 2(3): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 12: not born_in_X and (M_nat or F_nat) and not otherwise_stateless and not registered
def r2_jp : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.conj (.neg (.atom .otherwise)) (.neg (.atom .registered)))))⟩]⟩
-- r2_ki: Kiribati | kiribati-law/constitution/sec-025.md, sec-029.md (Constitution Chapter III); Citizenship Act 1979 (Cap 8A) itself not held (only 1981/1986 amendment acts) | not looked up
--   Const s25(1); s29(1)(c): born_in_X and ((married and F_nat) or (not married and M_nat) or otherwise_stateless)
--   Const s25(2); s29(1)(c): not born_in_X and ((married and F_nat) or (not married and M_nat))
def r2_ki : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .married) (.conj (.atom .fNat) (.atom .paternity))) (.disj (.conj (.neg (.atom .married)) (.atom .mNat)) (.atom .otherwise))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.atom .fNat) (.atom .paternity))) (.conj (.neg (.atom .married)) (.atom .mNat))))⟩]⟩
-- r2_kw: Kuwait | kuwait-law/مراسيم/1959/مرسوم-اميري-15-1959-الجنسية-الكويتية.md (Amiri Decree 15/1959, Kuwaiti Nationality Law, as amended by Decree-Law 52/2026) | not looked up (acts table official_url null for kuwait rows seen)
--   art 1 para 3: F_nat
--   art 7 para 3: F_nat
--   art 7 bis A para 2: False
def r2_kw : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, false, .ff⟩]⟩
-- r2_lb: Lebanon | lebanon-law/قرارات-المفوض-السامي/1925/15-172156.md (High Commissioner Decision 15 of 19 Jan 1925, Lebanese nationality) | https://legallaw.ul.edu.lb/Law.aspx?lawId=172156&language=ar
--   art 1(1): F_nat
--   art 1(2): born_in_X and otherwise_stateless
--   art 1(3): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 2: not married and (M_nat or (F_nat and paternity))
def r2_lb : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨false, true, (.conj (.neg (.atom .married)) (.disj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .paternity))))⟩]⟩
-- r2_lr: Liberia | liberia-law/constitution/art-027.md, art-028.md; liberia-law/acts/2022/liberia-aliens-and-nationality-law-amendment-july-2022/sec-20-001.md, sec-21-031.md (OCR text, scrambled line order) | not looked up
--   Const art 28; art 27(b): M_nat or F_nat
--   Aliens and Nationality Law s20.1(a) (as printed in 2022 amendment act): born_in_X
--   Aliens and Nationality Law s20.1(b): not born_in_X and (M_nat or F_nat)
def r2_lr : Country := ⟨0, [⟨false, true, (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩]⟩
-- r2_mx: Mexico | mexico-law/constitucion/1917/constitucion/art-030.md (Constitution art 30); Ley de Nacionalidad not found in corpus | not looked up
--   Const art 30 A-I: born_in_X
--   Const art 30 A-II, A-III: not born_in_X and (M_nat or F_nat)
def r2_mx : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩]⟩
-- r2_my: Malaysia | malaysia-law/constitution/art-014.md; malaysia-law/constitution/sch-02.md (Second Schedule Parts II, III); art-015.md | not looked up
--   Art 14(1)(b); Sch 2 Pt II s1(a); s17: born_in_X and ((married and (M_nat or F_nat or M_res or F_res)) or (not married and (M_nat or M_res)))
--   Sch 2 Pt II s1(b); s17: not born_in_X and ((married and F_nat and F_born_X) or (not married and M_nat and M_born_X))
--   Sch 2 Pt II s1(c); s17: not born_in_X and registered and ((married and F_nat) or (not married and M_nat))
--   Sch 2 Pt II s1(e); s2(3): born_in_X and otherwise_stateless
--   Sch 2 Pt III s19B: foundling
def r2_my : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.atom .married) (.disj (.atom .mNat) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.disj (.atom .mRes) (.atom .fRes))))) (.conj (.neg (.atom .married)) (.disj (.atom .mNat) (.atom .mRes)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fBornX))) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.atom .mBornX)))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .registered) (.disj (.conj (.atom .married) (.conj (.atom .fNat) (.atom .paternity))) (.conj (.neg (.atom .married)) (.atom .mNat)))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r2_np: Nepal | nepal-law/ऐन/2063/नेपाल-नागरिकता-ऐन (Nepal Citizenship Act 2063, as amended) secs 3, 5; nepal-law/constitution/constitution/art-011.md | not looked up
--   Act s3(1)-(2); Const art 11(2)(b): F_nat or (M_nat and (not married or F_nat or F_stateless))
--   Act s3(3); Const art 11(4): foundling
--   Act s3(5); Const art 11(5): born_in_X and M_nat and not F_known
def r2_np : Country := ⟨0, [⟨false, true, (.disj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .mNat) (.disj (.neg (.atom .married)) (.disj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fStateless)))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.atom .mNat) (.neg (.atom .fKnown))))⟩]⟩
-- r2_om: Oman | oman-law/المراسيم-السلطانية/2025/17.md (Royal Decree 17/2025 issuing the Omani Nationality Law, in force 2025-02-10; repeals 2014 law) | https://qanoon.om/p/2025/rd2025017/
--   art 12(1): F_nat
--   art 12(3): F_stateless
--   art 15(2): M_nat and not paternity
--   art 15(3): born_in_X and not M_known and not F_known
def r2_om : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.atom .fStateless)⟩, ⟨false, true, (.conj (.atom .mNat) (.neg (.atom .paternity)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r2_pt: Portugal | portugal-law/legislacao/lei/1981/37/artigo-001.md, artigo-011.md (Lei da Nacionalidade, Lei 37/81, consolidated as held) | not looked up
--   art 1(1)(a): born_in_X and (M_nat or F_nat)
--   art 1(1)(c); art 11: not born_in_X and (M_nat or F_nat) and registered
--   art 1(1)(e): born_in_X and (M_born_X or F_born_X)
--   art 1(1)(f); art 11: born_in_X and (M_res or F_res)
--   art 1(1)(g): born_in_X and otherwise_stateless
--   art 1(2): foundling
def r2_pt : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩, ⟨false, false, (.conj (.neg (.atom .bornIn)) (.conj (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))) (.atom .registered)))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.atom .mBornX) (.atom .fBornX)))⟩, ⟨false, false, (.conj (.atom .bornIn) (.disj (.atom .mRes) (.atom .fRes)))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r2_qa: Qatar | qatar-law/law/2005/law-2005-38 (Law No. 38 of 2005 on Qatari nationality) | https://almeezan.qa/legislations/law/2005/38/general (pattern of corpus URLs; not checked)
--   art 1(4): F_nat
--   art 2 para: F_nat
--   art 2 para: born_in_X and not M_known and not F_known
def r2_qa : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))))⟩]⟩
-- r2_sy: Syria | syria-law/التشريعات/1969/مرسوم-تشريعي-276.md (Legislative Decree 276/1969, Nationality) art 3 | http://parliament.gov.sy/arabic/index.php?node=201&nid=8182
--   art 3(a): F_nat
--   art 3(b): born_in_X and M_nat and not paternity
--   art 3(c): born_in_X and ((not M_known and not F_known) or (M_stateless and F_stateless))
--   art 3(d): born_in_X and otherwise_stateless
def r2_sy : Country := ⟨0, [⟨false, true, (.conj (.atom .fNat) (.atom .paternity))⟩, ⟨false, true, (.conj (.atom .bornIn) (.conj (.atom .mNat) (.neg (.atom .paternity))))⟩, ⟨false, true, (.conj (.atom .bornIn) (.disj (.conj (.neg (.atom .mKnown)) (.neg (.atom .fKnown))) (.conj (.atom .mStateless) (.atom .fStateless))))⟩, ⟨true, true, (.conj (.atom .bornIn) (.atom .otherwise))⟩]⟩
-- r2_sz: Eswatini | eswatini-law/constitution/sec-043.md, sec-047.md (Constitution 2005, Chapter IV); no Citizenship Act found in acts | not looked up
--   Const s43(1): born_in_X and F_nat
--   Const s43(2): not born_in_X and F_nat
--   Const s43(4): not married and M_nat and not paternity
--   Const s47: foundling
def r2_sz : Country := ⟨0, [⟨false, true, (.conj (.atom .bornIn) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .fNat) (.atom .paternity)))⟩, ⟨false, true, (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.neg (.atom .paternity))))⟩, ⟨false, true, (.atom .foundling)⟩]⟩
-- r2_us: United States | united-states-law/title-8/1401.md, 1409.md (8 U.S.C. 1401, 1409); constitution (14th Amendment not separately read) | not looked up
--   8 USC 1401(a): born_in_X
--   8 USC 1401(c); 1409(a): not born_in_X and M_nat and F_nat and (M_res or F_res) and (married or paternity)
--   8 USC 1401(g); 1409(a): not born_in_X and ((married and ((M_nat and M_res) or (F_nat and F_res))) or (not married and F_nat and F_res and paternity))
--   8 USC 1409(c): not born_in_X and not married and M_nat and M_res
--   8 USC 1401(f): foundling
--   8 USC 1401(d): not born_in_X and (M_nat or F_nat)
def r2_us : Country := ⟨0, [⟨false, true, (.atom .bornIn)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.atom .mNat) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.disj (.atom .mRes) (.atom .fRes)) (.disj (.atom .married) (.atom .paternity))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.conj (.atom .married) (.disj (.conj (.atom .mNat) (.atom .mRes)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.atom .fRes)))) (.conj (.neg (.atom .married)) (.conj (.conj (.atom .fNat) (.atom .paternity)) (.conj (.atom .fRes) (.atom .paternity))))))⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.conj (.neg (.atom .married)) (.conj (.atom .mNat) (.atom .mRes))))⟩, ⟨false, true, (.atom .foundling)⟩, ⟨false, true, (.conj (.neg (.atom .bornIn)) (.disj (.atom .mNat) (.conj (.atom .fNat) (.atom .paternity))))⟩]⟩
end Natl
