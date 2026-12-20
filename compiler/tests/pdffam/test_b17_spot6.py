"""B1.7 spot 6 (94b9685f): dashed chapter labels, a nested list inside a section, a capitals chapter head after a
footnote fragment."""
from compiler.frontends.pdffam import adapter as A
from compiler.frontends.pdffam.labels import classify, numbered_run_list


def test_dashed_chapter_label_is_canonical():
    assert classify("CHAPTER \u2013 I") == ("division", 4, "CHAPTER I", "I")
    assert classify("CHAPTER - III.") == ("division", 4, "CHAPTER III", "III")
    assert classify("CHAPTER \u2014II") == ("division", 4, "CHAPTER II", "II")
    # a hyphen with no space: a division only in capitals with nothing after the number (pk-kp 2001-27, 2012-10)
    assert classify("CHAPTER-I") == ("division", 4, "CHAPTER I", "I")
    assert classify("CHAPTER-VIII.") == ("division", 4, "CHAPTER VIII", "VIII")
    assert classify("CHAPTER-I of the Act applies") is None
    assert classify("Chapter-I") is None
    assert classify("Title-holder") is None


def test_nested_list_does_not_end_the_outer_run():
    c = [(10 * k, k) for k in range(1, 27)] + [(262, 1), (264, 2), (266, 3), (268, 4)] + [(270 + 10 * k, 26 + k) for k in range(1, 5)]
    runs = numbered_run_list([(i, n) for i, n in c])
    outer = max(runs, key=len)
    assert [n for _, n in outer] == list(range(1, 31))
    assert [n for _, n in runs[1]] == [1, 2, 3, 4]


def _text(lines):
    out = list(lines)
    t = ("\n".join(out) + "\n").encode()
    return t, [(1, 0, len(t))]


def test_caps_chapter_after_footnote_fragment():
    body = ["THE TEST ACT, 1914", "", "CHAPTER I.", "PRELIMINARY.", "1. This Act may be called the Test Act.",
            "2. In this Act the words have their meaning.", "",
            "1. Subs, for the words \"excisable article\" by the A. O., 1937 and 1938",
            "CHAPTER II.", "GENERAL PROVISIONS", "3. Every person shall keep accounts as prescribed.",
            "4. The Government may make rules."]
    t, pm = _text(body)
    root, st = A.build(t, pm)
    divs = [n.label for n in root.children if n.kind == "division"]
    assert divs == ["CHAPTER I", "CHAPTER II"]
