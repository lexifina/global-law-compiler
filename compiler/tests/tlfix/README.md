# FLAG-40129 — list entries in the ledger

The gate lives outside this tree. **Picking this commit alone does not
change the running gate.** Only its maintainer should deploy the external
patch. It changes the two dry-run cases first, then splits each list item
using the scalar delimiters. A separator-only item is malformed. Check each resulting token against
the helper's target grammar for both scalar and list fields. The literal
`main` is also a valid ledger reference (FLAG-30129); this does not
permit it as a merge target. A pipe is not a supported separator.

In an isolated directory containing the two reviewed originals, verify
these SHA-256 values before applying `patch --fuzz=0 -p1 < FLAG-40129.patch`:

    41dc35c65d14ef0b99c73e8582b395acb08c73f085ece8682be6826d790d9c26  merge.sh
    67e0c190c5371097eb2506c18b01965eb4e66bf56798f2a8fe531b666a63fe6e  merge_test.sh

Expected patched values:

    f6c2707a8c2f321554a7397cf1f3f4d1255a1312cf6459b35968d51c0ba8cbd0  merge.sh
    55805c6f3dcd6b7bd68eee33c159259f1dc90a107691e61e4a8ea733bacc50dc  merge_test.sh

For isolated dry runs redirect the test copy's `M=` to the isolated
helper, not the live one. Check printed totals (29 passed, 0 failed),
not just the return code. For the Python regressions supply the absolute
path of the reviewed embedded Python alone (not shell) via
`GLC_REVIEWED_VETO_PY`. Use unittest discovery here and run the global
veto tests with the same setting. Check that neither suite skips.
After authorized deployment, repeat on live hashes and request independent
replay. No ledger edit is part of this patch.

For the receipt test set `GLC_VETO_ORIGINALS` to an absolute directory
containing the two unmodified files above. The test validates both input
hashes, applies the patch only in a temporary directory and checks the
result against this document. It does not execute the shell files.
Use the final patch once, not the sequence of earlier patch versions.
Absent fields are optional; a present null or separator-only field is
malformed even if its peer contains a valid unrelated branch.
