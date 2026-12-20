# Proof verification • 2026-12-17 UTC

## What ran

* From clean build directories: **16/16** independent `lake build` invocations passed. All **452** Lean sources were explicit package roots. For each package, `lake env leanchecker -v` on all roots returned success and its replay list matched the expected modules exactly. The test rejects the incomplete declaration warning. For Juris, `lake env lean -j1 Audit.lean` produced **80** audit lines, all reporting no dependency or only `propext`, `Quot.sound`, `Classical.choice`. The Lean directories in the build and the expanded test snapshot compared byte-for-byte equal before building. This is replay by the installed kernel, not an independent kernel implementation, and not a check of the axioms of every declaration in every package.
* Built / replayed module counts (equal for every row): agrees 4, bands 30, bulk-replay 2, front 16, improved 21, juris 116, lawspec 39, order-bounds 14, prelude 4, rule-span 12, sharing-helpers 7, sign-tests 20, span 23, standard 115, trace 23, weekday 6. Excluded controls and unavailable imports are not passes.
* **33/33** selected Python suite invocations passed. The seven quality invocations ran **17** unittest cases (nonempty count, successful status and OK required). Other script suites require a zero exit: guards 1, ledger goal 5, logic 1, references 1, cross 1, text 2, questions 3, strong 3, improved 2, composition 7. The exact cases are in `CASES` in `tools/proof_tests.py`. Prefix tests used synthetic stop and feeder entries, not a production hold list. The harness also checked that creating a socket, writing in the source tree and reading a disallowed system file failed.
* Z3 read **157** standalone SMT-LIB files: **3,834** check commands, **2,632 sat**, **1,202 unsat**, no unknowns, no scripts without queries, no failures. The harness compared answer counts to check commands and checked status, errors and timeouts. This is not an independent comparison to an expected answer key. It does not execute every Python encoding.
* No general execution of archival jobs. In particular, full evidence, policy, release, packet, hold, ingestion and populated database tests need external inputs or excluded components. No live data validation, statutory conclusions, scoring of a register or claim that all source files are runnable in isolation. See [inventory and limits](../MANIFEST.md).

## Recheck

Use a disposable, isolated Linux x86-64 runner with no production access. Inspect the source and tools before running. `lean` must be the actual toolchain binary on PATH, with Lake, leanchecker and CaDiCaL alongside. Tested: Lean 4.35.0 revision `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`, Lake 5.0.0-src+eb6cafb, two Lean threads, single-threaded module argument. Python 3.12.3 with duckdb, pyarrow, polars, regex and PyYAML; Landlock (ABI 8 tested) and libseccomp. Restrictions are an additional test control, not sufficient isolation for hostile code.

`PROGRAMS` must contain the Z3 5.5.0 executable as `z3` plus held `en.hash`, `refs_keys.json.gz`, `cross_pt.json.gz` from the guard and module fixtures (SHA-256 pins in the runner). `PACKAGES` supplies Python imports z3 5.5.0, cvc5 1.5.0, networkx 3.7, python-sat 1.9.dev27 and six; `PACKAGES/guard` supplies the separate z3 4.15.4 bindings for `test_guard`. External libraries, dictionaries and lookup tables are not in the overlay.

```sh
python3 -IB tools/recheck_lean.py
python3 -IB tools/proof_tests.py "$PROGRAMS" "$PACKAGES"
```

Run both in a fresh copy. The Python tests use the just-built Juris artifacts.
