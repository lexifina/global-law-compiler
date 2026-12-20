"""Execution formulas: the line that opens the closing block after the last provision.

One table, by language, of the formulas that several frontends matched with their own copies:
  landact/closing.py EXEC_LINE and _execution, repo_prov/embedded.py EXECUTION, SIGN and CLOSING,
  landprov/adapter.py CLOSING, multilang/adapter.py _CH_WITNESS, pdffam/adapter.py EN_CLOSING,
  landprov/local_print.py _DE_TAIL (main at 028b20f5).
Interface (stable):
  execution_line(t, langs=None) -> Optional[str]   language tag of the first formula that opens line t
  formulas(*langs) -> tuple[re.Pattern, ...]       the compiled patterns, for frontends that combine them
  LANGS                                            the language tags in the table
Each pattern is anchored at the start of the stripped line (Markdown '#', '*' and '>' are skipped), so
mentions inside running prose ("as provided in witness whereof clauses") never match. Nothing here
decides where the block ends; use furniture.signature_start or span_close for that.
Adopting it: pass only the languages your family holds, compare the absorb census of one shard
before and after, and keep a local pattern for anything this table does not cover.
"""
from __future__ import annotations

import re
from typing import Iterable, Optional

_LEAD = r"^[\s#*>]*"

_TABLE: dict[str, tuple[str, ...]] = {
    "es": (r"¡?(?:Publ[ií]quese|Comun[ií]quese)(?: y c[uú]mplase| y ej[eé]cutese| al Poder Ejecutivo)?\b",
           r"T[eé]ngase como (?:Resoluci[oó]n|Ley|Decreto|Ordenanza|Acuerdo)\b",
           r"Dad[oa] en (?:la residencia del Poder|la ciudad de|la Sala de Sesi\w+|Santo Domingo|"
           r"sesi[oó]n (?:ordinaria|extraordinaria))\b",
           r"Dad[oa] en [^,]{2,60}, a los (?:\w+ )?d[ií]as del mes de\b",
           r"(?:EN FE DE LO CUAL|En fe de lo cual|EN TESTIMONIO DE LO CUAL|Hecho en|HECHO EN|Firmado en)\b",
           r"(?:DADO|DADA) EN\b"),
    "pt": (r"Publique-se e cumpra-se\b", r"Visto e aprovado\b",
           r"Pal[aá]cio dos Bandeirantes,? +(?:(?:aos )?[0-9]|na data da assinatura digital\b)",
           r"Pal[aá]cio do Gov[eê]rno\b",
           r"Assembl[eé]ia Legislativa do Estado de S[aã]o Paulo, aos\b"),
    "it": (r"Dat[oa] (?:dalla Nostra Residenza|dalla|dal|a|in)\s", r"In fede di che\b",
           r"(?:Fatto|Firmato) a\b"),
    "fr": (r"Fait (?:à|a) .{1,60}, en (?:deux|trois) exemplaires\b", r"(?:EN FOI DE QUOI|En foi de quoi)\b",
           r"(?:Fait|Signé) à\b", r"Je certifie\b"),
    "en": (r"(?:IN WITNESS WHEREOF|In witness whereof)\b", r"Given under (?:my |the )?(?:Official |Common )?"
           r"(?:Seal|hand)\b", r"GIVEN under (?:my |the )?(?:Official |Common )?Seal\b",
           r"(?:BY ORDER OF\b|By order of the\b)", r"Dated (?:this|at)\b.*\b(?:day|20[0-9]{2}|19[0-9]{2})\b",
           r"Done (?:at|in duplicate)\b", r"I hereby certify\b"),
    "de": (r"Ausgefertigt\b", r"Bekanntmachungsvermerk\b", r"Zu Urkund(?:e)? (?:dessen|des)\b",
           r"(?:(?:So g|G)eschehen|Unterzeichnet|Erstellt|Gegeben) (?:zu|in|am|im|und|auf)\b"),
    "id": (r"(?:Ditetapkan|Diundangkan)\s+di\s+",),
    "vi": (r"(?:TM\. ỦY BAN NHÂN DÂN|KT\. CHỦ TỊCH|KT\. BỘ TRƯỞNG|TM\. CHÍNH PHỦ|Nơi nhận:)",),
    "ar": (r"صدر\s",),
}
# The German pattern is matched case-sensitively: lowercase "ausgefertigt" occurs in prose.
_CASE = {"de", "vi", "ar"}
_RX = {k: tuple(re.compile(_LEAD + p, 0 if k in _CASE else re.I) for p in v) for k, v in _TABLE.items()}
LANGS = tuple(_TABLE)
_HSPACE = re.compile(r"[ \t\u00a0\u2007\u202f]{2,}|[\t\u00a0\u2007\u202f]")


def formulas(*langs: str) -> tuple[re.Pattern, ...]:
    out: list[re.Pattern] = []
    for k in (langs or LANGS):
        out.extend(_RX[k])
    return tuple(out)


def execution_line(t: str, langs: Optional[Iterable[str]] = None) -> Optional[str]:
    if not t or len(t) > 400:
        return None
    # Matching view only: runs of horizontal spaces count as one space (FLAG-40268).
    # Line breaks are kept, and the caller receives a language tag, never an offset.
    t = _HSPACE.sub(" ", t)
    for k in (tuple(langs) if langs else LANGS):
        if any(r.match(t) for r in _RX.get(k, ())):
            return k
    return None
