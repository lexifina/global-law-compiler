# What the wave files encode

One line per case: the text it takes its numbers from, what the formula says, and what it assumes. Paths are files of the
country repositories, without `.md`. Every number below was compared with the held text on 23 December 2026, except where
"not held" is stated. The checks prove what follows from the numbers. They do not decide which rule applies or whether a
provision is valid. The files are pinned, so this page stands beside them.

Expected answers and one planted fault per file: `tools/proof_answers_key.py`. Forms for all values: `Windows` and
`Samples` in `formal/lean/juris/validation`.

**Read a second time on 23 December 2026**, asking which condition or cross-reference each formula leaves out. Two statements are
withdrawn, `B1` and `T10`; `B2` and `F30` left out a condition that is now given with the corrected file. The other rows name what
they leave out. Each file was also compared with its later version under `proofs/z3/pipeline`.

## wlform-z3/ev: one number and the classes printed for it

Each `H` file asks at every printed limit and at its neighbours, then once more with a premise removed. `Samples.decides`
proves that for whole numbers such points answer the question for every value. `H3` and `H6` use fractions:
`Samples.both` and `Samples.neither`.

| Files | Text | Encoded | Assumed |
|---|---|---|---|
| `Z1`, `H1` | japan-law act/1896/089/art-004; act/1948/168/art-002, art-062 | adult from 18, juvenile under 20: both at 18 and 19 | completed years; the Act names this group itself, so it is not a conflict |
| `Z2`, `H2` | albania-law ligj/2003/9084/tekst, art. 16 | a fine from 50,000 to the printed figure 10: no amount; to ten million, as the words say: some | the figure is read without its words "ten million" |
| `Z3`, `H3` | kosovo-law rregullore/2026/121165/neni-007 | up to 3 months, and from 3 to 6: both fees at exactly 3 | "from" and "up to" include the limit; a small or medium debtor (7.1); the basic fee only, without the additions of 7.3 and 7.4 |
| `Z4`, `H4` | philippines-law ra/2019/11391/sec-001 | an increase from 600 to 600 is none; from 400 it is one | the words say four hundred, the figure 600 |
| `Z5`, `H5`, `roll` | spain-law BOE-A-1985-11672, art. 187.3 | below 5,000, then from 5,001: only 5,000 falls to "all other cases", 8,000 signatures | residents 4,000 to 1,000,000 (larger towns also fall to the last case); a signer is a registered voter; signatures are authenticated |
| `Z6`, `H6` | colombia-law code/codigo-nacional-de-navegacion-fluvial/art-0004, art-0050 | below 25 tonnes and above 25: neither at exactly 25 | an inboard motor; an outboard one is always a small vessel |
| `Z7`, `H7` | spain-law BOE-A-1985-5392, art. 75 ter.1 | below 1,000, then from 1,001: only 1,000 has no class | up to 1,000,000 residents; Madrid and Barcelona have their own letter |
| `Z8`, `H8` | kosovo-law rregullore/2026/121165/neni-004 | up to 25,000, then from 25,001: amounts with cents fall between, whole euros do not (`Windows.gap`) | the estate is counted in cents |

## wlform-nation/ev: a lower text against a higher one

A name ending in 0 is the text as printed and 1 is the changed twin.

| Files | Text | Encoded | Assumed |
|---|---|---|---|
| `N10`, `N11` | estonia-law ps/para-057, seadused/rkvs/para-004 | voting age 18 and 18: the age test treats no one differently; 19 instead: some (`Windows.minimums`) | the same day of measurement; ages only: § 4(3) of the act also bars convicted prisoners, which § 57 does not mention |
| `N20`, `N21` | slovenia-law ustava/1991/usta1/clen-043, zakon/1992/zako185/clen-007 | 18 and 18 | the same |
| `N30`, `N31` | czechia-law sb/1993/1 art. 19(2), sb/1995/247 § 57 | 40 and 40 | the same |
| `N40`, `N41` | slovakia-law constitution/ustava/cl-074, zz/2014/180/par-043 | 21 and 21 | the same; both ask for residence, the constitution also for the right to vote, neither encoded |
| `N50`, `N51` | united-states-law constitution/article-1; Arkansas Amendment 73 § 3(a) as quoted in 514 U.S. 779 | a bar from 3 terms, then from 4, reaches someone (`Windows.reaches`). The bar is from the ballot, not from office: such a person could still be written in | the Court's reading that this is a qualification and the federal list is closed |
| `N60`, `N61` | spain-law constitution art. 17(2), 55(2); Ley Orgánica 9/1984 art. 13, not held, from the ruling | notice before hour 72 and an answer within 24 can leave a detention past 72 without approval; notice by hour 48 cannot (`Windows.late`, `late_closed`) | rational hours; art. 55(2) lets an act suspend the 72 hours for named terrorism suspects, but only with a judge's intervention, which is the point tested |
| `F10`, `F11` | germany-law laender/berlin/gvbl/2020/006 § 3; Grundgesetz art. 72 | a state rule outside the power left to it, and with the grant widened | the ruling 2 BvF 1/20 is the input, not a result |
| `F20`, `F21` | united-states-law title-8/1304(e); Arizona Code 13-1509(A), (F) | the state offence reaches a person without permission to stay; without the offence, no one | a person of 18 or over to whom a card was issued; the ruling 567 U.S. 387 is the input |
| `F30`, `F31` | united-states-law title-29/206; Georgia Code 34-4-3(a), (c) | hourly wages of 515 to 724 cents: no overlap while the state rule exempts covered workers; without the exemption, all (`Windows.fixed`). **Condition left out**: the exemption holds only while the federal minimum is the greater one. It is, so the answer stands. With it: [F30](../../../proofs/z3/pipeline/other/F30.smt2) | a worker covered by the federal minimum; the eight groups of (b) are outside |
| `M10`, `M11` | spain-law BOE-A-1985-5392 art. 141; Alicante park ordinance 2017 art. 52(1)(a) | 750 euros against 750: nothing above; one cent more: something (`Windows.between`) | amounts in cents; a minor breach; no special act sets another ceiling ("Salvo previsión legal distinta") |
| `M20`, `M21` | japan-law act/1958/192/art-127, act/1947/067/art-014; Kyoto ordinance art. 22 | 100,000 yen fits the special grant and exceeds the ordinary 50,000 | art. 127(1) covers the notice in question |
| `T10`, `T11` | colombia-law code of criminal procedure art. 298 § 2; ruling C-239/12 | **withdrawn as a statement of the law in force**: the printed words count 36 hours from the moment the cargo is found illicit in port, and so could end after hour 36 from arrival (`Windows.extended`). The ruling upheld them only on the reading that the judge decides within 36 hours of arrival, so the gap is in the printed words alone | the check takes 0 to 2 whole hours; the boarding procedure was followed and rights respected, as § 2 requires |
| `X10`, `X11` | ireland-law acts/2003/10 s. 12(1), (6); acts/1939/24 s. 2 | two definitions that lead to one test give one answer; two that only point at each other allow two | all truth values, so nothing is sampled |
| `hours` | the constitution and the act on detention in Romania, South Africa, India, Pakistan, Ukraine, Colombia, Portugal, Lithuania, Italy, Poland, Estonia, Czechia and Slovakia: 24, 36, 48 or 72 hours in both | no hour fits the act and passes the constitution; one hour more and one does (`Windows.over`) | only the ordinary branch; the starting events are taken as equal. Left out: travel time (India, Pakistan), the end of the first court day (South Africa), distance (Colombia), 96 hours for terrorism (Slovakia), the 60 hours for delivery (Ukraine) |

## wlform-intl: two legal orders

| Files | Text | Encoded | Assumed |
|---|---|---|---|
| `T1` | ILO Convention 138 art. 2(3); spain-law BOE-A-2015-11430 art. 6 | minimum 16: no worker is admitted below 15; with 14, some (`Windows.classes`) | an ordinary hire. Left out: art. 2(3) also asks for the end of compulsory schooling, art. 2(4) allows 14 in some states, and Spain may permit children in shows (6.4) |
| `T2`, `Tdecl` | brazil-law constituicao/art-007 XXXIII; Decree 4.134/2002, from an official extract | the same; and declared 16 against local 16: no difference | not an apprentice |
| `T3` | argentina-law ley-26390/art-007 | the same | no exception for family work |
| `T4case` | the Brazilian text before and after amendment 20/1998; argentina-law ley-26390/art-023 | ages admitted before and after the change: 14 and 15 only before, or 15 only before | new hires, not apprentices; the dates are chosen by hand |
| `E1` | Directive 85/374 art. 9(b); French Civil Code art. 1386-2 as quoted in C-52/00 | a loss of 1 to 500 euros is covered by the national text and not by the directive | whole euros; an item of a type for private use, and used mainly so (9(b)(i), (ii)); 500 itself read as not covered |
| `E2` | the same; Greek Law 2251/94 art. 6(6) as quoted in C-154/00 | the same | the same |
| `E3` | the same directive art. 3(3); Danish Law 371/1989 § 10 as quoted in C-402/03, not held as it then stood | the shop is liable though the maker is known, or was named by the shop within a reasonable time | a shop without its own brand; not an imported product without an importer's name, which 3(3) treats as unknown |
| `B1` | mexico-law constitution art. 30(A)(I); germany-law stag § 4(1), (4) | **withdrawn as a statement of the law**: the file gives every child of a German mother both or one nationality. § 4(4) takes the German one away on a birth abroad if she was born abroad after 1999 and lives there, unless the child would be stateless or the birth is reported within a year. So German law does look at the Mexican grant. Corrected and exact: [B1](../../../proofs/z3/pipeline/between-countries/B1.smt2) | what remains here: a mother outside § 4(4), or a birth reported in time |
| `B2` | brazil-law constituicao/art-012 I(a); canada-law C-29 s. 3(1)(b), (3)(a) | both nationalities, one, or none. **Condition left out**: since 2025 a mother who is a citizen by descent born outside Canada passes it on only after 1,095 days there. With it: [B2](../../../proofs/z3/pipeline/between-countries/B2.smt2) | the mother was born in Canada; neither parent serves another state |
| `B3` | argentina-law ley-346 art. 1; france-law code civil art. 18 | the same four families; read again, neither text looks at the other grant | no child of a foreign minister or legation member; art. 18-1 lets the child give up the French one near majority, which is later loss and not encoded |

`B1` to `B3`, `E3`, `X10` and `X11` have only yes-or-no facts and list or quantify over them, so there is no number to
generalise. `F10`, `F11`, `F20` and `F21` use a number only as a name for one of two cases.
<!-- glc-prov: method -->
