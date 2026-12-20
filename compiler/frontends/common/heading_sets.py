"""Per-language division-heading patterns for common.span_close.close_span(headings=...).

span_close.DEFAULT_HEADINGS covers ja/zh, en CHAPTER/PART/TITLE/DIVISION, fr, es, pt,
sr/ru and tr.  The B1 verdicts of 16 Dec (06:16-09:00Z) show provisions running on into
division headings it does not know: HU "VI. FEJEZET" (f-repo-act 24.§), PL "Rozdział 2."
(f-land-act §4), IT "CAPO II" after Art.16 (f-repo-act), PK/UK "SCHEDULE" (f-pdf),
CZ "HLAVA II", GR "ΚΕΦΑΛΑΙΟ Β΄", DE "Abschnitt 2", RO "CAPITOLUL II", NL "HOOFDSTUK 2";
added 16 Dec 10:5xZ: VI "Chương" (f-gazette), KR "제1장" and "부칙" (f-repo-act), ID "BAB V" (f-land-act);
added 16 Dec 14:xxZ from the cross-corpus markdown census of B1 samples: fr "1ER/1re/Ibis",
nl caption-on-line "Hoofdstuk 2. Wijzigingen ...", cs ordinals in -Í ("ČÁST PRVNÍ"), it "Capitolo primo ...".

Interface (stable):
    SETS: dict[str, tuple[str, ...]]       named heading pattern sets (regex strings,
                                           matched on the left-stripped line, as span_close)
    headings_for(*names, default=True) -> tuple[str, ...]
        span_close.DEFAULT_HEADINGS (unless default=False) + the named sets, in order,
        without duplicates.  Unknown names raise KeyError.
Use: close_span(data, a, b, headings=headings_for("hu")) for each provision extent.
Patterns are anchored so that a sentence that merely begins with the word is not a
heading: the heading word plus its number must end the line, or be followed only by a
short caption on the same line in the uppercase styles.
"""
from __future__ import annotations

from .span_close import DEFAULT_HEADINGS

_ROM = r"[IVXLCDM]+"
_N = r"(?:[0-9]+|" + _ROM + r")"
_E = r"\.?\s*$"            # number then optional dot, end of line
_GR = r"[Α-Ω]{1,3}[΄'ʹ]?"
_IT_ORD = (r"(?:primo|secondo|terzo|quarto|quinto|sesto|settimo|ottavo|nono|decimo|unico"
           r"|PRIMO|SECONDO|TERZO|QUARTO|QUINTO|SESTO|SETTIMO|OTTAVO|NONO|DECIMO|UNICO)")  # Greek numerals: Α΄, ΙΒ΄

_ES_ORD = (r"(?:PRIMER[OA]?|SEGUND[OA]|TERCER[OA]?|CUART[OA]|QUINT[OA]|SEXT[OA]|S[EÉ]PTIM[OA]|SETIM[OA]|OCTAV[OA]"
           r"|NOVEN[OA]|D[EÉ]CIM[OA]|[ÚU]NIC[OA]|Primer[oa]?|Segund[oa]|Tercer[oa]?|Cuart[oa]|Quint[oa]|Sext[oa]"
           r"|S[eé]ptim[oa]|Setim[oa]|Octav[oa]|Noven[oa]|D[eé]cim[oa]|[ÚU]nic[oa])")

SETS: dict[str, tuple[str, ...]] = {
    "hu": (_N + r"\.\s+(?:FEJEZET|Fejezet|RÉSZ|Rész|CÍM|Cím|ALCÍM)\s*$",),
    "pl": (r"(?:ROZDZIAŁ|Rozdział|DZIAŁ|Dział|ODDZIAŁ|Oddział|TYTUŁ|Tytuł)\s+" + _N + r"[a-z]?" + _E,),
    "cs": (r"(?:ČÁST|HLAVA|Hlava|DÍL|Díl|ODDÍL|Oddíl|ČASŤ|Časť)\s+(?:" + _N + r"|[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]+[ÁÍ])" + _E,),
    "it": (r"(?:CAPO|Capo|TITOLO|Titolo|SEZIONE|Sezione|PARTE|Parte)\s+(?:" + _N + r"|UNICO|PRIMO|I-bis)" + _E,
           # ch (TI) / it: "TITOLO I Osservatorio cantonale", "Capitolo primo Attività di sostegno"
           r"(?:CAPO|Capo|CAPITOLO|Capitolo|TITOLO|Titolo|SEZIONE|Sezione)\s+(?:" + _N + r"|" + _IT_ORD + r")"
           r"(?:\s*[.:–-]?\s+[A-ZÀÈÉÌÒÙ][^.;:]{0,100})?\s*$"),
    "ro": (r"(?:CAPITOLUL|Capitolul|TITLUL|Titlul|SECȚIUNEA|SECŢIUNEA|Secțiunea|Secţiunea)\s+(?:" + _N + r"|a\s+[0-9]+-a)" + _E,),
    "de": (r"(?:ABSCHNITT|Abschnitt|KAPITEL|Kapitel|TEIL|Teil|UNTERABSCHNITT|Unterabschnitt|TITEL|Titel)\s+" + _N + r"[a-z]?" + _E,
           r"(?:Erster|Zweiter|Dritter|Vierter|Fünfter|Sechster|Siebter|Achter|Neunter|Zehnter)\s+(?:Abschnitt|Teil|Titel)\s*$"),
    "nl": (r"(?:HOOFDSTUK|Hoofdstuk|AFDELING|Afdeling|TITEL|Titel|PARAGRAAF|Paragraaf)\s+" + _N + r"[A-Za-z]?" + _E,
           # be (Flemish): "Hoofdstuk 2. Wijzigingen van het decreet ...", caption on the same line
           r"(?:HOOFDSTUK|Hoofdstuk|AFDELING|Afdeling|TITEL|Titel)\s+" + _N + r"[A-Za-z]?\.\s+[A-Z][^;:]{0,120}$"),
    # fr: "CHAPITRE 1ER : DISPOSITIONS COMMUNES", "Titre 1er : ...", "Section 1re. - ...",
    # "CHAPITRE Ibis. - (...)" (fr-jo, be/fr, ast); suffixes the default set lacks.
    "fr": (r"(?:CHAPITRE|Chapitre|TITRE|Titre|SECTION|Section|SOUS-SECTION|Sous-section|LIVRE|Livre)\s+"
           r"(?:[0-9]+|" + _ROM + r")(?:ER|er|RE|re|ère|ERE|bis|ter|quater)?(?=\s*(?:[._:—–-]|$)|\s+[A-ZÀÂÉÈÊÎÔÛÇ])",),
    "gr": (r"(?:ΚΕΦΑΛΑΙΟ|ΜΕΡΟΣ|ΤΜΗΜΑ|ΤΙΤΛΟΣ|Κεφάλαιο|Μέρος|Τμήμα)\s+(?:" + _GR + r"|[0-9]+)" + _E,),
    "en_schedule": (r"(?:THE\s+)?(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH)?\s*SCHEDULE(?:\s+" + _N + r")?\s*(?:\[.*\])?\s*$",
                    r"Schedule\s+" + _N + r"\s*$"),
    # vi: "Chương I", "Chương 2. NHỮNG QUY ĐỊNH CHUNG", "Mục 1", "Phần thứ nhất"; a caption on the
    # same line must carry no lowercase letter (so "Mục 1 Điều này ..." running text is not cut).
    "vi": (r"(?:CHƯƠNG|Chương|MỤC|Mục|PHẦN|Phần)\s+(?:" + _N + r"|thứ\s+\w+|THỨ\s+\w+)\.?(?:\s*[.:–-]?\s*[^a-zđàáảãạâầấẩẫậăằắẳẵặèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ]*)?$",),
    # ko: "제1장 총칙", "제2절", "제3편 ...", "부칙", "부칙 <제12345호, 2007. 1. 1.>"; short caption only.
    "ko": (r"제\s*[0-9]+\s*(?:편|장|절|관)(?:의\s*[0-9]+)?(?:\s+[^.。,]{1,30})?\s*$",
           r"부\s*칙(?:\s*[<(〈].*[>)〉])?\s*$"),
    # us_cfr: Federal Register amendatory parts, "Subpart SS—Texas", "Subpart T—Louisiana",
    # "PART 1611—ELIGIBILITY" (letters are not in _NUM); use with close_span(strip_md=True)
    # on markdown renditions ("## Subpart SS—Texas"). f-gazette B1.3, 16 Dec.
    "us_cfr": (r"(?:SUBPART|Subpart)\s+[A-Z]{1,3}(?:\s*[—–-].*)?\s*$",
               r"PART\s+[0-9]+[a-z]?\s*[—–-].*$"),
    # hu: "Záró rendelkezések" / "ZÁRÓ RENDELKEZÉSEK" (final provisions) as a heading line.
    "hu_final": (r"(?:Záró rendelkezések|ZÁRÓ RENDELKEZÉSEK|Átmeneti rendelkezések|ÁTMENETI RENDELKEZÉSEK)\s*$",),
    # es_ord: "SECCIÓN SETIMA", "CAPÍTULO PRIMERO", "TÍTULO II DISPOSICIONES ..." (cr/ar/es, land-prov-2 B1.7);
    # ordinal words in either gender, caption on the same line only in capitals.
    "es_ord": (r"(?:SECCI[ÓO]N|Secci[óo]n|CAP[ÍI]TULO|Cap[íi]tulo|T[ÍI]TULO|T[íi]tulo|LIBRO|Libro)\s+(?:" + _N + r"|" + _ES_ORD + r")"
               r"(?:\s*[.:–-]?\s+[^a-záéíóúñ]{1,100})?\s*$",),
    # fr_dispositif: dispositive articles of a French decision, "Article 1er : ...", "Article 2 : ..."
    # (courts B1.3, FR-CE); bind as a heading only in decision adapters.
    "fr_dispositif": (r"Article\s+(?:1er|[0-9]+)\s*:",),
    # id: "BAB I", "BAB II KETENTUAN UMUM", "Bagian Kesatu", "Paragraf 1".
    "id": (r"BAB\s+" + _N + r"(?:\s+[^a-z]{1,80})?\s*$",
           r"(?:Bagian|BAGIAN)\s+(?:Kesatu|Pertama|Ke[a-z]+|KESATU|PERTAMA|KE[A-Z]+)\s*$",
           r"(?:Paragraf|PARAGRAF)\s+[0-9]+\s*$"),
}


def headings_for(*names: str, default: bool = True) -> tuple[str, ...]:
    out: list[str] = list(DEFAULT_HEADINGS) if default else []
    for n in names:
        for p in SETS[n]:
            if p not in out:
                out.append(p)
    return tuple(out)
