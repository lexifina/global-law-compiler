from compiler.frontends.pdffam.labels import label_steps


def _c(lab):
    return ("provision", None, lab, lab.split()[-1].strip(". "))


def test_bare_numbers_are_one_sequence_with_restarts():
    labs = [f"{i}." for i in range(1, 11)] + [f"{i}." for i in range(1, 4)] + [f"{i}." for i in range(1, 7)]
    assert label_steps([_c(x) for x in labs], 2, 0.8) is None


def test_labelled_word_first_number_still_gated():
    labs = ["Section 7", "Section 8", "Section 9"]
    assert label_steps([_c(x) for x in labs], 2, 0.8).startswith("first:section")


def test_bare_numbers_out_of_sequence_still_gated():
    labs = ["5.", "17.", "3.", "40.", "9.", "22."]
    assert label_steps([_c(x) for x in labs], 2, 0.8) is not None
