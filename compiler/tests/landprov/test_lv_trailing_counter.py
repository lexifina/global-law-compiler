"""A Latvian point file that ends with the next point's counter printed alone ("18" closing pt-017.md):
the counter is a printed_counter note, not text of point 17; a bare number that is not the next point
stays in the point."""
from _lp_util import build, text, kind


def test_next_counter_is_a_note():
    out = build({"pt-017.md": "17. Kārtējā pārbaude notiek reizi gadā.\n\n18\n".encode(),
                 "pt-018.md": "18. Kārtējā pārbaude.\n".encode()}, 2, unit="l:lv-test")
    p = [x for x in kind(out, "provision") if x["ext"]["file"] == "pt-017.md"][0]
    assert text(out, p).rstrip().endswith("gadā.")
    c = kind(out, "note", "printed_counter")
    assert len(c) == 1 and text(out, c[0]).strip() == "18"


def test_other_bare_number_stays():
    out = build({"pt-017.md": "17. Summa ir šāda:\n\n250\n".encode()}, 1, unit="l:lv-test")
    assert not kind(out, "note", "printed_counter")
    assert text(out, kind(out, "provision")[0]).rstrip().endswith("250")
