# Linting a bill: a worked example

`tools/lint_bill.py` reads a bill and checks it against the law we hold for its country. This folder runs it on a real bill
and keeps what it found.

**The bill.** Czech government bill, Chamber of Deputies print 376/0 (10th term), sent to members on 26 November 2026:
it amends the Criminal Code (zákon č. 40/2009 Sb.), the Code of Criminal Procedure (zákon č. 141/1961 Sb.) and the
Road Transport Act (zákon č. 111/1994 Sb.): confiscation of a motor vehicle, a new offence of endangering road traffic,
harsher penalties for drink- and drug-driving and for organised drug dealing. Official text:
<https://www.psp.cz/sqw/text/orig2.sqw?idd=283392>. Its text, as extracted from that PDF, is in the public law
repository at `navrhy/snemovna/2025/376/t037600.md`.

**Why Czechia.** One public repository, <https://github.com/lexifina/czechia-law>, holds what a bill check needs: every
consolidated version of the Collection of Laws from e-Sbírka, the Chamber's prints and their state, the statutory
definitions (CzechVOC), the EU acts the Czech acts transpose, decisions of the Supreme and Constitutional Courts and
the Supreme Administrative Court's records. Czech amendment
instructions follow fixed forms ("V § 274 odst. 2 se slova „…“ zrušují"), which a reader can parse.

## Run it

Python 3.8 or later and git; nothing else to install. From an empty folder:

```sh
# 1. this repository
git clone https://github.com/lexifina/global-law-compiler glc

# 2. the public law repository of Czechia, only the folders the linter reads
git clone --depth 1 --filter=blob:none --sparse https://github.com/lexifina/czechia-law
git -C czechia-law sparse-checkout set sb sbms eu local data/czechvoc navrhy/data navrhy/snemovna/2025

# 3. lint the bill against the law in force on 17 December 2026
python3 glc/tools/lint_bill.py --country cz --law czechia-law \
    --bill czechia-law/navrhy/snemovna/2025/376 --date 2026-12-17 --without-courts --out out/376

# 4. the same with the top courts' decisions held in the repository (adds about 2.6 GB)
git -C czechia-law sparse-checkout add caselaw/nejvyssi-soud caselaw/ustavni-soud caselaw/nss
python3 glc/tools/lint_bill.py --country cz --law czechia-law \
    --bill czechia-law/navrhy/snemovna/2025/376 --date 2026-12-17 --out out/376-courts
```

`RUN.txt` is the transcript of these commands in a clean folder on a Linux server, with sizes and times; it also runs
the bill with `--scope constitution` and the control below. `output/` holds what each run wrote: `report.txt`,
`report.html` and `findings.json`.

## Options

| Option | Meaning |
| --- | --- |
| `--country cz` | The country. Czechia has a bill reader; any other code runs only the language checks in `pipeline/checks/modules` on the bill's text and says so. |
| `--law PATH` | A clone of the country's public law repository. |
| `--bill PATH` | The bill's text (Markdown or plain text), or a print folder such as `navrhy/snemovna/2025/376`. |
| `--date YYYY-MM-DD` | Lint against the law in force on this day (default today). |
| `--scope constitution\|legislation\|all` | Which levels of our taxonomy the amendment, reference and term checks cover: the constitution (Ústava, the Charter and constitutional acts); legislation (national acts and secondary law, or the levels named with `--levels acts,secondary,regional,local`); or all of them (default). |
| `--with-international` / `--without-international` | Check the EU acts and treaties the bill cites and the EU acts the amended acts transpose (default with). |
| `--with-courts` / `--without-courts` | List decisions of the top courts that cite the provisions the bill changes (default with). `--court-levels J1,J2,J3,J4` picks the courts: J1 highest ordinary, J2 constitutional, J3 highest specialist, J4 international. `--courts-extra J2=PATH` adds decisions from a folder with `decisions.csv` and `text/<decision_id>.txt`. |
| `--out DIR` | Where `report.txt`, `report.html` and `findings.json` go. |
| `--fast` | Read the bill and check its instructions and citations only; skip the scans of the whole law (references elsewhere, other pending bills, defined terms). |
| `--jobs N` | Processes for reading court decisions (default up to 4). |

## What it checks

Every finding names the bill's point, the provision, the words and the official link (the act on e-Sbírka, the
bill on psp.cz, the decision on the court's site).

- **Slips** in the bill's own text: the detectors in `pipeline/checks/modules` that apply to Czech; numbering of parts,
  articles, points, inserted paragraphs and letters; quotation marks that do not pair; a penalty range whose lower
  bound is not below its upper bound; a doubled word; an act named with a title that is not the one we hold; and,
  with the repository's history, the list of amending acts after "ve znění".
- **Amendment instructions**: the unit each instruction names exists on the date; the words it replaces, strikes or
  inserts after are in that unit; a new section or paragraph does not exist already; renumbering covers every unit
  that follows. The instructions are applied in order to a copy of each act, so later points and references are read
  against the text as the bill leaves it. Instructions the reader does not understand are listed as not read.
- **References**: every provision the bill's new words cite exists, and is in force on the date, as the bill leaves
  the act; provisions elsewhere in the law (all levels in scope) that cite a unit the bill renumbers or repeals and the
  bill does not update.
- **Collisions with other bills**: bills of the same term that are not law in our record and change a section this
  bill changes. A mismatch on such a section, or in an act whose amending acts the bill lists but our record lacks,
  becomes a lead, with that reason, rather than an error.
- **Defined terms**: a short name or definition the bill introduces that the amended act already has; a long form
  used where the act defines a short name; a multi-word term new to the amended act that another act defines
  (from CzechVOC).
- **Higher law, as leads only**: a clash with higher law is a lead until a court or parliament decides. EU acts the
  bill cites that are not in force or not held; EU acts the amended act transposes that share distinctive words with
  the changes; constitutional court decisions on the changed provisions and the constitutional articles they cite; a
  fixed commencement date that has already passed.
- **Courts**: decisions of J1 to J4 we hold that cite each changed section (newest first).

## What it found

All 17 instructions of print 376 were read; 14 match the law in force as we hold it (record to 13 November 2026).
Nothing in the bill is reported as an error. The three that do not match are one finding:

- **The bill is written against text another bill would make.** Point 13 of Čl. I renumbers paragraphs 4 to 6 of
  § 283 of the Criminal Code as 5 to 7, but § 283 has five paragraphs today. Point 1 replaces "§ 283 odst. 5" in
  § 88(2)(c), and Čl. II point 1 replaces "§ 283 odst. 4, 5" in § 73a(1) of the Code of Criminal Procedure; both
  provisions say "§ 283 odst. 4" and "§ 283 odst. 3, 4" today. Government bill print 207 (second reading) inserts a
  new paragraph 2 in § 283 (mercury), and print 376's list of amending acts ends with an act not yet published
  (".../2026 Sb."). So these are **leads**, with that reason: if print 376 passed without print 207, the two
  references would point at the wrong paragraphs (the tool lists both as stale references).
- **Collisions with other pending bills**: prints 7, 111, 207 and 213 also change § 88 of the Criminal Code, prints
  207 and 216 also change § 283, print 207 also changes § 73a and print 111 § 88a of the Code of Criminal Procedure.
- **Defined terms**: the new § 103a and § 273a use "motorové vozidlo", "zastavení vozidla" and "účastník provozu na
  pozemních komunikacích", which the Criminal Code does not define and the Road Traffic Act (361/2000 Sb.) does.
- **Courts** (step 4): Supreme Court decisions we hold that cite each changed section (for § 283, the drug offence,
  more than eight hundred). The public repository's Constitutional Court decisions end in 2005, before the Criminal
  Code of 2009, so no constitutional lead comes from it.
- **Higher law**: no EU lead (none of the 55 EU acts the Criminal Code transposes shares three distinctive title words
  with the changes) and a commencement date (1 January 2028) after the date of the run.

`output/376-server-courts/` is the same run with our fuller court holdings (Constitutional Court decisions 1993 to
2026 and Supreme Administrative Court texts), which are held for reading only and are not in the public repository.
It adds one lead per changed section from Constitutional Court decisions, ranking the articles those decisions cite
more often than the court does in general. For § 102 (confiscation of a thing, next to the new § 103a) that is
Charter Art. 39, Art. 1 of Protocol 1 to the Convention and Charter Art. 11 (property); for § 88a of the Code of
Criminal Procedure (call data) Charter Art. 13 (secrecy of correspondence).

**The control** (`control.py`, `output/control/`): the bill with six planted slips. All six are found. Three are
errors: the penalty range "na šest let až pět let", the missing § 253 odst. 4 and the words "zaměstnanec". Three are
leads, each with its reason: the new § 102a that already exists and the reference to § 70 odst. 9 (other pending
bills, prints 102 and 111, change those sections too, so the tool cannot tell whose text the bill follows), and the
skipped point number (a line lost in PDF extraction looks the same). The planted § 102a also leaves the bill's own
references to § 103a dangling, and the tool reports both.

**How far to trust it.** On this bill every finding was checked by hand against the texts. On the other bills of the
term the error findings are not yet reliable: in hand checks of random samples most came from our reading of the
extracted PDF or of the held text (points sharing a line, footnote marks, letters written on one line, long
renumbering chains in omnibus bills), not from the bills. Read errors on other bills as places to check.

## What does not work from the public repository alone

The tool degrades instead of failing, and lists each part it could not run under "Not checked".

- `pipeline/checks/modules/refs.py` and `cross.py` need data files that are held separately; without them only `text.py`
  and `logic.py` run (`logic.py` has no Czech checks).
- History: the date checks read the latest text in the clone; the list of amending acts and texts on an earlier day
  need the repository's full history (`git clone` without `--depth`; several gigabytes).
- Courts: the repository holds Constitutional Court decisions from 1993 to 2005 only, Supreme Court decisions from
  2000 to 2019 and the published collection since, and Supreme Administrative Court decisions from 2003 as metadata
only (no texts, so their citations cannot be read; the report says so). Our fuller
  holdings are kept for reading only and are not published; `--courts-extra` reads such a folder where one is held.
  No international court (J4) is in the repository.
- The EU transposition table links acts, not provisions, so the EU leads are weak by design.
- Only Czech bills are read. Other countries get the language checks on the bill's text and nothing else.
- Instructions on acts outside `--scope` are still read, so that their changes feed the court and higher-law checks,
  but they are not checked against the text and say so.
- Not read yet: instructions on parts, titles, chapters and divisions, footnotes, sentences given by number ranges,
  annexes and tables. They are listed as not read.
