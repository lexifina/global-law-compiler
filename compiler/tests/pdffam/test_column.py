"""A schedule's serial-number column (bare 1., 2., 3. on consecutive lines, entries after) is not a run of
sections; the sections before it stay."""
import pytest
build = pytest.importorskip("compiler.frontends.pdffam.adapter").build


def labels(s):
    b = s.encode()
    root, st = build(b, [[1, 0, len(b)]])
    out = []
    def walk(n):
        if n.kind == "provision":
            out.append(n.label)
        for c in n.children:
            walk(c)
    walk(root)
    return out


SECTIONS = ("THE EXAMPLE ACT, 2022\nAN\nACT\nto provide for posts.\n"
            "1.\nShort title.---This Act may be cited as the Example Act.\n"
            "2.\nDefinitions.---In this Act, unless the context otherwise requires.\n"
            "3.\nAppointment.---The employees shall be deemed appointed.\n"
            "4.\nOverriding effect.---This Act shall have effect.\n")

# The pattern held in a provincial act's schedule (pk-kp act 2022-1): serial numbers printed one per line,
# then their entries, then a few "N. entry" lines, then bare numbers again.
COLUMN = ("Schedule\n[see section 2 (1) (h)]\n"
          + "".join("%d.\n" % i for i in range(1, 9))
          + "".join("Strengthening of Department %d.\n" % i for i in range(1, 9))
          + "".join("%d. Strengthening of Office %d.\n" % (i, i) for i in range(9, 13))
          + "".join("%d.\n" % i for i in range(13, 17))
          + "".join("Strengthening of Unit %d.\n" % i for i in range(13, 17)))


def test_column_not_sections():
    assert labels(SECTIONS + COLUMN) == ["1.", "2.", "3.", "4."]


def test_sections_alone_unchanged():
    assert labels(SECTIONS) == ["1.", "2.", "3.", "4."]
