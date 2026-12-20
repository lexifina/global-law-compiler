# Working on the compiler without colliding

- Your parser lives under compiler/frontends/<your family or pilot>/ and its tests under compiler/tests/<your family or pilot>/, with its own conftest.py there if it needs one.
- Never edit the shared files: compiler/__init__.py, compiler/frontends/__init__.py, compiler/tests/conftest.py, compiler/tests/fixtures/. Ask the maintainers for a change there.
- The verifier's harness (compiler/tests/glcv/) is tracked on main. Take main's copy by merging main; never change those files on a builder branch. tools/fetch_harness.sh fetches a newer copy into your working tree for local runs only: do not commit it.
- The core's interfaces (compiler/ids, the store) come from main once merged. Until then, code against the frozen M1 signatures on the core branches without copying their files into yours.
- Rebase on main often.
