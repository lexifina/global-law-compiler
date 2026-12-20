# 5. Confirmation: from a flag to a counted error

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/confirm-2026-12-17.txt)

## What it does

A detector's flag is not an error. A flag becomes a counted error in one of three ways:

1. **Two independent readers.** Each reader gets the passage, its place and the official link, and a neutral question ("Is anything wrong in this passage? If so, quote the words and say what is wrong."). Readers never see our claim: not the kind, the flagged words, the explanation or how it was found. Readers do not see each other's answers. A third reader may be asked to explain the apparent fault away (an amendment, a quotation, a lawful repeal). The finding counts when two readers name the same fault and nobody rules it out.
2. **The official page.** The finding counts when the official publication shows the same words (our copy is not the cause).
3. **A validated check.** A kind of check is tested on a fresh random sample, in one language, against the official texts; if it passes, its findings count without individual readings (in the database: `how` = "kind passed the random test: ..."). 305 findings count this way, all of one kind (unpaired round parentheses in UK provisions).

Any reader can rule a finding out. **Random re-checks** draw confirmed findings again for new readers; a finding that fails is **withdrawn** and leaves the total (nothing is ratcheted; additions and withdrawals are both logged). A clash with higher or international law is never confirmed this way: it stays a lead until a court or parliament decides.

## What you need

- This repository, Python 3 (tested with 3.12.3), curl, network access. No reader is needed to run the sample; to confirm findings for real, two or more readers of your choice (people, or automated readers you can run independently of each other and of the detector).
- Under 5 MB and a few seconds.

## Run it on a small public sample

Make flags for three public provisions, draw a seeded random sample and write the **blind packet**: what each reader sees. It holds an id, the place, a window of the text around the flag and the question, but not the flagged words, the kind or the reason; the official link goes with it (below).

```bash
set -euo pipefail
: "${GLC:?set GLC to your compiler checkout}"
get() { mkdir -p "$(dirname "$1/$3")"; curl -q -fsSL --max-time 60 "https://raw.githubusercontent.com/lexifina/$1/$2/$3" -o "$1/$3"; }
get belgium-law e8cd25c79c43ecba00a96c817c8ed19cb209c485 loi/defense-nationale/2018/2018040552/text.md
get canada-law f7de6251d01d89608881bdccf635c1a4ee41c9f8 SOR-2010-120/text.md
get andorra-law a4fbdda050f1109299dc8123311176a5d4afbc92 lleis/2018-031/article-108.md
python3 -I "$GLC/tools/scan_modules.py" --lang fr belgium-law > flags.jsonl
python3 -I "$GLC/tools/scan_modules.py" --lang en canada-law >> flags.jsonl
python3 -I "$GLC/tools/scan_modules.py" --lang ca andorra-law >> flags.jsonl
python3 - flags.jsonl <<'PY' > packet.jsonl
import hashlib, json, random, sys
rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
for r in rows:
    r['id'] = hashlib.sha1(f"{r['module']}:{r['check']}:{r['file']}:{r['start']}".encode()).hexdigest()[:16]
sample = random.Random(17).sample(rows, min(3, len(rows)))
for r in sorted(sample, key=lambda r: r['id']):
    text = open(r['file'], encoding='utf-8').read()
    a, b = max(0, r['start'] - 200), min(len(text), r['end'] + 200)
    print(json.dumps(dict(id=r['id'], place=r['file'], passage=text[a:b],
                          question='Is anything wrong in this passage? If so, quote the words and say what is wrong.'),
                     ensure_ascii=False))
PY
wc -l < flags.jsonl
python3 -c 'import json,sys; [print(r["id"], r["place"], sorted(r)) for r in map(json.loads, open(sys.argv[1]))]' packet.jsonl
```

Give `packet.jsonl` to each reader separately, with the official link of each place (in the database each finding carries it; for this sample: the Belgian Justel page, the Canadian Justice Laws page and the Andorran official bulletin). Record each answer as one row of `verdicts.csv`: `id,reader,verdict,saw_claim`, with `verdict` = `error` (and the words match the flag), `not_error` or `unsure`, and `saw_claim` = `no` unless the reader was shown the claim. Then count with the rule above: [database](database.md) does it with `tools/errors_db.py`.

## Expected output

```text
1 files, 1 flags
1 files, 1 flags
1 files, 1 flags
3
0362f65d45823a12 canada-law/SOR-2010-120/text.md ['id', 'passage', 'place', 'question']
bde17722f2649fe3 belgium-law/loi/defense-nationale/2018/2018040552/text.md ['id', 'passage', 'place', 'question']
e92c0f7b28e3a46c andorra-law/lleis/2018-031/article-108.md ['id', 'passage', 'place', 'question']
```

Three flags, all in the sample; each packet line holds only `id`, `passage`, `place` and `question`. The id is the first 16 hex digits of the SHA-1 of module, check, file and offset, so the same flag gets the same id in every run.

## Scale it up

- Draw a random sample per kind and language, not the strongest flags: the share confirmed in a random sample is the measured precision of a check, and a high enough share on a fresh sample in one language is how a kind is validated (route 3).
- Keep every packet, every answer and what each reader was shown, so that a later audit can see that the claim was hidden.
- Re-check: draw again from confirmed findings at random, with new readers; withdraw what fails, and log both directions.

## Limits

- **Readers can share a mistake.** Two readers can agree on a mistranslation or miss a saving clause that makes the words lawful; agreement is evidence, not proof, and does not decide how a court would rule.
- **The reading records are not public.** The answers behind the 31,353 confirmed errors, and the packets, are held on the lint server; this page reproduces the protocol, not those readings. For most findings the public check is the official page: open it and read the words.
- **Blindness depends on the packet.** A window that is too small points at the flagged words; one that is too large hides them. The packet above is a sketch of the method; the production packets mask the discovery method and the kind.
- **The validated-check route rests on one kind today** (UK unpaired parentheses, 305 findings), tested on one fresh random sample; it does not carry over to other kinds or languages.
- The readers used for the count were automated readers run independently of each other and of the detectors, not lawyers. Your own readers can be anyone who reads the language; record who they are and what they saw.

## Where the code lives

- Blind packets and verdicts are built in the ledger: [pipeline/ledger/detect](../../pipeline/ledger/detect) (`build.py` joins readings, official checks and withdrawals into findings; it needs the separately staged store), [pipeline/ledger/coverage/total.py](../../pipeline/ledger/coverage/total.py) (one total, nothing ratcheted, history kept).
- Validation of checks and their samples: [formal/admission/quality](../../formal/admission/quality) and [formal/admission/STANDARD.md](../../formal/admission/STANDARD.md).
- The counting rule as a small tool: [tools/errors_db.py](../../tools/errors_db.py) ([database](database.md)).
