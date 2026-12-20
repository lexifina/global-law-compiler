"""Guard screens for metadata-only evidence; no change to downstream clipping screens."""
from eu import T,re
# Unambiguous vocabulary false matches in the conservative clip filter. Verordnung
# (DE regulation) is not vero (FI tax), homologation (type approval) not a name.
TERMS=re.compile(r'''(?ix)(?:verord(?:nung|ening)\w*|\b(?:homolog(?:ation[s]?|ación|ad[oa]s?)|bénéfi(?:ce[s]?|cier|cient|ciant|ciaires?)|beneficiarios?|avantage[s]?|admissibilit[ée]|admissibles?|nombre\s+(?:de|des|d[’'])|particuliers?\s+(?:de|à|au|que)|en\s+particulier|demandeurs?\s+(?:de|doit|est|sont|qui)|admissions?\s+(?:à|au|de)|ministre\s+(?:de|du|chargé|compétent|ayant)|individualverkehrs\w*|individuel(?:le)?s?\s+(?:de|des)|adressées\s+(?:au|à)|titularidad|centres?\s+privados|pension[s]?\s+(?:de|complémentaire|professionnelle|d[’']|prévue)|mise\s+à\s+la\s+retraite|domiciliation\s+des\s+sociétés)\b)''')
def restricted(t):
    if not T.restricted(t):return False
    return T.restricted(TERMS.sub(' ',t))
