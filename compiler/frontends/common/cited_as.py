"""reference.cited_as: the printed form of a decision citation.

One classifier for the court frontends (courts/adapter.py, courts_repo/extra.py and
p6courts/cites.py held three near-copies). Each frontend keeps its own patterns and passes them
in as an ordered list of tests; this module fixes only how the list is run and the fallback, so a
frontend's result is unchanged when it passes its own patterns in its own order.

    cited_as(raw, tests, docket=None, fallback="name_only") -> str
    standard(neutral, reporter) -> tests   # ECLI, then neutral, then reporter

- raw: the citation text (None is treated as ""); stripped before every test.
- tests: a sequence of (kind, matcher); kind is "ecli", "neutral" or "reporter"; matcher has
  .match(text) (a compiled regex or an object). ("ecli", None) is the "ECLI:" prefix, any case.
- docket: anything with .search(text); None means "the text holds a digit".
- fallback: returned when docket does not hit; None means always "docket".
Returns one of KINDS.
"""
import re

KINDS = ("ecli", "neutral", "reporter", "docket", "name_only")
TEST_KINDS = ("ecli", "neutral", "reporter")
_DIGIT = re.compile(r"\d")


class _EcliPrefix:
    @staticmethod
    def match(t):
        return t[:5].upper() == "ECLI:"


ECLI = _EcliPrefix()


def standard(neutral, reporter):
    """The common order: ECLI, then the neutral pattern, then the reporter pattern."""
    return (("ecli", ECLI), ("neutral", neutral), ("reporter", reporter))


def cited_as(raw, tests, docket=None, fallback="name_only"):
    if fallback not in (None, "name_only", "docket"):
        raise ValueError("fallback must be None, 'name_only' or 'docket'")
    t = (raw or "").strip()
    for kind, m in tests:
        if kind not in TEST_KINDS:
            raise ValueError("unknown test kind %r" % (kind,))
        if (ECLI if m is None else m).match(t):
            return kind
    if fallback is None:
        return "docket"
    return "docket" if (docket or _DIGIT).search(t) else fallback
