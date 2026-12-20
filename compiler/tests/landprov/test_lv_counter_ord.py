"""C03_ord on Latvian acts whose point files each end with the next point counter ("18" closing pt-017.md):
the printed_counter notes lie in several member texts, so they are ordered with the points (contents_list),
not by byte offsets across texts (file_order), and the validator passes C03_ord."""
from compiler.frontends.landprov import run
from _lp_util import build, kind


def test_counters_in_several_files_pass_ord():
    # file lengths fall, so the counters lie at falling offsets in their own texts
    files = {"pt-%03d.md" % i: ("%d. Punkts %d teksts%s.\n\n%d\n" % (i, i, " garš" * (10 - 2 * i), i + 1)).encode()
             for i in range(1, 5)}
    files["pt-005.md"] = "5. Pēdējais punkts.\n".encode()
    out = build(files, 5, unit="l:lv-test")
    assert len(kind(out, "note", "printed_counter")) == 4
    v = run.verify_one(out, "t")
    assert "C03_ord" not in v["failed_checks"], v["failed_checks"]
    assert v["denominators"]["C03_ord"][1] > 0
