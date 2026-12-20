"""Label grammar for Formex designations (family rule eu-fmx/4): 'Article 3a' -> '3a', '1.' -> '1',
'(b)' -> 'b', 'ANNEX IV' -> 'iv', 'Part A' -> 'a'. Non-ASCII characters are percent-escaped (UTF-8 octets)."""
import re
from urllib.parse import unquote

GRAMMAR = "eu-fmx/4"
LEAD = re.compile(r"^\s*(the\s+)?(annex|appendix|article|title|chapter|section|subsection|part|point|"
                  r"paragraph|table|protocol|book|schedule|subpart)\b\.?\s*", re.I)
KEEP = re.compile(r"[^a-z0-9.]")


def canon(s):
    """Printed designation -> canonical step label ('' when nothing is left)."""
    s = s.replace("\u00a0", " ").strip()
    s = LEAD.sub("", s)
    s = s.strip().strip("()[].,:;").strip().lower()
    s = s.replace("(", "").replace(")", "").replace(" ", "")
    return KEEP.sub(lambda m: "".join("%%%02X" % b for b in m.group(0).encode("utf-8")), s).strip(".")


def unescape(label):
    """Canonical label -> its characters (percent escapes are UTF-8 octets)."""
    return unquote(label, encoding="utf-8", errors="strict")


def roundtrip_ok(raw, label):
    """canon() of the printed designation gives the label, and decoding and canonicalising again is stable."""
    try:
        return canon(raw) == label and canon(unescape(label)) == label
    except UnicodeDecodeError:
        return False


# Read designation continuations on the SAME line. E.g. the A in ANNEX II A is
# a suffix only at the end of the designation line, not in 'A description'.
_SP = r"[^\S\r\n]"
_WORD = r"(?i:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
_ROM = r"(?:[IVXLCDM]+(?:[A-Z]|[a-z]{1,2})?|[ivxlcdm]+)"
_ID = rf"(?:{_WORD}|{_ROM}|[0-9]+[A-Za-z]{{0,2}}|[A-Z][0-9]+|[A-Z]a|\([A-Z]\)|[A-Za-z])"
_CONT = r"(?:[./-](?:[0-9]+[A-Za-z]?|[IVXLCDM]+|[A-Z])|\([A-Za-z0-9]+\))*"
_NAME = r"(?i:annex|appendix|chapter|section|subsection|article|title|book|part|subpart|schedule|point|protocol)"
_NAMED = (rf"(?:(?i:subpart){_SP}+[A-Z][a-z]?[A-Z]{{1,6}}(?!\w)|{_NAME}(?:{_SP}+[-−]?|-){_ID}{_CONT}(?!\w))"
          rf"(?:{_SP}+(?:[A-Z]|\([IVXLCDM]+\))(?={_SP}*(?:\n|$)))?")
ANNEX_HEAD = re.compile(rf"^\s*((?=(?i:annex|appendix)\b)(?:{_NAMED}|(?i:annex|appendix)))")
# Free-standing headings lack a noun, so require punctuation, a whole
# designation line, a structured aircraft code or a customs data-element code.
_STEP = re.compile(
    rf"^\s*({_NAMED}|"
    rf"E{_SP}+\d{{3,4}}(?:{_SP}*[a-z]|[A-Z])?(?:{_SP}*\([IVXivx]+\))?(?!\d)|"
    r"[IVXLCDM]+[-.][A-Z]\.?(?=\s|$)|"
    r"[A-Z]\.[A-Z]{2}(?=\s|$)|"
    r"[0-9][A-E]\d?(?=[A-Z][a-z])|"
    rf"\d\d{_SP}+\d\d{_SP}+\d{{3}}{_SP}+\d{{3}}\b|"
    r"[A-Z]{2,8}(?:\.[A-Z]{1,8})*\.\d+[a-z]?(?:\.[A-Z]+)*\b|"
    r"(?:\d+[a-zA-Z]?|[A-Z])(?:[./](?:\d+[a-zA-Z]?|[A-Z]))+\.?\)?(?=\s|$)|"
    r"(?:\d+[a-zA-Z]?|[IVXLCDM]+|[A-Za-z])[.)](?=\s|$)|"
    r"\((?:\d+[a-z]?|[ivxlcdm]+|[A-Za-z])\)(?=\s|$)|"
    rf"(?:\d+[a-zA-Z]?|[IVXLCDM]+|[A-Z])(?={_SP}*(?:\n|$)))")
BULLET = re.compile(r"\s*(?:[-‐‑‒–—―−•●▪◦‣·□\uf106+=*…]+|\(\*+\)|\+/-)\s*")


def annex_label(heading):
    """The designation starting an annex heading; a bare noun is not a number."""
    m = ANNEX_HEAD.match(heading)
    return m[1] if m else None


# A reserved subpart may be entirely parenthesised. Accept only a
# designation line, not parenthetical references in a longer title. A
# final component like 3(B) sometimes has no second closing bracket.
_WRAPPED = re.compile(rf"^\s*\(({_NAMED})(?:{_SP}+[–—-]{_SP}+NOT APPLICABLE)?(?:\)|(?<=\))){_SP}*(?=\n|$)")


# These families designate a structural TITLE, not an ordinary paragraph.
# Keep their namespaces (Zone A, Method A, etc.) and require a bounded
# identifier, not merely the first letter of a caption (Table of contents).
_SUB = rf"sub[-‐‑{_SP}]?(?:section|chapter|appendix|annex|division|part|paragraph)"
_FAMILY = (rf"(?i:{_SUB}|appendice|ttitle|zone|ζ[ωώ]νη|model|methods?|tier|note|"
           rf"figure|table|category(?:{_SP}+chronic)?|rule|regulation|series|reform|investment|"
           rf"undertaking|commitment|criterion|(?:operational{_SP}+)?objective|template|module|"
           rf"principle|step|attachment|thematic{_SP}+priority|project|axis|map|group|condition|"
           rf"action|entry|box|list|option|formula|example|page|guideline|sketch|test|"
           rf"fishing{_SP}+datasheet|ifric{_SP}+interpretation)")
_NUMBER = r"(?:[0-9]+[A-Za-z]{0,2}|[A-Z][0-9]+[a-z]?|[IVXLCDM]+[A-Za-z]?|[A-Z])"
# A compound designation in one TITLE is one step. Only recognise
# environmental group qualifiers on a designation line of their own.
_ENV = rf"(?:{_SP}+\((?i:soil|surface{_SP}+water)\))?"
_ORDINAL = (r"(?i:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|"
            r"eleventh|twelfth|thirteenth|fourteenth)")
_FORM = rf"(?i:EASA{_SP}+Form){_SP}+[0-9]+[A-Za-z]?"
_QUALIFIED = (
    rf"(?i:category){_SP}+{_NUMBER}\.{_SP}+(?i:part){_SP}+{_NUMBER}{_CONT}|"
    rf"(?i:note){_SP}+[A-Z]{_SP}+\((?i:table){_SP}+[0-9]+{_CONT}\)|"
    rf"(?i:group){_SP}+[0-9]+,{_SP}+T[0-9]+(?:{_ENV}{_SP}+(?i:and){_SP}+T[0-9]+)?"
    rf"(?={_ENV}(?:{_SP}*:)?{_SP}*(?:\n|$))|"
    rf"(?i:test{_SP}+nos\.?){_SP}+[0-9]+{_SP}+(?i:and){_SP}+[0-9]+|"
    rf"(?i:appendices){_SP}+[0-9]+{_SP}+(?i:to){_SP}+[0-9]+(?={_SP}*(?:\n|$))|"
    rf"{_FORM}(?:,{_SP}+[0-9]+[a-z]?)*(?:{_SP}+and{_SP}+[0-9]+[a-z]?)?|"
    rf"(?i:categories){_SP}+[A-Z][0-9]+(?:/[A-Z][0-9]+)+|"
    rf"(?i:union{_SP}+general{_SP}+export{_SP}+authorisation{_SP}+no\.?){_SP}+EU[0-9]+|"
    rf"{_ORDINAL}{_SP}+(?i:instalment)(?={_SP}+\(Q[1-4](?:{_SP}+|-)[0-9]{{4}}\))|"
    rf"ANNEX[IVXLCDM]+(?={_SP}*(?:\n|$))")
_STRUCT = re.compile(
    rf"^\s*(?:"
    rf"(\[(?:{_NAMED}|PART-[A-Z]{{2,6}})\]){_SP}*(?=\n|$)|"
    rf"((?:(?i:figure){_SP}+{_NUMBER}{_CONT}{_SP}+\([a-z]\)|"
    rf"(?i:model){_SP}+{_NUMBER}{_SP}*[—–-]{_SP}*(?i:part){_SP}+{_NUMBER}|"
    rf"(?i:attachment){_SP}+[0-9]+–[A-Z]|"
    rf"(?i:ζ[ωώ]νη){_SP}+[Α-Ω]{{1,3}}|(?i:table){_SP}+(?:ST|CS)|"
    rf"{_QUALIFIED}|"
    rf"{_FAMILY}{_SP}+(?:[-–—]{_SP}*)?(?:(?i:no)\.?{_SP}+)?{_NUMBER}{_CONT}|"
    rf"SHEET{_SP}+[A-Z]{{1,2}}[0-9]+[A-Z]?(?:/[A-Z]?[0-9]+[A-Z]?)+|"
    rf"(?:SP[aeor]?|RSh|PT|INF|(?:JAR-)?OPS){_SP}*[0-9]+{_CONT}|"
    rf"S[AB][0-9]+(?:\.?[a-z])?))(?!\w))")
# Direct annex titles may lead with an opening quotation mark (inserted text)
# or a parallel-language designation. Keep only the first printed designation.
_ANNEX_TITLE = re.compile(
    rf"^\s*‘?((?i:annex|anexo|annexe|приложение){_SP}+[IVXLCDM]+)(?={_SP}*(?:\n|$)|{_SP}+[—–-]{_SP}+)")
# Caption-first patterns are restricted to direct titles and explicit code
# positions. Do not mine arbitrary references from a caption or the body.
_CAPTION = re.compile(
    rf"^\s*(?:[A-Z][A-Z ,/()–-]+{_SP}+\((MI-[0-9]{{3}})\)(?={_SP}*(?:\n|$))|"
    rf"(?i:groups{_SP}+of{_SP}+information{_SP}+in){_SP}+"
    rf"((?i:table){_SP}+[A-Z]{{1,3}}[0-9]*)(?={_SP}+[–—]|{_SP}*(?:\n|$))|"
    rf"(?!(?i:instructions)\b)[^\r\n]+?{_SP}+[—–]{_SP}+({_FORM})(?={_SP}*(?:\n|$)|{_SP}+referred to\b))")


# A standalone second paragraph can be the designation of the caption
# above it. Do not apply the general heading grammar here: dates, notes
# and references in a subtitle are not new address steps.
PART_SUBTITLE = re.compile(
    rf"^\s*(\[PART-[A-Z]{{2,6}}\]|(?i:part){_SP}+(?:[A-Z]|[IVXLCDM]+|[0-9]+)){_SP}*$|"
    rf"^\s*(PART{_SP}+[IVXLCDM]+){_SP}+OF{_SP}+THE{_SP}+[A-Z]")


# A spaced second component is ambiguous (e.g. A. EU regulations).
# Only the matching groups-of-information table licenses that reading.
COLUMN_CODE = re.compile(rf"^\s*(([A-Z])\.{_SP}+[A-Z]{{2}})(?=\s|$)")


def in_column_group(title, letter):
    m = _CAPTION.match(title)
    return bool(m and m[2] and m[2].split()[-1] == letter)


def heading_label(heading):
    if m := _STRUCT.match(heading):
        return m[1] or m[2]
    if m := _WRAPPED.match(heading):
        return m[1]
    if m := _ANNEX_TITLE.match(heading):
        return m[1]
    if m := _STEP.match(heading):
        return m[1]
    if m := _CAPTION.match(heading):
        return m[m.lastindex]
    return None


def free_heading(s):
    """A loose P containing only a named designation, not a cross-reference in prose."""
    return bool(re.fullmatch(_NAMED, s.strip()))
