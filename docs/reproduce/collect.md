# 1. Collecting law as versioned history

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/collect-2026-12-17.txt)

## What it does

Each country's law is held as a public Git repository, `github.com/lexifina/<country>-law`. One file holds one provision (an article, section or paragraph). Each commit is one change to the law, dated by the day the change took effect, with the publication it came from in its message. `git log` on a file is then the history of that provision, and the tree at a commit is the law on that day as far as the repository holds it.

## What you need

- Git 2.43 or later and Python 3 (tested with 3.12.3). Network access to github.com. No account.
- About 250 MB of disk and one minute for the sample (a history-only clone of Estonia, 233,622 commits; the text of a file is fetched only when you read it).
- The pinned commit used below: estonia-law `cef0007f8c4a292578f9eb76c441e86bb2605f75` (11 December 2026). Later commits add law; the history before the pin does not change.

## Run it on a small public sample

The history of § 156 of the Estonian Constitution (local council elections), from the original text of 1992 to the change in force on 1 March 2026.

```bash
set -euo pipefail
git clone -q --filter=blob:none --no-checkout https://github.com/lexifina/estonia-law.git estonia-law
cd estonia-law
pin=cef0007f8c4a292578f9eb76c441e86bb2605f75
git cat-file -t "$pin"
git ls-tree -r --name-only "$pin" | wc -l
git ls-tree -r --name-only "$pin" | cut -d/ -f1 | sort | uniq -c | sort -rn | head -5
git log --format='%ad %s' --date=short "$pin" -- ps/para-156.md
v=($(git rev-list --reverse "$pin" -- ps/para-156.md))
git log -1 --format='%(trailers:key=Issuer,key=Adopted,key=Published,key=In-force,key=Source)' "${v[3]}"
git diff --word-diff=plain "${v[2]}" "${v[3]}" -- ps/para-156.md | grep -F '{+'
on=$(git rev-list -1 --before=2020-01-01 "$pin" -- ps/para-156.md)
git log -1 --format='law on 2020-01-01: version of %ad' --date=short "$on"
git show "$pin:corpus.json" | python3 -c 'import json,sys; c=json.load(sys.stdin); print(c["dates"]["commit"], c["history_from"], c["record_to"])'
cd ..
```

## Expected output

```text
commit
263129
 217954 riigikogu
  35332 seadused
   5349 kov
   4015 eu-nim
    271 maarused
2026-03-01 PS § 156 (RT I, 11.04.2025, 1)
2025-07-09 PS § 156 (RT I, 11.04.2025, 1)
2015-08-13 PS § 156 (RT I, 15.05.2015, 1)
2005-10-17 PS § 156 (RT I 2003, 29, 174)
1992-07-03 PS: algtekst (RT 1992, 26, 349)
Issuer: Riigikogu
Adopted: 2025-03-26
Published: 2025-04-11 (RT I, 11.04.2025, 1)
In-force: 2025-07-09
Source: https://www.riigiteataja.ee/akt/111042025001
... hääleõiguslikud selle omavalitsuse maa-alal püsivalt elavad {+Eesti kodanikud ja kodakondsuseta+} isikud ...
law on 2020-01-01: version of 2015-08-13
in-force 1992-07-03 2026-10-01
```

The diff line is shortened here. The folders are parliamentary records (`riigikogu`: acts as adopted, drafts, votes), consolidated acts (`seadused`), Tartu city council acts (`kov`), EU transposition records (`eu-nim`) and regulations (`maarused`); the Constitution is `ps`. Five versions of § 156: the 2025 amendment limits the vote in local elections to Estonian citizens and stateless residents. The commit date is the date in force (`corpus.json`: `"commit": "in-force"`); the `Source` trailer is the official page of the amending act. `git rev-list -1 --before=DATE` gives the version in force on a date.

## Scale it up

- Every country: the list of public repositories (`-law` and `-caselaw`) is in [public.txt](../../verification/reproduce/public.txt); [trees](trees.md#3-get-the-laws) shows how to list them yourself and how to download pinned archives without history. A full clone with text can need tens of GB for a large country.
- Each repository describes its own source, period and gaps in `README.md`, `FRESHNESS.md` (how current it is) and `WATCHING.md` (which official sources are watched); `corpus.json`, where present, states what each commit date means and how far the history reaches.
- Read a whole act on a date: `git archive $(git rev-list -1 --before=DATE $pin) ps | tar -x`.

## Limits

- **Dates are those each record gives.** Most repositories date a change by the day it took effect; some only by enactment or publication, and some hold the current text only (no history). `corpus.json` or the README says which. A repository never invents a missing date.
- **Not held as dated changes:** commencement orders and conditions that decide when or to whom a change applies, transitional and saving rules that keep older text alive for some cases, and changes that alter how a provision applies without changing its words. The text on a date may therefore not be the whole law that applied on it.
- **Partial coverage.** Each repository holds the law its README names (for Estonia: acts, regulations, local acts and parliamentary records; not every historical edition). "Not found" means not in the record. How much is held is measured in [coverage](coverage.md).
- **Not public:** the census of official registers used to count what exists, scans whose text cannot yet be searched, records held as index entries only, the separate tax collection, and court decisions from sources whose terms do not allow republishing. The public substitute is the public repositories themselves and their stated counts.
- The text is copied from official publishers. For anything that matters, read the official page named in the `Source` trailer.

## Where the code lives

- Each country repository holds its own fetch and build tools (for Estonia `tools/seisuga.py`, named in `corpus.json`).
- The compiler reads these repositories as its input; the front ends that turn them into trees are in [compiler/frontends](../../compiler/frontends) ([trees](trees.md)).
