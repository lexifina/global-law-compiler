# 7. Solver questions and machine-checked proofs

**Pinned runs:** some commands on this page extract files from earlier revisions of the compiler whose history is not public, so `git archive` fails for them. The proofs and solver files themselves are in this repository, under [`proofs/`](../../proofs) and [`formal/`](../../formal/README.md).

[Guide index](../REPRODUCE.md) · Tested 17 December 2026: [transcript](../../verification/reproduce/proofs-2026-12-17.txt) and the [run record](../../verification/reproduce/RUN-2026-12-17.md#additional-trial-7-proof-tools-and-pinned-questions) (where this page was section 7)

## What it does

Some questions about a rule can be put to a machine once the rule is written as typed formulas. **Z3** (a solver) answers whether a set of conditions can all hold: for a scale of seats by headcount, "is there a headcount of at least 200 that no band covers?" (the answer 500 is a gap); for a deadline, "can it fall before the clock starts?". **Lean** (a proof checker) checks a proof once and for all: for example, that a check comparing two lists of numbers is right for any two lists, whatever their order or repeats. A small fixed checker decides; nobody has to trust the program that proposed the proof.

These check formal statements and encodings, **not** an automatic translation of the three examples. The pilot revisions predate the proofs. See [Lean](../../formal/lean/), [Z3](../../formal/z3/), [admission](../../formal/admission/), [inventory](../../MANIFEST.md) and the [proof team's record](../../verification/proofs.md). Use the tested `sync-proofs` commit `1cc24ae4dd9d17ea91032307bf4eafc141d5289b`, already merged in `main` at `eacb5bfb4de364acf829dbe2a662786c4442f5fe`. Read the record **at the pin**; later revisions have different inventories. The pin predates the layout of 17 December 2026: there the folders are `lean/`, `z3/` and `standard/` at the top (in `main` today `formal/lean/`, `formal/z3/` and `formal/admission/`), so the commands below, which export the pin, name them that way.

## What you need

Linux x86-64, Python 3.12 with venv, curl, `zstd`, the compiler repository with full history (`GLC`, as in [trees](trees.md#2-get-the-compiler-and-freeze-the-inputs)), a few GB of disk. The toolchain is pinned below: Lean 4.35.0 (with Lake, `leanchecker` and CaDiCaL) and the `z3` executable from `z3-solver==5.5.0.0`. The example takes about a minute. The full Lean replay took about 10 minutes on a quiet machine and about 30 on a busy one; all 157 SMT-LIB files take a few minutes more.

## Run it on a small public sample

No law text is needed: the statements and encodings are in this repository.

### Toolchain and one example of each

On a disposable, isolated Linux x86-64 machine, set `GLC` to your full compiler repository as in [trees](trees.md#2-get-the-compiler-and-freeze-the-inputs). Use a new shell in an empty directory, with several GiB free in addition to the tree work. Review the scripts and the versioned downloads before use; run the checks without network or production access. The Lean distribution includes Lake, `leanchecker` and CaDiCaL. Use the binaries directly, not version manager shims. The solver is the `z3` executable from this historical wheel, not an arbitrary system package.

```bash
set -euo pipefail
: "${GLC:?set GLC as on the trees page}"
python3 -m venv .venv
source .venv/bin/activate
python -m pip --isolated --disable-pip-version-check install --no-cache-dir --only-binary=:all: --no-deps z3-solver==5.5.0.0
curl -qfsSL --max-time 900 -o lean.tar.zst https://github.com/leanprover/lean4/releases/download/v4.35.0/lean-4.35.0-linux.tar.zst
echo '7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d  lean.tar.zst' | sha256sum -c -
tar --zstd -xf lean.tar.zst
export PATH=$PWD/lean-4.35.0-linux/bin:$PWD/.venv/bin:$PATH
export LEAN_NUM_THREADS=2
lean --version; lake --version; z3 -version
```

Expect `lean.tar.zst: OK`, Lean **4.35.0** (`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), Lake **5.0.0-src+eb6cafb** and Z3 **5.5.0**. In the same shell:

```bash
PROOFS=1cc24ae4dd9d17ea91032307bf4eafc141d5289b
git -C "$GLC" cat-file -t "$PROOFS"  # commit
git -C "$GLC" archive "$PROOFS" lean z3 tools verification/proofs.md MANIFEST.md > proof.tar
test "$(git get-tar-commit-id < proof.tar)" = "$PROOFS"
(
  P=$(mktemp -d)
  tar -xf proof.tar -C "$P"
  cd "$P"
  (cd lean/prelude && lake build)
  (cd z3/wave/wlform-intl && z3 -smt2 -T:30 B1.smt2)
)
```

Expect `Build completed successfully` (6 jobs) and 20 answers, 6 `sat` and 14 `unsat`. `sat` means the assertions admit a model, `unsat` means they do not. For a negated claim, a satisfying model can be a counterexample. A solver answer doesn't by itself validate the encoding against the law.

## Expected output

Stated under each step: the example gives `Build completed successfully` (6 jobs) and 20 answers (6 `sat`, 14 `unsat`); the full replay 16 `built` and 16 `replayed` lines, 452 modules each way and `juris audit 80`; the solver sweep `157 3834 2632 1202`.

## Scale it up

### Build and replay all Lean packages

Use a fresh export, not the example build directory. Run from the same shell, still beside `proof.tar`:

```bash
(
  P=$(mktemp -d)
  tar -xf proof.tar -C "$P"
  cd "$P"
  python3 -IB tools/recheck_lean.py
)
```

Expect exit 0, 16 `built` and 16 `replayed` lines, 452 modules each way and `juris audit 80`. The tool checks declared roots against files, checks the build log for incomplete proofs, compares the actual `leanchecker` replay list with the roots and checks the Juris audit's dependencies. A successful build alone isn't a successful replay.

### Ask every standalone SMT-LIB question

Include `standard/`: **44 of the 157 files aren't under `z3/`**. In the same shell, export again. The counter below is for the syntax of this snapshot, not a general SMT-LIB parser. Run it only in the fresh export so no other `.smt2` files enter the totals.

```bash
git -C "$GLC" archive "$PROOFS" lean z3 standard tools verification/proofs.md MANIFEST.md > expanded.tar
test "$(git get-tar-commit-id < expanded.tar)" = "$PROOFS"
(
P=$(mktemp -d)
tar -xf expanded.tar -C "$P"
cd "$P"
python3 -IB - <<'PY'
from collections import Counter
from pathlib import Path
import re, subprocess
files = sorted(Path('.').rglob('*.smt2'))
counts = Counter()
for f in files:
    text = re.sub(r';[^\n]*', '', f.read_text())
    n = len(re.findall(r'\(\s*check-sat(?:-assuming)?\b', text))
    r = subprocess.run(['z3', '-smt2', '-T:30', f.name], cwd=f.parent,
                       capture_output=True, text=True, timeout=40, check=True)
    answers = re.findall(r'^(sat|unsat)$', r.stdout, re.M)
    if (not n or len(answers) != n or r.stderr or
            re.search(r'\(error|timeout|^unknown$', r.stdout, re.M)):
        raise SystemExit(f'Unresolved: {f}, {len(answers)}/{n}')
    counts.update(answers)
print(len(files), sum(counts.values()), counts['sat'], counts['unsat'])
if (len(files), counts['sat'], counts['unsat']) != (157, 2632, 1202):
    raise SystemExit('Different totals; investigate before relying on this run')
PY
)
```

Expect `157 3834 2632 1202` (files, answers, sat, unsat). This checks counts, errors and timeouts, not answer-by-answer identity. Stop if the revision or totals differ. For example, `49dd826d9cc9726259fa9637cda2d5e36fce4d48` has four additional files and fails this exact comparison. Do not change the target to make it pass.

## Limits

- **A proof checks the statement, not the reading.** A replayed proof shows that the encoded statement follows from its assumptions. It says nothing about whether the encoding reads the law correctly: translate "més de 500" as "at least 500" and you can prove there is no gap at 500, correctly, about the wrong rule. Which edition, language and words an encoding came from must be checked separately.
- **A solver answer is about the formulas.** `sat` means the assertions admit a model (for a negated claim, a counterexample); `unsat` means they do not. Inconsistent premises make everything `unsat`. Some existing questions only compare constants already extracted, which is not a search; no extra fault found by solver search alone has been established.
- **General results, few applications.** The checked results cover list and mark operations (for example, membership comparison ignoring order and repeats); attaching a theorem to a particular act, with its assumptions, spans and inputs recorded, is still to be done. Whether order or repetition matters in a given law is a legal question the theorem does not answer.
- **The pinned revision.** Counts are for proof revision `1cc24ae4dd9d17ea91032307bf4eafc141d5289b`. Later refreshes add files and change totals; do not change the expected totals to make a run pass.

## Where the code lives

- [formal/lean/](../../formal/lean) (separate packages, each with its own pin; run each separately) and [tools/recheck_lean.py](../../tools/recheck_lean.py) for the full replay.
- [formal/z3/](../../formal/z3): encodings, question suites, composition and typed rules; [formal/z3/compose](../../formal/z3/compose) holds the source-linked extractor used in [trees](trees.md#quick-start-six-polish-trees-and-a-source-linked-ir).
- [formal/admission/](../../formal/admission): the proof standard and its quality checks; [MANIFEST](../../MANIFEST.md) and [verification/proofs.md](../../verification/proofs.md) list what is included and how it is verified.
