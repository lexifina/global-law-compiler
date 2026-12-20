# 4. Identifying each type of error

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/error-types-2026-12-17.txt)

## What it does

Every finding has a **kind**. This page takes each family of kinds in turn: what it is, how it is found, one public example you can reproduce, how it is confirmed and where detection stops. Counts are confirmed errors in the [errors database](database.md) built at 10:50 UTC on 17 December 2026 (31,353 in all; `v_errors_by_kind`). "Found by" is the route recorded with each error: **script** (a detector on the text), **tree** (a check on the parsed structure), **comparison** (two texts read side by side, such as two editions, two languages or a citing and a cited act) and **reading** (a reader given a question, with no detector behind it).

| Family | Kinds in the database | Confirmed | Found by | Automated? |
|---|---|---:|---|---|
| [Text slips](#text-slips) | Repeated word, Punctuation, Wording | 21,495 | script, tree, comparison, reading | Yes |
| [References](#references) | Dead references, Wrong references | 4,617 | script, tree, comparison | Dead: yes. Wrong: mostly by comparison and reading |
| [Numbers and dates](#numbers-and-dates) | Numbers and dates | 3,562 | script, tree, comparison, reading | Yes |
| [Numbering](#numbering) | List numbering | 1,036 | script, tree, comparison, reading | Yes |
| [Inconsistencies within one act](#inconsistencies-within-one-act) | Contradictions, Gaps in coverage | 16 | script, tree | Partly: narrow patterns |
| [Collisions between acts](#collisions-between-acts) | counted under References | | script, comparison | Partly |
| [Friction between levels](#friction-between-levels) | none: leads only | 0 | reading | No |
| [International and national law](#the-boundary-of-international-and-national-law) | Dead references to EU acts; leads | 4,360 of the dead references | script, comparison, reading | EU references: yes. Treaties and transposition: no |
| [One law in several versions](#one-law-in-several-versions) | Language differences; amendment slips under Wording | 10 | comparison | Partly |
| [Implementation](#implementation) | Outdated name, Past expiry | 617 | script, reading | Partly |

The worked examples need only this repository (`GLC`), Python 3, curl and the public law repositories, each at a pinned commit. Each check that needs the mechanical engine is shown in a separate `sh` block; those ran on the lint server ([lint](lint.md), part B) and are in the same transcript.

## What you need

- This repository, Python 3 (tested with 3.12.3), curl, network access to github.com. Under 5 MB and one minute.
- For the engine lines: the engine and venv of [lint](lint.md) part B.

## Run it on a small public sample

Start once, then run the block under each family below in the same shell and folder.

```bash
set -euo pipefail
: "${GLC:?set GLC to your compiler checkout}"
get() { mkdir -p "$(dirname "$1/$3")"; curl -q -fsSL --max-time 60 "https://raw.githubusercontent.com/lexifina/$1/$2/$3" -o "$1/$3"; }
scan() { python3 -I "$GLC/tools/scan_modules.py" "$@" | python3 -c 'import json,sys; [print(r["check"], r["score"], repr(r["words"][:120])) for r in map(json.loads, sys.stdin)]'; }
HU=e5012b40f6063091ed4954c9a948a5812e662fa7 IE=064f08a852ad12e696f01497e460743c778b966b
HR=01d4bfe40563d6d3d62824605d4c56fcbfd79d41 BE=e8cd25c79c43ecba00a96c817c8ed19cb209c485
CA=f7de6251d01d89608881bdccf635c1a4ee41c9f8 PL=049d739ed5fbef65744456655bda795efeb25305
EE=cef0007f8c4a292578f9eb76c441e86bb2605f75
```

The expected output of every block is under [Expected output](#expected-output).

### Text slips

A word printed twice, a parenthesis never closed, a word missing or garbled. 15,727 repeated words, 4,303 punctuation errors and 1,465 other wording errors are confirmed. **Detected** by the engine's `extraWord` and `punctuation` checks on every provision, by the same tests on parsed trees, and by comparison with an older edition or another copy. **Example:** Hungary, Decree 11/2022 (III. 25.) AM, § 2(2): "legfeljebb 2600 millió forint forint".

```bash
get hungary-law "$HU" rendeletek/miniszteri/am/2022/11-2022-am-rendelet/2-paragrafus.md
python3 -c 'import re,sys; t=open(sys.argv[1],encoding="utf-8").read(); print([m.group(0) for m in re.finditer(r"\b(\w+)\s+\1\b", t)])' hungary-law/rendeletek/miniszteri/am/2022/11-2022-am-rendelet/2-paragrafus.md
```

```sh
(cd engine && python -m lawlint.cli text hu --text-file ../hungary-law/rendeletek/miniszteri/am/2022/11-2022-am-rendelet/2-paragrafus.md)
```

**Confirmed** by two readers who see the passage and the official page link but not our claim ([confirm](confirm.md)); the official page is https://njt.jog.gov.hu/jogszabaly/2022-11-20-7R. **Limits:** many doubled words are grammatical ("that that", Dutch "regels regels", French "en en" before a gerund) or quoted on purpose; scanned texts give false doubles. The checks are switched off for a language family when a read sample showed too many false alarms, and guarded case by case. A missing word is found only by comparison or reading.

### References

A **dead reference** points to a provision that is repealed or never existed; a **wrong reference** points to a provision that exists but answers a different question. 4,407 dead and 210 wrong references are confirmed. **Detected:** each citation is parsed with the language's grammar pack and resolved to a provision of the act it names (`resolved`, `not_found_in_act`, `not_held`, `ambiguous`); a dead reference is raised when the target is missing from an act that is held whole, or marked repealed. A wrong reference needs the meaning of both provisions, so it is found by comparison and reading. **Example (dead):** Ireland, Criminal Justice (Money Laundering and Terrorist Financing) Act 2010: s. 35(4) still begins "Except as provided by section 36" after the Amendment Act 2018, s. 40(b), repealed s. 36.

```bash
d=acts/2010/6-criminal-justice-money-laundering-and-terrorist-financing-act-2010
get ireland-law "$IE" "$d/section-35.md"; get ireland-law "$IE" "$d/section-36.md"
grep -o 'Except as provided by section 36[^,]*' "ireland-law/$d/section-35.md"
head -n 1 "ireland-law/$d/section-36.md"
```

**Example (wrong):** Japan, Enforcement Rules of the Welfare Act for Mothers and Children, Fathers and Children, and Widows, rule 6-17-5, applies "Article 28(2) of the Act"; the projects it means are in Article 28(3) (official texts: https://laws.e-gov.go.jp/law/339M50000100032 and the Act on e-Gov). It was found by comparing the citing rule with the cited paragraphs; to check it, read the two paragraphs side by side. **Confirmed** by two readers, with the cited and citing text. **Limits:** absence from our collection is not repeal: `not_held` is a coverage gap, never a fault. Without the official status of each act (joined from official registers, not public) most dead references are not raised. Renumbering can turn a working link into a wrong one; we keep the edition and date of both texts, but undated references stay open.

### Numbers and dates

A date that cannot exist, a weekday that does not match its date, a number in digits that differs from the same number in words. 3,562 confirmed. **Detected** by the engine's `figureSlip` check (numerals and number words per language pack, calendar arithmetic) and the `nc-02` weekday check in [pipeline/checks/modules/text.py](../../pipeline/checks/modules/text.py). **Example:** Hungary, Government Decision 1670/2013, point (c): "Határidő: 2015. április 31." (31 April). Albania, Law 9084 of 2003, Article 16: "deri në 10 (dhjetë milionë) lekë" (10 in digits, ten million in words).

```bash
python3 -c 'import datetime
try: datetime.date(2015, 4, 31)
except ValueError as e: print("2015-04-31:", e)'
```

```sh
(cd engine && python -m lawlint.cli text hu 'Határidő: 2015. április 31., azt követően évente')
(cd engine && python -m lawlint.cli text sq 'nga 50 000 (pesëdhjetë mijë) lekë deri në 10 (dhjetë milionë) lekë')
```

**Limits:** the French text of Cameroon's Law 2024-008, Article 170(1) ("trois (05) mois") was found by comparison with the English text; the engine's French figure check does not raise it. Table cells, page numbers and footnote marks next to a number cause false alarms (guarded). A wrong but possible date (31 March for 30 March) is not detectable from the text alone.

### Numbering

Two provisions with the same number, or a number skipped, in one list. 1,036 confirmed. **Detected** by the engine's `duplicateDesignation` and `designationGap` checks on the label sequence of each act, and on trees by [difflint](../../compiler/tools/tluse/difflint.py), which compares the printed labels with the source's own listing ([trees](trees.md#check-numbering-in-a-real-tree-against-the-source-listing)). **Example:** Croatia, Pravilnik NN 28/2019 (No. 590), Article 5: paragraph (3) appears twice, and the second cites "stavka 3." (paragraph 3), which the `nc-03` check in [pipeline/checks/modules/text.py](../../pipeline/checks/modules/text.py) looks for (a duplicate that cites itself).

```bash
get croatia-law "$HR" pravilnik/2019/590/clanak-005.md
grep -oE '^\([0-9]+\)' croatia-law/pravilnik/2019/590/clanak-005.md | tr '\n' ' '; echo
scan --lang hr croatia-law/pravilnik/2019/590/clanak-005.md
```

**Limits:** lawful repeats (an inserted `2a` or `bis`, a nested list that restarts, a quoted list inside an amendment, a skipped number left by a repeal) are guarded; restarts in nested lists without markers are the main false alarm, so some language families are off. A gap may be a repeal our copy does not mark.

### Inconsistencies within one act

A rule whose own figures cannot all hold: a range that is empty, a scale that leaves a value uncovered, a penalty whose minimum exceeds its maximum. 10 contradictions and 6 gaps are confirmed. **Detected** by [pipeline/checks/modules/logic.py](../../pipeline/checks/modules/logic.py) (`impossible`, `gaps`, `penalty`, `board`, `contradictions`), which reads the bounds next to each other and tests them; [Z3](proofs.md) can search a typed rule for a case no band covers. **Examples:** Belgium, Act of 19 July 2018 on reserve personnel, Annex, Table 1, row 1.20: "au moins 4 ans et moins de 4 ans"; Canada, SOR/2010-120: "20 to 49 employees" then "more than 50 employees" (no class for exactly 50); Andorra in [lint](lint.md) part A.

```bash
get belgium-law "$BE" loi/defense-nationale/2018/2018040552/text.md
scan --lang fr belgium-law/loi/defense-nationale/2018/2018040552/text.md
get canada-law "$CA" SOR-2010-120/text.md
scan --lang en canada-law/SOR-2010-120/text.md | grep '^gaps'
```

**Limits:** only patterns with explicit bounds in one passage are tested; most contradictions between distant provisions are found by reading. A gap at a boundary can be closed by the next sentence, a definition or a rounding rule elsewhere (Andorra's next paragraph was read before counting). Conflicting duties that bind different persons or times are not contradictions.

### Collisions between acts

One act changes or cites another and the two no longer fit: an amendment repeals a provision that another provision still relies on, two amendments rewrite the same provision on the same day, a citing act gives a date or number for another act that its own text contradicts. Confirmed collisions are counted under References (dead and wrong references). **Detected** by reference resolution with dated versions (the Irish example above is a collision between the 2010 Act and the 2018 Amendment Act), by the `nc-01` check in `pipeline/checks/modules/refs.py` (dates of one act that disagree across the acts citing it) and by the vulnerability detectors whose public results are in each country repository's `vulnerabilities/` folder. **Example:** Poland: 21 same-day conflicts among 1,028 flags, and one likely drafting slip (Act of 30 August 2019 repealed art. 341 of the Commercial Companies Code but left art. 594 § 1 pkt 2 punishing a breach of "art. 341 § 1").

```bash
get poland-law "$PL" vulnerabilities/data/by_category.csv
python3 -c 'import csv,sys; [print(r["category"], r["flags"], sep=",") for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"))]' poland-law/vulnerabilities/data/by_category.csv
```

**Limits:** needs dated versions of both acts; where a repository holds only the current text, the order of changes cannot be checked. Most flags are lawful once read (a deadline that has passed, an act that states its own retroactive start): in Poland 18 of 116 reviewed flags survived and none of those was a mistake. `refs.py` needs its data file `refs_keys.json.gz`, which is not in this repository.

### Friction between levels

Whether a law stays within the limits set by the constitution, or a regulation within the power that the parent act grants. **Not automated, and never counted as an error:** a clash with higher law is a lead until a court or parliament decides. **Found** by readers given a question, with both texts (75,390 constitutional and 7,882,610 state and regional provisions are held). **Example (lead):** Philippines, Republic Act 12317, Section 6: a first term from noon on 30 October 2026 to noon on 30 June 2031, against the three-year term in Article X, Section 8 of the Constitution. The arithmetic is mechanical; whether the limit applies is not.

```bash
python3 -c 'import datetime as d; a, b = d.date(2026, 10, 30), d.date(2031, 6, 30); print((b.year - a.year) * 12 + b.month - a.month, "months")'
```

**Limits:** powers change over time, so each act must be checked against the power in force when it was made; dated lists of powers are not yet collected. The [bill linter](bills.md) lists constitutional court decisions on the provisions a bill changes, as leads.

### The boundary of international and national law

National law that cites, ratifies or transposes international and EU law. **Automated:** references in national law to EU acts that are no longer in force: 4,360 of the confirmed dead references come from this check. It finds each EU act a national provision cites (with the engine's citation forms per language), looks up its status and end date in the EU publications register, and keeps only operative text ([pipeline/checks/refs_evidence](../../pipeline/checks/refs_evidence), `eu.py`; it runs on the lint server, with the engine and a local copy of the register). **Example:** Ireland, Companies Act 2014, s. 1086: "Directive 2004/39/EC", repealed with effect from 3 January 2018 by Directive 2014/65/EU (http://data.europa.eu/eli/dir/2004/39/oj). Public transposition records exist for some countries: Estonia's `eu-nim/` holds 4,015 records of national measures as notified to the EU.

```bash
get ireland-law "$IE" acts/2014/38-companies-act-2014/section-1086.md
grep -oE 'Directive [0-9]{4}/[0-9]+/EC' ireland-law/acts/2014/38-companies-act-2014/section-1086.md | sort -u
get estonia-law "$EE" eu-nim/2000/136029.json
python3 -c 'import json,sys; r=json.load(open(sys.argv[1])); print(r["title"], r["entry_into_force"], r["transposes_celex"], r["notification_date"])' estonia-law/eu-nim/2000/136029.json
```

**Not automated: treaties and transposition wording.** 5,577 pairs of treaty provisions were compared by readers; the two findings in the progress report are leads: Croatia's ratifying act renders the Civil Law Convention on Corruption, Article 9, with "ili" (or) where the treaty has "and"; Ireland's Liability for Defective Products Act 1991, s. 2(3), makes the injured person ask the supplier, where the EU Court read Directive 85/374, Article 3(3), as requiring the supplier to act on its own initiative (C-358/08, para. 58). **Limits:** a reference to a repealed directive can be lawful (the citing act may intend the old text, or a later act may say references are read as references to the new one: guarded); official tables linking each national clause to each international duty are mostly not public; a wider national rule need not breach a treaty.

### One law in several versions

The same provision in two editions (before and after an amendment) or in two languages that are equally authentic. **Amendments:** an instruction that cannot be carried out (the words to strike are not there) is found by comparing editions (engine kind `failedAmendment`, under Wording); the history itself is in Git ([collect](collect.md)). **Languages:** 80,169 article pairs were compared (mostly Tunisia, Arabic and French); the 10 confirmed differences are in South Africa's Constitution, where section 240 says English prevails. **Example:** Section 46(1) caps the National Assembly at 400 members in English and "4000" in isiXhosa (official texts: https://www.justice.gov.za/legislation/constitution/SAConstitution-web-eng.pdf and the isiXhosa edition on the same site). The check compares the figures of the two texts of one provision:

```bash
python3 -c 'import re; en="no more than 400"; xh="bengekho ngaphezulu kwama-4000"; f=lambda t: re.findall(r"\d+", t); print(f(en), f(xh), f(en) == f(xh))'
```

**Limits:** the language texts are taken from official PDFs and aligned by provision number; a difference counts only where both texts are authentic and the figures must agree. Word differences need readers. Most repositories hold one language.

### Implementation

Rules that promise a later act that was never made, acts whose start was left to a later decision that never came, time limits extended after they had run out, and names of bodies or currencies that no longer exist. 569 outdated names and 48 expired rules are confirmed. **Detected:** outdated names and withdrawn currencies by the engine's `staleName` check against tables of renamed bodies and currencies (not shipped); lapsed and late-extended time limits by the vulnerability detectors (Poland: 878 lapsed time limits flagged, most lawful); promises of secondary rules are extracted by `promised` in `pipeline/checks/modules/cross.py` (an extraction, not an error; it needs `cross_pt.json.gz`, not in this repository). **Not automated:** whether a promised act was ever made, or a commencement order ever issued, needs the official register, which we read for some countries only; such findings are leads until checked by a reader against the register. **Limits:** a passed date is often lawful (a one-off deadline, a transitional rule); repealed provisions kept for history are not errors.

## Expected output

```text
['forint forint']
Except as provided by section 36
Exemption from section 35(1). (Repealed)
2015-04-31: day is out of range for month
(1) (2) (3) (3) (4)
1 files, 1 flags
nc-03 96 '3) Dokazi iz stavka 3. ovoga članka'
1 files, 1 flags
impossible 86 'au moins 4 ans et moins de 4 ans'
1 files, 1 flags
gaps 81 '20 to 49 employees | C\n\n- (d) more than 50 employees'
Lapsed time limits,878
Repeal gaps,6
Same-day conflicts,21
Retroactive or pre-publication dates,78
Stale amounts,2
References to deleted provisions,2
References to repealed placeholders,37
Duplicate numbering,4
56 months
Directive 2004/39/EC
Autoveoseadus 2000-10-01 ['32006L0001'] 2006-10-05
['400'] ['4000'] False
```

The engine lines are at the end of the transcript: `extraWord` for the Hungarian file ('forint forint': the word is printed twice), `figureSlip` for 31 April ('2015. április 31.': no such date) and for 10 lek (the words say 10000000, the figures 10).

## Scale it up

Run the same checks over whole repositories: [lint](lint.md) for the engine and the modules, [trees](trees.md) for checks on parsed structure, then [confirm](confirm.md) a random sample of each kind and [count](database.md).

## Limits

- Each kind's limits are given above. In general: a detector raises flags; only a reader or the official page makes an error. Kinds with few confirmations (contradictions, gaps, language differences) rest on a few countries and must not be read as rates.
- Not automated today: friction between levels, treaty translation and transposition wording, whether promised acts were made, wrong references (mostly). These rely on readers and stay leads unless confirmed; clashes with higher law always stay leads.
- Not public: official act status joined from registers, the reference tables (EU acts, renamed bodies, currencies), the readers' records and the errors database itself.

## Where the code lives

- Standalone modules: [pipeline/checks/modules](../../pipeline/checks/modules); reference evidence checks: [pipeline/checks/refs_evidence](../../pipeline/checks/refs_evidence); trees: [compiler](../../compiler); solver questions: [formal/z3](../../formal/z3).
- The engine (`lawlint/detectors`: `wording.py`, `punctuation.py`, `figures.py`, `numbering.py`, `refs.py`, `refdata.py`, `outdated.py`) is on the lint server ([lint](lint.md)).
