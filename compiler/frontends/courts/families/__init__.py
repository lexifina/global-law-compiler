"""Court families: structure rules and citation patterns per national family (from the measured prototypes)."""
from importlib import import_module
NAMES = ("br", "ch", "cz", "de", "fr", "hr", "in", "nl", "pl", "pt")
_BY_COURT = None

def family(court):
    """The family dict (name, courts, rules, leg, case) that lists the court, else None."""
    global _BY_COURT
    if _BY_COURT is None:
        _BY_COURT = {}
        for n in NAMES:
            f = import_module(__name__ + ".fam_" + n).FAM
            for c in f["courts"]:
                _BY_COURT.setdefault(c, f)
    return _BY_COURT.get(court)
