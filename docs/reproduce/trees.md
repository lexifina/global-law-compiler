# 2. Parsing into syntax trees, and the identity of provisions

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/trees-2026-12-17.txt) and the fuller [run record](../../verification/reproduce/RUN-2026-12-17.md)

## What it does

The compiler turns each held provision into a **legal syntax tree**: an instrument, its provisions and their paragraphs, points and labels, each node tied by byte spans to the exact words of the source, in plain JSON Lines tables with a content-addressed store of the text. A tree tells you which article a paragraph belongs to and which list a point belongs to, so that checks can follow the structure instead of guessing from the text ([lint](lint.md), numbering check below).

**Identity.** The same provision must be recognisable across rebuilds, amendments and languages. The rules are in [IDENTITY](../../compiler/IDENTITY.md): a provision is cited by a permanent, opaque **provision key** together with an **expression key** (the hash of one version's normalised text) and a dated address for readers. Only the store's resolver mints permanent keys; the occurrence keys of one build are local. A key is kept across amendments at the same address or across documented moves; a split or merger gets new keys with lineage; a repeal leaves a tombstone. Each language version is a separate expression of the same work, carrying its language and, where known, whether it is authentic; the Belgian and Swiss [multilang](../../compiler/frontends/multilang) front end builds such trees, with provisional expression names.

**Choose a path.** For a quick end-to-end example, do §§1–2 and [build six trees and a source-linked IR](#quick-start-six-polish-trees-and-a-source-linked-ir). No full law archive needed. For a whole shard, start with Japan: one public archive, one inventory and one shard. The complete example builds three different [accepted pilots](../../ACCEPTANCE.md) at their **reviewed commits**, not today's default parsers. First set `GLC` as shown in §2. For the complete example run the seven **bash** blocks in order, in one Bash shell. The **sh** blocks are setup, alternatives or optional checks; use Bash for those too. For Japan alone, change `names` as indicated and skip the Estonia and Poland builds and the optional checks that need them. All three need the Estonia **compiler** export for verification.

| Source | Input contract | Output tested | Trees | Nodes |
|---|---|---|---:|---:|
| [Estonia](https://github.com/lexifina/estonia-law) | Statute and constitution provision files; default ownership filter | Full eligible pass, not every file | 34,061 | 102,183 |
| [Japan](https://github.com/lexifina/japan-law) | Law listings, order files and per-file routing | Full inventory; shard 00 of 228 | 1,981 | 9,209 |
| [Poland](https://github.com/lexifina/poland-law) | Act-grouped provisions, division headings, stated counts and effects | Shard 00 of 74 | 1,990 | 5,998 |

The build produces JSON Lines tables: raw-source references, text, acquisition, rendition, tree and node records, plus two additional tables on Poland. These are the intermediate records you can regenerate here. There is **no general semantic IR stage** in these pilots. The quick start separately uses a later, specialised extractor from the proof project. This is not a full-world pass, a release, or a reproduction of the database of confirmed errors. See the [test log, including a failed first comparison](../../verification/reproduce/RUN-2026-12-17.md).

## What you need

### 1. Machine and access

Tested on Ubuntu 24.04.5 LTS, case-sensitive Linux filesystem, Bash, Git 2.43.0, Python 3.12.3 (venv with pip 24.0). For the three-repository run allow at least 12 GiB free **besides** the compiler checkout and over 1.3 million free inodes for this run. Use a local disk; storing thousands of small files durably can take minutes. Use a disposable directory, without private data. The package list below passed a dry run (`apt-get -s install` with the same arguments); the packages were already installed. `zstd` is for [proofs](proofs.md). If missing:

```sh
sudo apt-get update
sudo apt-get install -y bash ca-certificates curl git tar gzip coreutils findutils diffutils grep python3.12 python3.12-venv zstd
```

No third-party Python packages, database, Lean or solver are needed to generate or compare the examples. The optional adapter tests use the exact five packages in §6. The separate proof project has its own prerequisites ([proofs](proofs.md)).

The builds on this page use pinned earlier revisions of the compiler, [lexifina/global-law-compiler](https://github.com/lexifina/global-law-compiler), and **that history is not public**. From this repository you can list and inspect the public laws and fetch the source pins printed below, but the pinned builds cannot be repeated without the earlier revisions.

## Run it on a small public sample

### 2. Get the compiler and freeze the inputs

Reader checkout (not tested over the private remote). Use a full clone, not a source ZIP or shallow history. Keep this guide's helper files at the supplied guide revision; the historical commits predate them. Record that revision as well. The reference commit for inspecting interfaces and acceptance here is `5c9dde12f077f8a1ef023568f01fd6704c6dd54a`. The **pilot builds** use the six full compiler commits below. The optional IR, lint, proof and extension exercises identify their additional revisions separately.

```sh
git clone https://github.com/lexifina/global-law-compiler.git glc
export GLC=$(cd glc && pwd -P)
git -C "$GLC" rev-parse HEAD
git -C "$GLC" cat-file -t 5c9dde12f077f8a1ef023568f01fd6704c6dd54a  # commit
test -f "$GLC/tools/reproduce.py"  # if missing, obtain the guide revision before proceeding
```

If you already have a full checkout containing this guide, set `export GLC=/absolute/path/to/checkout` instead. Review [pins.sh](../../verification/reproduce/pins.sh) before sourcing it. The trial used local read-only Git history for `git archive` and a separate directory for the files supplied here. With the checkout above, `DIST` defaults to that same checkout. Don't run inside a Python project. All paths below are relative to a new workspace **outside** the checkout.

```bash
set -euo pipefail
: "${GLC:?set GLC to the absolute compiler repository path}"
DIST=${DIST:-$GLC}
work=$(mktemp -d "${TMPDIR:-/tmp}/tree-run.XXXXXXXX")
cd "$work"
printf 'Workspace: %s\n' "$PWD"
export LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH GLC_PL_KEYS
python3 -m venv .venv
source .venv/bin/activate
python --version; git --version
mkdir -p tools verification/reproduce
cp "$DIST"/tools/{reproduce,test_reproduce}.py tools/
cp "$DIST"/verification/reproduce/{pins.sh,ee.json,jp.json,pl.json} verification/reproduce/
source ./verification/reproduce/pins.sh
python -m unittest discover -s tools -p test_reproduce.py
```

Expect Python 3.12.3 and `Ran 9 tests` / `OK (skipped=5)`: the five guide tests need the rest of the repository and are skipped in this workspace (run them in your checkout with `python3 -m unittest discover -s tools -p test_reproduce.py`). These are the pins:

| Variable | Commit | Use |
|---|---|---|
| EE | `21788aced2ab8dd6265275b418e282b5b6786b7f` | EE builder, shared replay harness and store |
| JP | `c995b72d1dd583c04a34bbd3a1f28fed6f454035` | JP builder |
| PL | `e16c3dec65049a9a5ae7f2ffff2203c3c1ac5205` | PL builder **and schema** |
| JH | `c2e0eebc011b7ae91ec324ef1bc678b24d5cf257` | JP build-time harness |
| PH | `c51594e51da5d22c6aeb3757f2eefa9ed7556108` | PL build-time harness |
| ID | `6675c9d3df66487db15295d4ee920ee578570330` | PL identity library |
| estonia | `cef0007f8c4a292578f9eb76c441e86bb2605f75` | estonia-law |
| japan | `b4469f0c4b0a0aaf4b60d7bb9ce1b40783d3b02d` | japan-law |
| poland | `049d739ed5fbef65744456655bda795efeb25305` | poland-law |

Export separate trees. JP and PL expect dependencies that were not tracked on their pilot branches. Do **not** substitute current `main`, use one shared import path or omit `schema/core`: the Polish tree key includes a digest of those files.

```bash
extract() { mkdir -p "$1"; git -C "$GLC" archive "$2" "${@:3}" | tar -x -C "$1"; }
extract ee "$EE" compiler
extract jp "$JP" compiler
extract jp "$JH" compiler/tests/glcv
extract pl "$PL" compiler
extract pl "$PL" schema/core
extract pl "$PH" compiler/tests/glcv
extract pl "$ID" compiler/ids
```

Successful exports are silent. A missing Git object means the local history is insufficient; get the full history before continuing.

#### Quick start: six Polish trees and a source-linked IR

**Optional.** Stay in the §2 workspace. Download the metadata and six numbered paragraphs of one Polish regulation at the §2 commit, not its preamble or a whole shard. Build a local bundle with the pilot frontend, then check it with the same harness as in §5. The expected bytes come from the corresponding records of **saved shard 00**, selected without using our new output. See [fingerprint](../../verification/reproduce/pl-mini.json) and [selection and input hashes](../../verification/reproduce/RUN-2026-12-17.md#six-polish-trees-and-ir). This example uses known disjoint paragraph paths, not the general shard selection procedure.

```sh
set -euo pipefail
act=rozporzadzenie/1984/233
mkdir -p "subset/$act"
for file in README.md par-00{1..6}.md; do
  curl -q -fSsL --max-time 30 "https://raw.githubusercontent.com/lexifina/poland-law/$poland/$act/$file" -o "subset/$act/$file"
  sha256sum "subset/$act/$file"
done
PYTHONPATH=pl/compiler/frontends python - <<'PY'
from pathlib import Path
from pl_prov import run_bundle as rb

root = Path('subset')
act = 'rozporzadzenie/1984/233'
files = []
for f in sorted((root / act).glob('par-*.md')):
    path, data = str(f.relative_to(root)), f.read_bytes()
    assert rb.adapter.is_provision(path)
    files.append((path, data, rb.adapter.git_blob_id(data)))
b, stats = rb.build(files, 'run-p4-pl-gen1-e16', {act: (root / act / 'README.md').read_bytes()})
assert len(stats) == len(files) == 6
b.save('mini')
print(len(stats), 'trees')
PY
python tools/reproduce.py check mini store-mini > mini-report.json 2>mini.check
grep -E '^(C01_source_hash|C03_replay|C03_counts|store )' mini.check
diff -u "$DIST/verification/reproduce/pl-mini.json" mini-report.json
```

Expect seven hashes, `6 trees`, three `6/6` results, 14 objects checked, `bad: []` and no diff. The tree address is `41ac71be576168cf3eedf58a69bbab070f37bdc28d94bf33f5b8513e97e9f2db`. These are six of §4's Polish trees, not six additional cases. Read `mini.check` if the command stops.

Now feed just the six provision bodies to [the source-linked IR extractor](../../formal/z3/compose/) at the [proofs](proofs.md) pin (where it is still `z3/compose`, the layout before 17 December 2026). No solver is needed. The following adapter joins the instrument and provision by tree, checks the printed labels and extracts the exact half-open UTF-8 byte slices. It uses occurrence keys as **local** clause handles, not permanent provision identifiers. Span offsets in the IR are relative to the clause body: add `lo` to locate them in the blob. Keep Python assertions enabled.

```sh
extract project 1cc24ae4dd9d17ea91032307bf4eafc141d5289b z3/compose
compose_pl() {
  PYTHONPATH="$work/project/z3/compose" python - "$1" "$2" <<'PY'
from hashlib import sha256
import json, sys
from pathlib import Path
from extract import extract
from ir import dump

base, dest = map(Path, sys.argv[1:])
act = 'rozporzadzenie/1984/233'
with (base / 'tables/node.jsonl').open(encoding='utf-8') as f:
    nodes = list(map(json.loads, f))
roots = [n for n in nodes if n['kind'] == 'instrument' and n['ext']['act'] == act]
rows, body, titles = [], {}, set()
for i in range(1, 7):
    root, = [n for n in roots if n['ext']['file'] == f'{act}/par-{i:03d}.md']
    titles.add(root['ext']['title'])
    v, = [n for n in nodes if n['tree_id'] == root['tree_id'] and n['kind'] == 'provision']
    assert v['parent_key'] == root['node_key'] and v['label_raw'] == f'§ {i}'
    (h, lo, hi, role), = v['segments']
    data = (base / 'blobs' / h).read_bytes()
    assert sha256(data).hexdigest() == h and 0 <= lo < hi <= len(data) and role == 'closing'
    key = v['node_key']
    body[key] = data[lo:hi]
    rows.append(dict(prov_id=key, seq=i, label_raw=v['label_raw'], text=body[key].decode()))
title, = titles
p = extract(dict(act_id=act, lang='pl', title=title, pp=rows))
ir = p.export()
assert len(body) == 6 and body.keys() == ir['clauses'].keys()
for key, b in body.items():
    assert sha256(b).hexdigest() == ir['clauses'][key]['sha256']
for item in [*p.rules.values(), *p.atoms.values()]:
    s = item.source
    assert 0 <= s.start <= s.end <= len(body[s.clause])
    assert body[s.clause][s.start:s.end] == s.words.encode()
print(p.metrics())
dest.write_bytes((dump(ir, sort_keys=True, separators=(',', ':')) + '\n').encode())
PY
}
compose_pl mini mini.json
echo '1b590577887534a108c7910a42e8fcb9f8a910e8605186402ba6fba53606ad4b  mini.json' | sha256sum -c -
```

Expect `{'provisions': 6, 'represented': 3, 'rules': 5, 'unknown_atoms': 6, 'atoms': 6, 'closed': 0}` and `mini.json: OK`. The output is compact, sorted UTF-8 JSON with one final LF. It includes the six clause hashes and source spans for rules and atoms. **None of the five rules is closed.** Only three paragraphs contributed rules; there are unresolved terms, no effective dates were supplied and no legal conclusion follows. The checksum comes from running the same extractor on the **archived trees**, not from an independently archived IR or a second interpretation. It tests reproducibility, not correctness of the interpretation.

Stop here for the small example, [try the acceptance checks on these files](#run-the-first-six-acceptance-checks-on-real-files), or continue with the same workspace. The full runs use separate directories.

## Expected output

Each step above and below states its exact expected output. In short: the quick start gives `6 trees`, the tree address `41ac71be576168cf3eedf58a69bbab070f37bdc28d94bf33f5b8513e97e9f2db`, `{'provisions': 6, 'represented': 3, 'rules': 5, 'unknown_atoms': 6, 'atoms': 6, 'closed': 0}` and `mini.json: OK`; the full example ends with `MATCH ee`, `MATCH jp` and `MATCH pl` against the saved pilot fingerprints, and the numbering check with `168 168 True []`.

## Scale it up

The sections keep their original numbers; section 7 (Lean proofs and Z3 questions) is now [proofs](proofs.md).

### 3. Get the laws

Optional discovery, without credentials. Public examples include [802 names ending in `-law` and 411 in `-caselaw`](../../verification/reproduce/public.txt) on 17 December. The list is a naming filter, not a catalogue of accepted inputs. The API also returns differently named projects; inspect the whole result for other sources. It cannot enumerate private repositories. Stop on an HTTP error. Counts and HEADs change.

```sh
python3 - <<'PY'
import json, urllib.request
names = set()
for i in range(1, 101):
    url = f'https://api.github.com/orgs/lexifina/repos?type=public&per_page=100&page={i}'
    with urllib.request.urlopen(url, timeout=30) as f:
        page = json.load(f)
    names.update(r['name'] for r in page)
    if len(page) < 100:
        break
else:
    raise RuntimeError('pagination incomplete')
print(len(names), 'public repositories')
for name in sorted(names):
    if name.endswith(('-law', '-caselaw')):
        print(name)
PY
```

**Tested path: public Git archives.** This downloads the pinned snapshot, not a clone or its history. For a public-only session without the guide files, in a fresh directory run `set -euo pipefail` and assign `estonia=...`, `japan=...`, `poland=...` from the table above in Bash. For Japan only **replace the first line below** with `names=(japan)`. Check the commit embedded in the tar header before extraction. `git get-tar-commit-id` reads only the start, so use process substitution, not a pipeline with `pipefail`.

```bash
names=(estonia japan poland)
for name in "${names[@]}"; do
  mkdir "$name"
  curl -q -fSsL --max-time 240 "https://codeload.github.com/lexifina/$name-law/tar.gz/${!name}" -o "$name.tgz"
  got=$(git get-tar-commit-id < <(gzip -dc "$name.tgz"))
  test "$got" = "${!name}"
  tar -xzf "$name.tgz" --strip-components=1 -C "$name"
  sha256sum "$name.tgz"
  find "$name" -type f | wc -l
done
```

Expect 263,129 / 455,607 / 307,635 files respectively. The [log](../../verification/reproduce/RUN-2026-12-17.md) gives observed transport hashes. Servers can repackage an archive; the commit header is a sanity check, not a signature. Investigate any difference before trusting a build. The final comparison covers **emitted** bytes, not everything left out of a tree. For a stronger input check, [recompute each root Git tree ID and compare it with the public commit API](../../verification/reproduce/RUN-2026-12-17.md#full-source-tree-check). This matched for all 1,026,371 files across the three snapshots. If you use the clone alternative, compare `git -C "$name" rev-parse HEAD^{tree}` with the same root ID too.

**Git clone alternative** (instead of the archive loop; not tested). This gets the full history and may need much more space. Use `names=(japan)` on the first line for Japan alone. The pin variables come from §2.

```sh
names=(estonia japan poland)
for name in "${names[@]}"; do
  git -c core.autocrlf=false clone --no-checkout "https://github.com/lexifina/$name-law.git" "$name"
  git -C "$name" -c core.autocrlf=false checkout --detach "${!name}"
  test "$(git -C "$name" rev-parse HEAD)" = "${!name}"
  test -z "$(git -C "$name" status --porcelain)"
  git -C "$name" ls-files -z | tr -cd '\000' | wc -c
done
```

Expect the same HEADs as the three pins in §2, no changes, and the same file counts as for the archives. Use a clean filesystem without checkout filters or line-ending conversion. The builders ignore `.git`; do not add files to the source directories. If a pin is unreachable, request that exact revision, not a nearby one.

### 4. Generate the tables

Run each selected build **once** in the new workspace. Preserve these run labels; some occur in records. Keep each command's working directory at `$work`. For a clean rerun start at §2. [reproduce.py](../../tools/reproduce.py) feeds disk bytes into the pinned EE and PL `run_bundle.build` functions instead of using their site-specific Git readers. It sorts paths, applies the provision selectors, supplies PL act listings and Git blob IDs, and keeps the whole-act collision check for split acts. It leaves the pilots' default ownership rules on. The adapters expect their own pins; changing a directory does **not** update embedded provenance.

#### Japan

```bash
PYTHONPATH=jp GLC_COMMIT=$JP python -m compiler.frontends.jp_git.run_bundle scope --corpus "$PWD/japan" --out scope
gzip -dc scope/FILES.tsv.gz | sha256sum
PYTHONPATH=jp GLC_COMMIT=$JP python -m compiler.frontends.jp_git.run_bundle build --scope scope --dest out/jp --shards 0-0 --workers 1 --run jp-gen3-c995b72
```

Expect 455,607 files, 8,999 laws, 228 shards. The routes are 437,701 `emit`, 9,250 `held` (including listings) and 8,656 `profile` (tax acts). The **uncompressed** inventory hash is `f5c0b0a86af78cbb8c6ff6238c30a6d5773c2c2592e2273995fd05a7375734af`. The build prints `s00 2000 files 1981 emitted` plus elapsed time. `--shards` uses inclusive endpoints.

#### Estonia

```bash
python tools/reproduce.py ee
```

Expect `ee 34734 selected, 34061 emitted`. These are provision files under `seadused/` and `ps/`. The other 673 are routed out of this build, not empty provisions. Inspect `routing` in `out/ee/manifest.json`.

#### Poland

```bash
python tools/reproduce.py pl 0
```

Expect `pl 1990 selected, 1990 emitted`. Shards group provisions by act rather than always filling 2,000 slots. The saved generation is `gen2` even though the run label contains `gen1`.

### 5. Run the error checks and compare content addresses

Read-only inspection of a bundle starts at `manifest.json`, `tables/*.jsonl` and `blobs/<sha256>`. The following command calls `glcv.checks.run_all`, writes passed/checked counts to standard error, then builds an **isolated** [content-addressed store](../../compiler/store/README.md) per example and re-verifies it. It does not stage, promote or publish anything. Never point it at an existing store. It refuses existing destinations. A failed check or nonempty diff stops the run.

```bash
for name in "${names[@]}"; do
  case "$name" in
    estonia) u=ee ;;
    japan)   u=jp/s00 ;;
    poland)  u=pl/s00 ;;
    *) exit 1 ;;
  esac
  code=${u%/*}
  python tools/reproduce.py check "out/$u" "store/$code" > "$code.json" 2> "$code.check" || { cat "$code.check" >&2; exit 1; }
  grep -E '^(C01_source_hash|C03_replay|C03_counts|store )' "$code.check"
  grep -E '"(bundle|tree)_sha256"' "$code.json"
  diff -u "verification/reproduce/$code.json" "$code.json"
  echo "MATCH $code"
done
```

Expected: `MATCH ee`, `MATCH jp`, `MATCH pl` (only `MATCH jp` for Japan alone). `diff` itself is silent. The links are fingerprints **from saved pilot builds**, not output from the new run:

| Pilot | Store tree SHA-256 | Source hash | Tree replay | Stated counts | Objects checked / bad |
|---|---|---:|---:|---:|---:|
| [EE](../../verification/reproduce/ee.json) | `fb60f43a11945daa77ae623692afd8c20377ad0b498293d141a4618ce233380a` | 33,503/33,503 | 34,061/34,061 | 0/0 | 33,510 / 0 |
| [JP](../../verification/reproduce/jp.json) | `2f80048c384fd2f89a08f0612f55421a4c0df6ac9ae4aec2bee781b27b669e70` | 1,930/1,930 | 1,981/1,981 | 0/0 | 1,937 / 0 |
| [PL](../../verification/reproduce/pl.json) | `fa256890c8d382bf5e92964e7a0055e37441ab57632ecc2da800a2a1ba221a6a` | 1,977/1,977 | 1,990/1,990 | 672/672 | 1,986 / 0 |

#### What matches

* Each table's SHA-256 covers the exact file, including order and newlines. Each blob's filename is its SHA-256, rechecked on insertion. The blob index hashes the sorted lowercase addresses, one per line with a final LF. Repeated text can share a blob.
* `tree_sha256` names the **set of tables**, not an individual legal provision. It hashes canonical compact UTF-8 JSON of `{"tables":{"name":{"bytes":N,"sha256":"..."}}}` with sorted keys. The report adds `rows` **after** hashing. Find each individual table address under `tables` in the linked JSON, the blob set under `blobs` and the generated files in `out/ee`, `out/jp/s00` or `out/pl/s00`. `Store.verify()` rereads objects. This doesn't create a release or assign permanent provision IDs.
* `bundle_sha256` covers sorted table names (name then NUL), sorted canonical rows (each followed by LF) and, in filename order, each blob name then its raw 32-byte digest. It is independent of row order. Neither digest covers local paths in runner logs, wall times, stats or the entire manifest. Compare the separate run, implementation, source and key fields too. The [log](../../verification/reproduce/RUN-2026-12-17.md) explains the EE provenance caveat and which archives were available; there was **no promoted release** to compare.

#### How to investigate a failure

Read e.g. `cat jp.check` from the workspace in a new shell if strict mode stopped the previous one. Each of 31 rows is a check name followed by passes/denominator; `0/0` means **no evidence** for that check. There were 21 active checks each on EE and JP and 22 on PL. The helper requires nonzero source hash, text hash, source replay and tree replay; any failed check or numerator shortfall also stops it. For a failed check the harness reports example failures. `C01` tests source/text integrity, `C02` structure, `C03` spans, order, reconstruction and counts, `C04` keys. These are checks on one bundle, not a cross-shard uniqueness proof. No reference corpus was supplied for cross-document resolution.

For a mismatch, inspect the first differing table and check the source pin, routes, run label, line endings and schema export. For instance, from the workspace:

```sh
sha256sum out/pl/s00/tables/*.jsonl
head -n 1 out/pl/s00/tables/tree.jsonl
head -n 1 out/pl/s00/tables/effect.jsonl
```

Use `tree_id` to find nodes, `tree.acquisition` to find the source path and `text_sha256` to read the text blob; offsets are UTF-8 bytes. For the 15 PL effect rows, follow `acting_node` back to its node and check the printed words in `action_span`. A green structural check is not a determination that a repeal, citation or legal proposition is correct. None of these commands writes a finding to a law repository. Do not update expected digests to make a diff disappear.

#### Check numbering in a real tree against the source listing

Optional after EE. The structural tests above cannot tell whether the law itself skips a number. Use the pinned [differential lint](../../compiler/tools/tluse/difflint.py) to compare the printed provision labels in the constitutional trees with the source repository's ordered index. This example deliberately covers **one** simple run of numbered paragraphs, not the preamble. It uses the stored tree order, without sorting away an anomaly.

```sh
extract lint b3d4214e2c1a8c254cb5aed7769bb013e0d4a3d7 compiler/tools/tluse/difflint.py
PYTHONPATH=lint/compiler/tools/tluse python - <<'PY'
import json, re
from pathlib import Path
from difflint import label_num, agree_runs
index = Path('estonia/ps/README.md').read_text(encoding='utf8')
listing = re.findall(r'\[(§ [0-9]+)\]\(para-[0-9]+\.md\)', index)
roots, labels = set(), []
with open('out/ee/tables/node.jsonl', encoding='utf8') as f:
    for row in map(json.loads, f):
        if row['kind'] == 'instrument' and re.fullmatch(r'ps/para-[0-9]+\.md', row['ext']['file']):
            roots.add(row['tree_id'])
        if row['kind'] == 'provision' and row['tree_id'] in roots:
            labels.append(row.get('label_raw'))
a, b = [list(map(label_num, seq)) for seq in (labels, listing)]
if len(roots) != 168 or len(a) != 168 or len(b) != 168 or None in a + b:
    raise ValueError('check numbering scope or labels before comparing')
print(len(a), len(b), a == b, agree_runs(a, b))
print(agree_runs(a[:1] + a[2:], b))
print(agree_runs(a[:1] + a[2:], b[:1] + b[2:]))
PY
```

Expect `168 168 True []`: no discrepancy on this measure. The last two lines are **controls** on temporary lists, not edits to any input or result. Removing the second entry on the tree side only should give `parser_bug / tree_only_gap / 2`; removing it on both gives `candidate_law_fault / numbering_gap / 2`. An index-only gap points to `index_bug`. Treat these as leads. Even a shared gap could be a lawful omission or a shared transcription error. Check amendments, schedule boundaries, restarts and official text. For another source, supply a separate listing and derive the proper reading order; don't compare the tree to an index generated from itself.

This is not the whole legal lint service. Neither this index comparison nor `glcv` reproduces independent confirmation by two readers who don't see the claim, or inspection of the official page. The database behind the [error explorer](https://lexifina.com/global-law/errors) is not shipped here.

### 6. Run the pilot adapter tests

Optional, in the same venv after the builds. These are the three pinned adapter test files, not the full compiler suite. The build itself uses only the standard library.

```sh
python -m pip --isolated --disable-pip-version-check install --no-cache-dir --only-binary=:all: --no-deps pytest==8.4.2 iniconfig==2.1.0 packaging==25.0 pluggy==1.6.0 pygments==2.19.2
for code in ee jp pl; do
  python -m pytest -q -p no:cacheprovider "$code/compiler/tests/$code/test_adapter.py"
done
```

Expect `6 passed`, `20 passed`, `11 passed` in that order. Run folders separately because test modules can share names.

### 8. Extend the work

Return to the §2 tree workspace and venv, not the proof shell. These are independent options.

#### More inputs with an existing parser

With the same JP and PL corpus pins, §4 Japan scope and fresh destinations, try shard 01 of each. This uses the two additional saved fingerprints directly from `$DIST`. For a separate run, repeat both §2 Bash blocks, the §3 archive loop with `names=(japan poland)` and **only** the `scope` and `gzip` lines from §4 before this block. That's how these commands were tested.

```sh
PYTHONPATH=jp GLC_COMMIT=$JP python -m compiler.frontends.jp_git.run_bundle build --scope scope --dest more/jp --shards 1-1 --workers 1 --run jp-gen3-c995b72
python tools/reproduce.py pl 1
for code in jp pl; do
  dir=more/jp/s01
  if [[ $code == pl ]]; then dir=out/pl/s01; fi
  python tools/reproduce.py check "$dir" "more/store-$code-01" > "$code-01.json" 2> "$code-01.check" || { cat "$code-01.check" >&2; exit 1; }
  grep -E '^(C01_source_hash|C03_replay|C03_counts|store )' "$code-01.check"
  diff -u "$DIST/verification/reproduce/$code-01.json" "$code-01.json"
  echo "MATCH $code-01"
done
```

Expect `MATCH jp-01` ([1,743 trees](../../verification/reproduce/jp-01.json), 1,638 objects verified) and `MATCH pl-01` ([1,996 trees](../../verification/reproduce/pl-01.json), 1,917 objects verified). As in §5, an empty diff compares the table addresses, counts, blob set and other fields, not just the number of trees.

To go further, plan space for all outputs and replay stores. For JP, use `--shards 2-227` with a new destination; for PL use `for i in {2..73}; do python tools/reproduce.py pl "$i"; done` (not tested). Check each nonempty bundle in a new store, record the shard ID and compare with an independently obtained reference. There are no fingerprints here for shards beyond 01. Account separately for held, profile and empty routes against the inventory; don't count an empty shard as verified. Check for duplicate bindings and address collisions across shards too. A set of local successes doesn't certify a country.

#### From one provision to a new adapter

There is no universal `build --country` switch. The contract is the **records**, not a common function signature. This small experiment uses the exported [Estonian adapter](../../compiler/frontends/ee_git/adapter.py). From the §2 workspace, without fetching a new law:

```sh
python - <<'PY'
import sys
sys.path[:0] = ['ee/compiler/frontends', 'ee/compiler/tests']
from ee_git import run_bundle
from glcv.checks import run_all
b, stats = run_bundle.build([('seadused/demo/para-001.md', '# § 1. Demo\n\nA.\n'.encode())], 'fixture-only')
rows = run_all(b)[0]
print(len(stats), len(b.rows('node')), [r['check'] for r in rows if not r['ok']])
print([(r['check'], r['num'], r['den']) for r in rows if r['check'] == 'C03_replay'])
bad = b.copy()
h = next(iter(bad.blobs))
bad.blobs[h] += b'!'
print([r['check'] for r in run_all(bad)[0] if not r['ok']])
PY
```

Expected: `1 3 []`, `[('C03_replay', 1, 1)]`, then `['C01_source_hash', 'C01_text_hash', 'C03_replay']`. Only the throwaway copy of the synthetic fixture was changed. This proves that even a small inconsistency can be detected. The adapter defaults to its pilot acquisition metadata; these invented bytes are **not** a valid acquisition. Do not save or submit the fixture as one.

1. **Define the scope.** Choose a publisher and format before a country code. Check licence, redistribution terms, retrieval policy, privacy and relevant dates. Freeze the repository, full commit, ordered file inventory and digest. Distinguish third-party holdings from the issuing authority. Record jurisdiction, level, language, version, provenance and what the source itself claims about counts. Define which files are provisions, indexes, history or exclusions. Explain omissions and settle ownership boundaries with adjacent parsers. Don't silently fall back to HEAD, infer unprinted law, or relabel a pilot's metadata.
2. **Choose a home.** Follow [CONTRIBUTING](../../compiler/CONTRIBUTING.md). Put a new family under `compiler/frontends/<family>/` and its tests with any local `conftest.py` under `compiler/tests/<family>/`. For a new source in an existing family, extend its selector and parser with a regression fixture. Do not edit shared initialisers, test configuration, common fixtures, verifier harness, resolver or store to make a parser pass. Coordinate interface changes with their maintainers.
3. **Implement the mapping.** For example, EE's `emit(out, path, data, keys, run, expression, commit=..., observed_on=..., parser=...)` appends rows and blobs, returning a tree ID and stats. The [runner](../../compiler/frontends/ee_git/run_bundle.py) handles routing and constructs a `glcv` bundle. Make the runner deterministic from recorded inputs, pin the parser, schema and rules in the build specification and preserve independent path/revision acquisitions even when raw bytes share a single SHA-256 source blob. Use [the schema](../../schema/core/) and the harness at the target revision, not this pilot's historical key policy.
4. **Preserve the words.** Record extraction method and digest. For as-received text use UTF-8, NFC and LF; keep raw bytes too. Bind text to source, tree to `acquisition_id` via `acquisition`, and tree to rendition. Give nodes a kind, parent, ordinal and ordered half-open **byte** segments `[start,end)` into the named text. Preserve line breaks, headings, closing material and unsupported spans with an explicit reason; attribution to the wrong neighbour can pass byte replay. Mark uncertainty instead of guessing. Follow a sample from printed words through its segments back to the source and check both the span and what it belongs to.
5. **Separate citation from location.** Follow [IDENTITY](../../compiler/IDENTITY.md). Cite the permanent, opaque provision key **and** the expression key (hash of that version's normalised provision text), with the dated address for readers. Only the store's resolver mints permanent keys. An occurrence `node_key(tree, [ord, ...])` (root path `[]`) is local to one generation. Match rebuilds by expression and address; record the crosswalk and refer ambiguity for review. Retain a key across amendments at the same address or documented moves, mint new keys with lineage on splits and mergers, and tombstone repeals. A changed expression requires downstream review. Neither `glc-s1-ref-v1` on EE/JP nor PL's `identity/1` occurrence keys and provisional labels establish a permanent binding. The replay harness's reference-key recomputation is not a resolver audit.
6. **Test both successes and failures.** Start with [adapter tests](../../compiler/tests/ee/test_adapter.py) and a tiny redistributable fixture. Add Unicode and CRLF, repeated wording in separate acquisitions, missing headings, collisions, numbering restarts, closing lines, damaged input, exclusion and empty inputs. Test a changed word versus a parser-only move, an unchanged rerun, and deliberately broken spans and hashes on test copies. Capture discrepancies, measured coverage and uncomputed checks, not just exit codes.

#### Try the tests before changing a parser

Use §6's pinned packages and §3's Estonian snapshot. This exports a **different** revision from the three pilot builds, so use it for tests, not for regenerating their digests. As above, `GLC` must have the full history. Keep `D` for the acceptance exercise below.

```sh
CANDIDATE=5c9dde12f077f8a1ef023568f01fd6704c6dd54a
git -C "$GLC" archive "$CANDIDATE" compiler schema tools/run_tests.sh ACCEPTANCE.md > candidate.tar
test "$(git get-tar-commit-id < candidate.tar)" = "$CANDIDATE"
mkdir candidate; tar -xf candidate.tar -C candidate
D=$PWD/candidate
export GLC_EE_CORPUS=$PWD/estonia
(cd "$D" && PYTHONPATH="$D" python -m pytest -q -p no:cacheprovider compiler/tests/ee/test_{adapter,labels}.py)
(cd "$D" && PYTHONPATH="$D:$D/compiler/frontends" python -m pytest -q -p no:cacheprovider compiler/tests/test_{clean,planted,planted_scope}.py)
(cd "$D/compiler/tests" && python -m glcv.baseline --help)
```

Expect **43 passed**, **183 passed**, then the CLI usage. This is a subset. The whole EE folder also needs history: if you chose the **full clone** in §3 use `export GLC_EE_HISTORY="$work/estonia"`; otherwise set it to a separate full Estonian law repository containing the tested history. A tar file or extracted snapshot is insufficient. An optional index test needs `pyarrow` and `GLC_EE_INDEX` pointing to a directory containing `provisions.parquet`. Skips are not passes.

For another family, use this **corpus-free** CLML subset after exporting `D` above. It exercises labels, roles, Unicode normalization, population and metadata without a UK law checkout.

```sh
(cd "$D" && PYTHONPATH="$D" python -m pytest -q -p no:cacheprovider compiler/tests/clml/test_{scan_labels,roles,nfc,population,meta}.py)
```

Expect **52 passed**, not a UK build. Running the whole folder here gave one failure and one skip. [The UK runner](../../compiler/frontends/clml/run.py) at this revision expects a separate carrier at `ccc935303d0b971aa7a52cb1e96142cc792725ab`. Its `GLC_UK_CORPUS/data/manifest.tsv` lists 48,325 rows (SHA-256 `449098c1c33cb84e550012b5a8780bd1b7d08260645aae49f62a6868e49d0895`); `GLC_UK_INDEX` points to the directory with `levels.parquet` and `provisions.parquet`. We did not establish equivalence to a public country repository. Do not substitute one by name.

In a full working checkout at your proposed revision (not a pilot export), run the new folder, then all folders in separate processes. Replace `example` below. The latter needs the dependencies of the other families; it was not run here. Inspect test counts as well as exit status.

```sh
family=example
(cd "$GLC" && PYTHONPATH="$GLC" python -m pytest -q -p no:cacheprovider "compiler/tests/$family")
(cd "$GLC" && PY=$(command -v python) bash tools/run_tests.sh)
```

#### Exercise the acceptance CLI with a known fault

Use `D` from the test export and `ID` from §2. This synthetic fixture uses one existing commit as a stand-in for all three pins. It saves the **same** bundle twice, not an independent rebuild. It is only a way to see which checks fire. Do not submit its files as evidence. The `overlap` case should fail even though its two copies agree.

```sh
(
GITDIR=$(git -C "$GLC" rev-parse --absolute-git-dir)
T=$(mktemp -d)
export GITDIR T ID
cd "$D/compiler/tests"
python - <<'PY'
import os
from test_baseline import run, overlap
world = (os.environ['T'], os.environ['GITDIR'], os.environ['ID'])
for case, edit in [('clean', None), ('overlap', overlap)]:
    rows, result = run(world, case, edit=edit)
    print(case, result['rows_1_to_6'])
PY
for case in clean overlap; do
  B1="$T/$case/b1"; RERUN="$T/$case/rerun"; RESULT="$T/$case.json"
  rc=0
  python -m glcv.baseline --repo "$GITDIR" --bundle "$B1/bundle.json" --rerun "$RERUN" --out "$RESULT" || rc=$?
  echo "$case exit $rc"
done
)
```

Look for `clean pass`, `overlap fail`, `clean exit 0`, `overlap exit 1`. Check the actual rows too: `nothing_lost` should drop from 13/13 to 12/13 while the other five are unchanged. This example captures both exits so you can read them; for real submissions require exit 0.

#### Run the first six acceptance checks on real files

Optional. Use the **same Bash shell** and workspace as the [quick start](#quick-start-six-polish-trees-and-a-source-linked-ir), including `extract`, `DIST`, `GLC` and the seven files in `subset`. No full law download, test packages or proof build needed. Run once in a fresh workspace. This exercise answers a different question from the fault example: will separate builds of these six files have the same keys, and can the verifier detect reuse of a build?

First, generate two stores in separate Python processes. Each calls the pinned Polish builder on the input files, **not** on the other store. Record the builder commit in the manifest before saving, as required for review. Check each against the saved shard subset. `CANDIDATE` supplies the verification CLI, **not** the builder.

```sh
set -euo pipefail
CANDIDATE=5c9dde12f077f8a1ef023568f01fd6704c6dd54a
extract review "$CANDIDATE" compiler schema
for side in first second; do
  mkdir "$side"
  PYTHONPATH=pl/compiler/frontends python - "$side" "$PL" "$poland" <<'PY'
from pathlib import Path
import sys
from pl_prov import run_bundle as rb

side, compiler, source = sys.argv[1:]
root, act = Path('subset'), 'rozporzadzenie/1984/233'
files = []
for i in range(1, 7):
    path = f'{act}/par-{i:03d}.md'
    data = (root / path).read_bytes()
    files.append((path, data, rb.adapter.git_blob_id(data)))
assert source == rb.adapter.PIN
b, stats = rb.build(files, 'run-p4-pl-gen1-e16', {act: (root / act / 'README.md').read_bytes()})
assert b.manifest['pin'] == source and len(stats) == 6
b.manifest['commit'] = compiler
b.save(side + '/mini')
PY
  python tools/reproduce.py check "$side/mini" "store-$side" > "$side.json" 2> "$side.check"
  diff -u "$DIST/verification/reproduce/pl-mini.json" "$side.json"
  echo "MATCH $side"
done
```

Expect `MATCH first` and `MATCH second`. Now give each of our six files a source-map entry. Read the expected single heading **from the source**, not from the node count. Link it to a tree by the instrument's file path. This heading pattern is specific to these files; it is not a general counter for legislation. The CLI checks out no code into the working tree but reads the pinned identity rules and checks pins in the full Git history. Keep `GLC` available. `PH` identifies the library used at build time, distinct from the verifier.

```sh
set -euo pipefail
GITDIR=$(git -C "$GLC" rev-parse --absolute-git-dir)
B1="$PWD/first"; RERUN="$PWD/second"; RESULT="$PWD/real.json"
python - "$PL" "$PH" "$ID" "$CANDIDATE" <<'PY'
import hashlib, json, re, sys
from pathlib import Path

compiler, build_lib, identity, verifier = sys.argv[1:]
base = Path('first')
assert not (base / 'bundle.json').exists()
with (base / 'mini/tables/node.jsonl').open(encoding='utf-8') as f:
    roots = [n for n in map(json.loads, f) if n['kind'] == 'instrument']
assert len(roots) == 6
ids = []
with (base / 'sources.jsonl').open('x', encoding='utf-8') as f:
    for i in range(1, 7):
        path = f'rozporzadzenie/1984/233/par-{i:03d}.md'
        src = Path('subset', path).resolve()
        data = src.read_bytes()
        headings = re.findall(r'^# § (\d+)\.$', data.decode('utf-8'), re.M)
        assert headings == [str(i)]
        node, = [n for n in roots if n['ext']['file'] == path]
        row = dict(id=path, path=str(src), source_sha256=hashlib.sha256(data).hexdigest(),
                   tree_id=node['tree_id'], shard='mini', stated_provisions=len(headings))
        print(json.dumps(row), file=f)
        ids.append(path)
spec = dict(branch='local-six-file-example', commit=compiler, harness=verifier,
            build_library=build_lib, identity=identity, eligible=ids, sample=ids,
            seed=17, store=['mini'], source_map='sources.jsonl')
tmp = base / 'bundle.tmp'
tmp.write_text(json.dumps(spec) + '\n', encoding='utf-8')
tmp.rename(base / 'bundle.json')
PY
(
  cd review/compiler/tests
  python -m glcv.baseline --repo "$GITDIR" --bundle "$B1/bundle.json" --rerun "$RERUN" --out "$RESULT"
  rc=0
  python -m glcv.baseline --repo "$GITDIR" --bundle "$B1/bundle.json" --rerun "$B1" --out "$RESULT.alias" || rc=$?
  test "$rc" = 1
  grep 'rerun aliases a build' "$RESULT.alias"
)
```

Expect `bundle` 11/11, `exact_source`, `nothing_lost`, `counts` and `keys` 6/6 each, `planted` 176/176, exit 0. The second invocation deliberately points the rerun at the original. Expect exit 1, `keys` 0/6 and `rerun aliases a build`; all other rows should still pass. Open `real.json` and `real.json.alias` to see the exceptions and proposed spot checks. Do not commit them: they include local paths.

The scope is six known files, not a sample of Poland. `local-six-file-example` is a demonstration label, not a submitted branch. The two builds have a common operator; no independent verifier, spot decision or placement assessment is implied. The [run record](../../verification/reproduce/RUN-2026-12-17.md#two-builds-and-an-alias-control) explains the split between build and verification hosts.

#### Prepare an independent acceptance review

A digest match is **not** acceptance. Read [ACCEPTANCE](../../ACCEPTANCE.md), [harness instructions](../../compiler/tests/README.md) and the [legislative submission example](../../verification/legislative/B1-example.md). For a new legislative submission:

* Agree a branch and send the exact candidate commit for review. Record full compiler, harness and identity commits, eligible IDs in stable order, selection method, exclusions, seed and sample. Use `random.Random(seed).sample(eligible, 2000)` when there are more than 2,000, otherwise use the entire list. Do not select for clean results.
* Supply ordinary unpacked stores with the real candidate commit in each manifest and a JSON Lines source map: `id`, `tree_id`, `source_sha256`, original held `path`, relative `shard`, `stated_provisions` (null if not stated) and, if needed, `count_kind`. Explain shared sources and counts; don't derive expected counts from your parser. Provide reproducible offline steps to rebuild the **same** store paths in a separate directory. Freeze `bundle.json` last by atomic rename and notify the independent verifier. Never overwrite a submission.
* For rows 1–6, use a full compiler checkout at the agreed harness revision with the three pins accessible in its Git history. Set `B1` to the frozen directory, `RERUN` to the independent rebuild root and `RESULT` to a new JSON file **outside** both. Use absolute paths. The harness uses `--git-dir`, not the checkout root.

```sh
: "${B1:?submission directory}" "${RERUN:?rerun directory}" "${RESULT:?output file}"
GITDIR=$(git -C "$GLC" rev-parse --absolute-git-dir)
(cd "$GLC/compiler/tests" && python -m glcv.baseline --repo "$GITDIR" \
  --bundle "$B1/bundle.json" --rerun "$RERUN" --out "$RESULT")
```

Expect six status lines with numerators and denominators. Exit 0 requires the bundle, exact source replay, nothing lost or duplicated, counts (at least 99% agreement where stated), keys and rerun, and planted faults to pass. A missing measurement is not proof. Read the JSON for bindings and individual failures. Packed input and shared or extracted sources have limitations; consult the harness instructions. This is a submission template, not a command to run on the three pilot shards.

The verifier still needs the spot check and applicable flags, plus **B1 version 2** placement review on both builds. Require zero lost or duplicated text, at most 0.5% of documents with serious misplacements and temporarily at most 2% with only misplaced closing lines. Count mixed failures as serious. Break results down by country. A country needs zero serious errors in 600 random documents, a larger sample with a 95% upper bound at most 0.5%, or a census meeting the limit. Don't infer country coverage from a pooled pass. For the shared 100-node spot check of address, heading and span: 97+ correct passes, below 93 fails, 93–96 extends with the same seed to 300 and needs 285 correct. Report the interval and absorption count. Check the current acceptance document for changes before submission.

Propose a focused change to the maintainers on a review branch. Include the scope, source and implementation pins, compact tests, exact commands, before/after counts, digests, known gaps and the location of the private review evidence. Keep law texts, generated stores, private paths from acquisitions and personal data out of the patch. Keep a failing case as a regression test, not a revised reference hash. Integration, acceptance and explicit release approval are separate decisions.

## Limits

- **Pilots, not the current parsers.** The examples rebuild three accepted pilots (Estonia, Japan shard 00, Poland shard 00) at their reviewed commits. They show that a build is reproducible byte for byte, not that every country has a tree. Of 21 parser families, 6 pass the first acceptance test (B1) as a whole; trees exist for most statutes held, but a defensible share of provisions with a checked tree is still being measured, and duplicate rows or editions outside a parser's inputs make raw output counts a poor measure.
- **No general semantic layer.** The pilot tables are structure and text. The source-linked IR of the quick start comes from a separate, specialised extractor: its rules are not closed, it supplies no dates in force, and no legal conclusion follows.
- **Identity is partly built.** The pilots' keys (`glc-s1-ref-v1`, PL `identity/1` occurrence keys) are not permanent bindings; the resolver that mints permanent keys and the crosswalk across editions and languages are not exercised by these examples. Matching each tree to its edition and language is still in progress; sometimes what looks like two paragraphs is one paragraph copied twice.
- **Structure checks are not legal checks.** A green replay or count check does not decide that a repeal, citation or legal proposition is correct; a numbering check cannot tell a lawful gap from a missing provision without the official text.
- **What is not public:** the earlier compiler revisions pinned on this page; generated trees, IR and stores stay out of Git and must be rebuilt; the UK carrier for the CLML tests is a separate input, not a public country repository.

## Where the code lives

- Front ends, one per source family: [compiler/frontends](../../compiler/frontends) (`ee_git`, `jp_git`, `pl_prov`, `clml`, `multilang`, ...); their tests: [compiler/tests](../../compiler/tests).
- Identity: [compiler/ids](../../compiler/ids) and [IDENTITY](../../compiler/IDENTITY.md); schema: [schema/core](../../schema/core); store: [compiler/store](../../compiler/store); acceptance: [ACCEPTANCE](../../ACCEPTANCE.md).
- The helper used here: [tools/reproduce.py](../../tools/reproduce.py), tested by [tools/test_reproduce.py](../../tools/test_reproduce.py); pins: [verification/reproduce/pins.sh](../../verification/reproduce/pins.sh).
