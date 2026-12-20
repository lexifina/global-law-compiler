"""Structure rules per court (ported from prototypes/server/jud/ext jx.py and fam_*.py, measured there).
segment(text, rules) -> [(kind, start, end, marker_end)] covering the text without gaps (character offsets)."""
import re


def sp(words):
    """Regex for a heading that may be letter-spaced as published."""
    out = []
    for w in words.split(" "):
        out.append(r"[ \u00a0]?".join(re.escape(ch) for ch in w))
    return r"[ \u00a0]{0,3}".join(out)


class Rule:
    def __init__(self, kind, pattern, pick="first", flags=re.M, unless=(), after=0.0, before=None):
        self.kind, self.rx, self.pick, self.unless, self.after = kind, re.compile(pattern, flags), pick, unless, after
        self.before = before            # kind: only matches before the first mark of that kind


def segment(text, rules):
    marks, found, n = [], {}, len(text)
    for r in rules:
        if any(k in found for k in r.unless):
            continue
        lim = n
        if r.before and r.before in found:
            lim = found[r.before]
        ms = [m for m in r.rx.finditer(text) if r.after * n <= m.start() < lim]
        if not ms:
            continue
        if r.pick == "first":
            ms = ms[:1]
        elif r.pick == "last":
            ms = ms[-1:]
        found[r.kind] = min(found.get(r.kind, n), ms[0].start())
        for m in ms:
            marks.append((m.start(), m.end(), r.kind))
    marks.sort()
    keep, last_end = [], -1
    for m in marks:
        if m[0] >= last_end:
            keep.append(m)
            last_end = m[1]
    out = []
    if not keep or keep[0][0] > 0:
        end = keep[0][0] if keep else n
        out.append(("header" if keep else "unparsed", 0, end, 0))
    for i, m in enumerate(keep):
        end = keep[i + 1][0] if i + 1 < len(keep) else n
        out.append((m[2], m[0], end, m[1]))
    return out


# France (Cour de cassation)
_L = r"^[ \t]*"
_S = r"(?:^|(?<=[;.:»]\s)|(?<=[;.:]))[ \t]*"
FR = [
    Rule("operative", _S + r"PAR CES MOTIFS\b[^\n;:]{0,80}[:;,]?", "last"),
    Rule("operative", _L + r"Par ces motifs\b[^\n]{0,80}$", "last", unless=("operative",)),
    Rule("operative", _L + r"(?:D ?[EÉ] ?C ?I ?D ?E|Décide|O ?R ?D ?O ?N ?N ?E)[ \t]*:?[ \t]*$", "last", unless=("operative",)),
    Rule("operative", _S + r"(?:REJETTE|CASSE ET ANNULE|CASSE|ANNULE|D[EÉ]CLARE|CONSTATE|DIT N.Y AVOIR LIEU|DONNE ACTE)\b(?=(?:,? (?:EN CONS[EÉ]QUENCE|en conséquence),?)? (?:LES|LE|LA|L.|DES|ET|QUE|IRRECEVABLE|NON|A|À|les|le|la|l.|des|et|que|irrecevable|non|à)\b)", "first", unless=("operative",), after=0.5),
    # dispositive verb at a line start followed by lower-case words (not an all-capitals text), anywhere: annexed grounds may fill the second half
    Rule("operative", _L + r"(?:REJETTE|CASSE ET ANNULE|CASSE|DONNE ACTE|CONSTATE|DIT|DÉCLARE|DECLARE|RENVOIE) (?:le|les|la|l.|du|des|qu.il|n.y)\b", "first", unless=("operative",)),
    # run-in or pronoun forms in the last part ("..., le rejette ;", "Le REJETTE ;", "Constate le désistement", ordinances "Donnons acte")
    Rule("operative", r"(?:^|(?<=[;.:,]\s))[ \t]*(?:[Ll]es? )?(?:REJETTE|[Rr]ejette|D[EÉ]CLARE|[Dd][ée]clare|CONSTATE|[Cc]onstate|DONNE ACTE|[Dd]onne acte|Donnons acte|Disons|RENVOIE|[Rr]envoie|REGLANT DE JUGES|DIT N.Y AVOIR LIEU|[Dd]it n.y avoir lieu|[Dd]it qu.il n.y a lieu|DIT qu.il n.y a lieu)\b", "first", unless=("operative",), after=0.6),
    Rule("procedure", _L + r"(?:Vu la procédure suivante|Faits et procédure|Exposé du litige)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", _L + r"(?:[ÉE]noncé|Examen) (?:de la question prioritaire|des questions prioritaires) de constitutionnalité[ \t]*:?[ \t]*$", "all"),
    Rule("reasoning", _L + r"Examen du grief[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", _S + r"(?:Examen d(?:u|es) moyens?|SUR LE MOYEN UNIQUE|Sur le moyen unique|SUR LE PREMIER MOYEN|Sur le premier moyen)[^\n;:]{0,60}", "first"),
    # FX10: a recital before the first ground caption ("Attendu, selon l'arrêt attaqué, ... ; Sur le premier moyen :")
    # opens the reasons there, not in the header (decisions without a procedure caption)
    Rule("reasoning", _S + r"(?:Attendu|ATTENDU|Considérant|CONSIDERANT|CONSIDÉRANT)[ ,]", "first", unless=("procedure",),
         before="reasoning"),
    Rule("reasoning", _S + r"(?:Attendu|ATTENDU|Considérant|CONSIDERANT|CONSIDÉRANT) ", "first", unless=("reasoning",)),
    # FX10: a ground caption at a line start before the first recital ("Sur le grief :", "Sur la recevabilité du
    # pourvoi ... :", "Sur les deux moyens réunis :") opens the reasons, not the header (decisions without a procedure caption)
    Rule("reasoning", _L + r"(?:Sur|SUR|Et sur|Mais sur) (?:le|la|les|l['’]|sa|son|ses|LE|LA|LES|L['’]) ?"
         r"(?!\s*(?:rapport|pourvois? formés?|demande de|requête)\b)[^\n;:]{1,250}?[ \t]*:", "first", unless=("procedure",),
         before="reasoning"),
    # FX10 (V35 C2): an enumerated ground or rubric caption ("I) Sur le pourvoi formé contre l'arrêt civil ;",
    # "II - Sur les pourvois dirigés contre ... :") and a first ground closing a joinder line
    # ("VU LEUR CONNEXITE, JOINT LES POURVOIS ..., SUR LE PREMIER MOYEN DU POURVOI ... :") open the reasons
    Rule("reasoning", _L + r"(?:[IVX]{1,5}|\d{1,2})[ \t]*(?:\)|-|\u2013)[ \t]*(?:Sur|SUR) [^\n;:]{3,400}[;:][ \t]*$", "first",
         unless=("procedure",), before="reasoning"),
    Rule("reasoning", r"(?<=, )(?:SUR LE|Sur le) (?:PREMIER|premier|SECOND|second|DEUXIEME|DEUXIÈME|deuxième) (?:MOYEN|moyen)\b"
         r"[^\n;:]{0,160}:", "first", before="reasoning"),
    # the visa after the opening of the reasons ("Sur le moyen unique : Vu l'article ...") is part of them (FX10)
    Rule("procedure", _S + r"(?:Vu|VU) ", "first", unless=("procedure",), before="reasoning"),
    # an order at a line start ("Ordonne le renvoi ..."), only outside the reasons: a quoted order there is not one
    Rule("operative", _L + r"(?:Ordonne|ORDONNE)\b[ \t]+(?:le|la|les|l.|que|qu.|au|aux|du|la jonction|le renvoi)", "first", unless=("operative",), before="reasoning"),
    # opinion on a question referred (avis): the answer, else the transmission of the opinion, at a numbered line start
    Rule("operative", _L + r"(?:\d{1,3}\. )?Dès lors, il convient de répondre (?:à la question posée|aux questions posées) que\b", "last", unless=("operative",), after=0.4),
    Rule("operative", _L + r"(?:\d{1,3}\. )?Il y a lieu d.ordonner la transmission du dossier et du présent avis\b", "last", unless=("operative",), after=0.5),
    # rectifying judgment: "Dit que ..." / "DIT que ..." at a line start, only outside the reasons
    Rule("operative", _L + r"(?:DIT|Dit) que\b", "first", unless=("operative",), before="reasoning"),
    # FX10 (V35 C3): an order without procedure or reasons captions (a rectification or rabat order): its numbered
    # points open the reasons, "EN CONSÉQUENCE" its operative part
    Rule("operative", _L + r"EN CONS[ÉE]QUENCE\b", "last", unless=("operative",), after=0.5),
    Rule("reasoning", _L + r"1\.[ \t]*(?=[A-ZÀ-ÖØ-ÞŒ])", "first", unless=("procedure", "reasoning"), before="operative"),
    Rule("signature", _S + r"(?:Ainsi (?:fait et )?jugé|AINSI (?:FAIT ET )?JUG[EÉ]|Ainsi décidé|Rendu public le|En foi de quoi)[^\n]{0,200}", "last", after=0.4),
    Rule("note", _L + r"(?:MOYENS? ANNEXES?)[^\n]{0,80}$", "first"),
]

# Poland (NSA). SENTENCJA holds the header and the order; the operative part starts at postanawia/orzeka.
PL = [
    Rule("header_mark", _L + r"(?:#+ )?(?:SENTENCJA|Sentencja)[ \t]*$", "first"),
    Rule("reasoning", _L + r"(?:#+ )?(?:UZASADNIENIE|Uzasadnienie)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", r"U ?Z ?A ?S ?A ?D ?N ?I ?E ?N ?I ?E", "first", unless=("reasoning",)),
    # A formula quoted in the reasons cannot supersede the sentencja.
    Rule("operative", r"(?:p ?o ?s ?t ?a ?n ?a ?w ?i ?a|o ?r ?z ?e ?k ?a)[ \t]*:", "first", before="reasoning"),
    # past-tense order of the sentencja ("Sąd postanowił:"), only before the reasons (a quoted order there is not one)
    Rule("operative", r"(?<![\w„\"])(?:postanowił|orzekł|o ?r ?z ?e ?k ?ł)[ \t]*:", "first", unless=("operative",), before="reasoning"),
    # run-in disposition of the sentencja (no colon): first decisive verb before the reasons (after the reasoning rules: before= needs them)
    Rule("operative", r"(?<=\s)(?:\d{1,2}[.)]\s*)?(?i:oddala|uchyla|odrzuca|postanawia|orzeka|umarza|zasądza|stwierdza|przekazuje|odmawia|zawiesza|uwzględnia|podejmuje uchwałę|zwraca|sprostowa[ćł])\b(?! się)",
         "first", unless=("operative",), before="reasoning"),
    Rule("operative", r"(?<=\s)(?:p o s t a n a w i a|o r z e k a)\b", "first", unless=("operative",), before="reasoning"),
    Rule("operative", r"(?<=\s)(?:\d{1,2}[.)]\s*)?(?i:oddalono|uchylono|odrzucono|umorzono|oddalić|uchylić|odrzucić|umorzyć|zwrócić|przekazać|odmówić|zawiesić|sprostować|stwierdzić)\b",
         "first", unless=("operative",), before="reasoning"),
    # resolution of the court: the formula, only when the resolution text follows (not the reasons straight after)
    Rule("operative", r"(?<![\w„\"])podjął następującą uchwałę[ \t]*:(?!\s*(?:UZASADNIENIE|Uzasadnienie)\b)", "first", unless=("operative",), before="reasoning"),
    Rule("operative", r"(?<=\s)(?:(?:\d{1,2}|[IVX]{1,4})[.)]\s*)?(?:(?:zamkniętą rozprawę|na podstawie art\. [^\n]{0,160}?)\s)?(?:skierować|wyznaczyć|podjąć|połączyć|przedstawić|otworzyć|wezwać|zobowiązać|odroczyć|oddalę)\b(?! się)",
         "first", unless=("operative",), before="reasoning"),
    Rule("opinion", r"(?:Zdanie odrębne|ZDANIE ODRĘBNE)\s*(?=sędzi)", "all"),
]

# Germany (BVerwG). The trailing metadata block (Sachgebiet:, Rechtsquellen:, Leitsatz:) is a note.
_LD = r"^[ \t]*(?:#{1,4} )?"
DE = [
    Rule("note", _LD + r"Sachgebiet[ \t]*:", "first", after=0.5),
    Rule("operative", _LD + r"(?:" + sp("Tenor") + r")[ \t]*:?[ \t]*$", "first"),
    Rule("operative", r"(?:für Recht erkannt|beschlossen|entschieden) ?:", "first", unless=("operative",)),
    Rule("operative", r"(?:" + sp("für Recht erkannt") + "|" + sp("beschlossen") + "|" + sp("entschieden") + r") ?:", "first", unless=("operative",)),
    Rule("headnote", _LD + r"(?:Amtlicher )?(?:Leitsatz|Leitsätze|Orientierungssatz|Orientierungssätze)[ \t]*:?[ \t]*$", "first", before="operative"),
    Rule("procedure", _LD + r"(?:" + sp("Tatbestand") + r"|Sachverhalt)[ \t]*:?[ \t]*$", "first"),
    Rule("reasoning", _LD + r"(?:" + sp("Entscheidungsgründe") + "|" + sp("Gründe") + r"|Aus den Gründen)[ \t]*:?[ \t]*$", "first"),
    Rule("opinion", _LD + r"(?:Abweichende Meinung|Sondervotum)[^\n]{0,120}$", "all"),
    # run-in order without "beschlossen:" (e.g. cost orders): the first line opening with wird/werden before the reasons
    Rule("operative", r"(?m)^[ \t]*(?:wird|werden)\b", "first", unless=("operative",), before="reasoning"),
]


# Netherlands (Hoge Raad), text copies and role-less sections of the decision XML.
NL = [
    Rule("procedure", _L + r"(?:\d+\.?\s+)?(?:Procesverloop|Het geding|Geding in cassatie)(?:[^\n]{0,60}$|(?=[ \t]+(?:Voor|Het|De|Bij|Eiser|Belanghebbende)\b))", "first"),
    Rule("reasoning", _L + r"(?:\d+\.?\s+)?(?:Beoordeling|Uitgangspunten)(?:[^\n]{0,80}$|(?= van het (?:middel|cassatiemiddel|beroep|principale|incidentele)))", "first"),
    Rule("operative", _L + r"(?:\d+(?:\.\d+)*\.?[ \t]*|\.[ \t]*)?Beslissing\b(?=[ \t.:]*$|[ \t.:]+De Hoge Raad\b)", "last"),
    # older decisions without a heading: the first dispositive verb at a line start in the second half
    Rule("operative", r"(?:^[ \t]*|(?<=;[ \t])|(?<=;\n))(?:- )?(?:[Vv]erwerpt|[Vv]ernietigt|[Cc]asseert|[Vv]erklaart|[Ww]ijst)\b(?= \S)",
         "first", after=0.5, unless=("operative",)),
    Rule("signature", _L + r"Dit (?:arrest|beschikking|uitspraak) is (?:gewezen|(?:op [^\n]{0,40})?vastgesteld)", "last"),
]
