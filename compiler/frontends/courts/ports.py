"""Per-country switch list for court rules proven on one country.

A rule proven on one country of the family (it passed triage, or its detector shows the filed class at zero) is
the default for every other country of the family whose documents print the same cue. Each rule below names the
country prefixes it is switched on for beyond its own list in adapter.py. A country is added only after its own
seeded sample shows the cue, its detectors are not worse, the courts suite passes and accepted pairs keep their
trees (or reopen only the changed documents, R2). apply() runs once, when the package is imported, so every build
path (run.write_shard, bulk, the test harnesses) sees the same lists.

LABEL_JOIN (FX5 13438b6e, class "printed paragraph number held alone in its own node", FIXED at ec4fcdab for
br ch cz fr nl; detector courts/label-only-node): a printed paragraph number alone on its line opens the paragraph
printed under it, unless that piece is itself numbered or a short title line.
  pt: main d54eec2c, seeded 1,175 pt-stj/pt-sta/pt-tc trees: label-only-node 34 docs / 372 nodes, 320 of them a
      number alone before an unnumbered text node (pt-stj "1. | A respondeu em processo comum ...").
"""

PORTS = {
    "LABEL_JOIN": frozenset({"pt"}),
}


def apply(adapter):
    """Add the ported countries to the switch sets of the adapter module (idempotent)."""
    for name, ccs in PORTS.items():
        getattr(adapter, name).update(ccs)
