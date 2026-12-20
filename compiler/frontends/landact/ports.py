"""Per-country switch list for land-act rules proven on one country and ported to others.

A parser rule proven on one country (accepted, passed triage, or its
filed class at zero by its detector) is offered as the default to every other country of the family where the same
printed cue occurs. A country is listed here only after: its detectors are not worse, the landact suite passes, and
accepted pairs keep identical trees (R2). The rule's own gate (its home countries) stays in adapter.py; this list
only adds countries.

Rules (home countries in brackets; proven by land-act MK accepted at ffb072f0):
- "cap"  [me mk sk] captions.carry_head: the next part's title and caption printed at the end of a provision
         (I. RADNO VRIJEME ..., III NADZOR) open a division heading instead of ending the provision.
- "sign" [me mk sk] signoff.signoff_start / signoff_split: the sign-off block (Broj:, place and date, office,
         signer s.r.) ending the last provision is closing matter.
- "cont" [me mk sk] captions.continues: a first line after the article label that a sentence goes on from is
         text, not the article caption.
Measured on all land-act frame documents of each country, main d54eec2c vs port (port2/out on a build server): BA 477 docs
cap 110 changed (carry -75, no route gained), sign 96 (closing -58, none gained), cont 71 (false_caption -8,
3 gained); HR 3,839 docs cont 597 changed (false_caption -110, 6 gained: carry leads now
visible in the article text; 5 of 5 read = a sentence line no longer typed caption); CZ cap 24 changed (carry -14, none gained); AL cap 2 changed (carry -1). Not ported: the Clan operand
rule (no effect in BA/HR; mixed in CZ, Czech 'Čl.' is another cue), HR sign (the dashed rule after the signer
becomes an annex; Croatian KLASA/URBROJ and month names not read), CZ sign (12 docs gain routes).
"""
PORTS = {
    "cap": frozenset({"ba", "cz", "al"}),
    "sign": frozenset({"ba"}),
    "cont": frozenset({"ba", "hr"}),
}


def on(rule, country, home):
    """True when the rule runs for this country: its home countries or a ported country."""
    return country in home or country in PORTS.get(rule, ())
