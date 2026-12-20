"""Reference resolution for the four P6 courts (FLAG-60111, B1.2).

A citation whose act is identified and whose tree is held in the store (French codes in glc-f-repo-prov
gen1, Polish codes in glc-p4-pl gen1) is "resolved" with target_instrument that work; an identified act
with no held tree is a coverage gap (resolution "not_held", no target) and says which act it names.  A citation whose act cannot
be identified from its own words stays "ambiguous" with that explanation.  Decision citations are
not looked up across bundles in this build: "not_held", no target.  A coverage gap is never a fault.
"""
import re
import unicodedata

# Polish code abbreviations -> index act id (index/pl) ; held trees in store glc-p4-pl gen1 (works leg:pl/du/<y>/<poz>)
PL_ACTS = {"k.p.a.": "ustawa/1960/168", "p.p.s.a.": "ustawa/2002/1270", "k.c.": "ustawa/1964/93",
           "k.p.c.": "ustawa/1964/296", "k.k.": "ustawa/1997/553", "k.p.k.": "ustawa/1997/555",
           "k.k.w.": "ustawa/1997/557", "k.k.s.": "ustawa/1999/930", "k.p.": "ustawa/1974/141",
           "k.w.": "ustawa/1971/114", "k.r.o.": "ustawa/1964/59", "o.p.": "ustawa/1997/926",
           "u.p.d.o.f.": "ustawa/1991/350", "u.p.d.o.p.": "ustawa/1992/86", "u.p.t.u.": "ustawa/2004/535"}
PL_CONST = "konstytucja/1997/483"
PL_HELD = {"ustawa/1960/168", "ustawa/2002/1270", "ustawa/1964/93", "ustawa/1964/296", "ustawa/1997/553",
           "ustawa/1997/555", "ustawa/1997/557", "ustawa/1999/930", "ustawa/1974/141", "ustawa/1971/114",
           "ustawa/1964/59", PL_CONST}
PL_STORE = "glc-p4-pl gen1"

# French codes in index/fr (acts codes/<slug>); index_act rows of store glc-f-repo-prov gen1 s212 map
# n:fr/codes/<slug> -> w:n:fr/codes/<slug> for all of them.
FR_CODES = frozenset("""code-civil code-de-commerce code-de-deontologie-des-architectes code-de-justice-administrative
code-de-justice-militaire-071360 code-de-l-action-sociale-et-des-familles code-de-l-artisanat code-de-l-aviation-civile
code-de-l-education code-de-l-energie code-de-l-entree-et-du-sejour-des-etrangers-et-du-droit-d-asile
code-de-l-environnement code-de-l-expropriation-pour-cause-d-utilite-publique code-de-l-organisation-judiciaire
code-de-l-urbanisme code-de-la-commande-publique code-de-la-consommation code-de-la-construction-et-de-l-habitation
code-de-la-defense code-de-la-famille-et-de-l-aide-sociale code-de-la-justice-penale-des-mineurs
code-de-la-legion-d-honneur-et-de-la-medaille-militaire code-de-la-mutualite code-de-la-propriete-intellectuelle
code-de-la-recherche code-de-la-route code-de-la-sante-publique code-de-la-securite-interieure
code-de-la-securite-sociale code-de-la-voirie-routiere code-de-procedure-civile code-de-procedure-penale
code-des-assurances code-des-communes code-des-communes-de-la-nouvelle-caledonie code-des-douanes
code-des-impositions-sur-les-biens-et-services code-des-instruments-monetaires-et-des-medailles
code-des-juridictions-financieres code-des-pensions-civiles-et-militaires-de-retraite
code-des-pensions-militaires-d-invalidite-et-des-victimes-de-guerre
code-des-pensions-militaires-d-invalidite-et-des-victimes-de-la-guerre code-des-ports-maritimes
code-des-postes-et-des-communications-electroniques code-des-procedures-civiles-d-execution
code-des-relations-entre-le-public-et-l-administration code-des-transports code-disciplinaire-et-penal-de-la-marine-marchande
code-du-cinema-et-de-l-image-animee code-du-domaine-de-l-etat code-du-domaine-public-fluvial-et-de-la-navigation-interieure
code-du-patrimoine code-du-service-national code-du-sport code-du-tourisme code-du-travail code-du-travail-maritime
code-electoral code-forestier-nouveau code-general-de-la-fonction-publique
code-general-de-la-propriete-des-personnes-publiques code-general-des-collectivites-territoriales
code-general-des-impots-cgi code-minier code-minier-nouveau code-monetaire-et-financier code-penal code-penitentiaire
code-rural code-rural-ancien""".split())
# index_act rows exist for all 77, but no tree of these four is in that shard (checked 16 Dec):
FR_NO_TREE = frozenset(("code-du-travail", "code-de-la-securite-sociale", "code-general-des-impots-cgi",
                        "code-des-impositions-sur-les-biens-et-services"))
FR_ALIAS = {"code-general-des-impots": "code-general-des-impots-cgi", "code-forestier": "code-forestier-nouveau"}
FR_STORE = "glc-f-repo-prov gen1"

# German statute abbreviations -> index/de act ids; no German statute trees are held in the store.
DE_ACTS = {"BGB": "bund/gesetze/bgb", "VwGO": "bund/gesetze/vwgo", "VwVfG": "bund/gesetze/vwvfg",
           "ZPO": "bund/gesetze/zpo", "StGB": "bund/gesetze/stgb", "AO": "bund/gesetze/ao_1977",
           "EStG": "bund/gesetze/estg", "BauGB": "bund/gesetze/bbaug"}
DE_NAMES = {"GG": "Grundgesetz"}
NL_NAMES = {"BW": "Burgerlijk Wetboek", "Rv": "Wetboek van Burgerlijke Rechtsvordering", "Sv": "Wetboek van Strafvordering",
            "Sr": "Wetboek van Strafrecht", "Awb": "Algemene wet bestuursrecht", "AWR": "Algemene wet inzake rijksbelastingen",
            "Grondwet": "Grondwet", "EVRM": "EVRM", "RO": "Wet op de rechterlijke organisatie", "Vw 2000": "Vreemdelingenwet 2000"}

NO_ACT = "no act identified in the citation"
DECISION = "cited decision not checked against held decisions of the court in this build"
# words after a national code title that name another code (territorial, local or foreign), not the national one
_FR_OTHER_CODE = re.compile(r"^(?:de-la-polynesie-francaise|de-polynesie|de-la-nouvelle-caledonie|de-nouvelle-caledonie|"
                            r"de-mayotte|de-saint-pierre-et-miquelon|de-wallis-et-futuna|des-territoires|du-territoire|"
                            r"applicable-a-mayotte|applicable-en|local|monegasque|belge|suisse|luxembourgeois|"
                            r"d-alsace-moselle|de-monaco|de-l-ancien|ancien|de-saint-barthelemy|de-saint-martin|"
                            r"d-outre-mer|des-territoires-d-outre-mer|du-quebec|quebecois|"
                            r"(?:allemand|italien|espagnol|marocain|tunisien|algerien|portugais|neerlandais|autrichien|"
                            r"japonais|senegalais|libanais|ivoirien|camerounais|malgache|grec|turc|egyptien|"
                            r"monegasque|belge|suisse|luxembourgeois|russe|chinois|bresilien|argentin|"
                            r"americain|britannique|anglais|polonais|roumain|danois|suedois|norvegien)(?:ne|e)?s?)(?:-|$)")

_HS = "[ \u00a0\u202f]"
_FR_CODE = re.compile(r"\bcode" + _HS + r"[^\d,;.()\n]{2,90}", re.I)
_FR_LOI = re.compile(r"\b(loi|décret|ordonnance)(?:" + _HS + r"+organique)?" + _HS + r"+n°" + _HS + r"?([\d\-]+)", re.I)
_FR_DATED = re.compile(r"\b(loi|décret|ordonnance)(?:" + _HS + r"+organique)?" + _HS + r"+du" + _HS + r"+(\d{1,2}(?:er)?" + _HS + r"+\w+" + _HS + r"+\d{4})", re.I)
_FR_OTHER = re.compile(r"\b(Constitution|convention|règlement|directive)\b", re.I)
_PL_CODE = re.compile(r"(?<![\w.])(" + "|".join(re.escape(c) for c in sorted(PL_ACTS, key=lambda c: (-len(c), c))) + r")(?!\w)")
_PL_CONST = re.compile(r"\bKonstytucj", re.I)
_DE_ABK = re.compile(r"(?<!\w)(" + "|".join(sorted(list(DE_ACTS) + list(DE_NAMES), key=lambda c: -len(c))) + r")(?!\w)")
_NL_ABK = re.compile(r"(?<!\w)(Vw 2000|" + "|".join(sorted((k for k in NL_NAMES if k != "Vw 2000"), key=lambda c: -len(c))) + r")(?!\w)")
_NL_WET = re.compile(r"\bWet(?:" + _HS + r"[A-Za-z0-9]+){1,8}")


def fr_slug(title):
    t = unicodedata.normalize("NFKD", title.lower().replace("\u2019", "'"))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def _fr_code(span):
    m = _FR_CODE.search(span)
    if not m:
        return None
    words = fr_slug(m.group(0)).split("-")
    for n in range(len(words), 1, -1):        # longest held title that the words start with
        slug = "-".join(words[:n])
        slug = FR_ALIAS.get(slug, slug)
        if slug in FR_CODES:
            rest = "-".join(words[n:])
            if n < len(words) and _FR_OTHER_CODE.match(rest):
                return False        # a territorial, local or foreign code: not the national one in index fr
            return slug
    return False


def _legislation(court, span):
    if court == "pl-nsa":
        m = _PL_CODE.search(span)
        act = PL_ACTS[m.group(1)] if m else (PL_CONST if _PL_CONST.search(span) else None)
        if act is None:
            return "ambiguous", NO_ACT
        y, p = act.split("/")[1:]
        if act in PL_HELD:
            work = "leg:pl/du/%s/%s" % (y, p)
            return "resolved", "act identified as index pl %s; tree held in store %s as %s" % (act, PL_STORE, work), work
        return "not_held", "act identified as index pl %s; no tree of it in this bundle; not held as a tree in the store" % act
    if court == "fr-cass":
        slug = _fr_code(span)
        if slug:
            if slug not in FR_NO_TREE:
                work = "w:n:fr/codes/" + slug
                return "resolved", "act identified as index fr codes/%s; tree held in store %s as %s" % (slug, FR_STORE, work), work
            return "not_held", "act identified as index fr codes/%s; no tree of it in this bundle; not held as a tree in the store" % slug
        if slug is False:
            return "not_held", "code named in the citation is not in index fr; not held as a tree"
        m = _FR_LOI.search(span)
        if m:
            return "not_held", "%s n° %s; not looked up in this build; no tree of it in this bundle" % (m.group(1).lower(), m.group(2))
        m = _FR_DATED.search(span)
        if m:
            return "not_held", "%s du %s; not looked up in this build; no tree of it in this bundle" % (
                m.group(1).lower(), re.sub(_HS + "+", " ", m.group(2)))
        m = _FR_OTHER.search(span)
        if m:
            return "not_held", "%s named in the citation; not looked up in this build" % m.group(1).lower()
        return "ambiguous", NO_ACT
    if court == "de-bverwg":
        m = _DE_ABK.search(span)
        if m and m.group(1) in DE_ACTS:
            return "not_held", "act identified as index de %s; no German statute trees held in the store" % DE_ACTS[m.group(1)]
        if m:
            return "not_held", "act named %s; no German statute trees held in the store" % DE_NAMES[m.group(1)]
        return "ambiguous", NO_ACT
    if court == "nl-hr":
        m = _NL_ABK.search(span)
        if m:
            return "not_held", "act named %s; no Dutch statute trees held in the store" % NL_NAMES[m.group(1)]
        m = _NL_WET.search(span)
        if m:
            return "not_held", "act named %s; not looked up in this build; no Dutch statute trees held in the store" % (
                re.sub(_HS + "+", " ", m.group(0)))
        return "ambiguous", NO_ACT
    return "ambiguous", NO_ACT


def resolve3(court, kind, span):
    """(resolution, explanation, target_instrument or None) for one citation span of `court`."""
    if kind == "decision":
        return "ambiguous", DECISION, None
    r = _legislation(court, span)
    return r if len(r) == 3 else (r[0], r[1], None)


def resolve(court, kind, span):
    """(resolution, explanation) for one citation span of `court`; kind is legislation or decision."""
    return resolve3(court, kind, span)[:2]


def held_works():
    """Every work this resolver may name as target_instrument (the corpus given to the validator)."""
    w = {"w:n:fr/codes/" + c for c in FR_CODES - FR_NO_TREE}
    w |= {"leg:pl/du/%s/%s" % tuple(a.split("/")[1:]) for a in PL_HELD}
    return frozenset(w)


# stores holding the trees of held_works(), for the validator --corpus option (checked 16 Dec)
CORPUS_DIRS = ("glc-f-repo-prov/gen1/s212",) + tuple("glc-p4-pl/gen1/" + s for s in (
    "s00", "s39", "s40", "s41", "s42", "s49", "s50", "s52", "s55"))
