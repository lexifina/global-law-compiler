"""Additional vetoes only; never infer operative effect from detector acceptance."""
from source import *
from lawlint.detectors import refs as R
YEAR=int(ASOF[:4])
SPENT=re.compile(r'''(?ix)\b(?:
   (?:pour|pendant|dans)\s+(?:(?:un[e]?|la)\s+)?(?:période|durée|délai)\s+(?:de|d[’'])|valab\w*\s+(?:pour|jusqu|pendant)|au\s+plus\s+tard\s+(?:le|avant)|à\s+titre\s+temporaire|
   (?:en|pour|pendant|durant)\s+(?:l[’'](?:exercice|année|année\s+scolaire|année\s+universitaire)|la\s+(?:campagne|saison)|les\s+années)?\s*(?:19|20)\d\d|
   (?:za|v)\s+let[oiau]\s+(?:19|20)\d\d|do\s+konca\s+leta|für\s+das\s+Jahr|für\s+die\s+Jahre|im\s+Jahr\s+\d{4}|für\s+den\s+Zeitraum|geltungsdauer|
   (?:voor|in)\s+(?:het\s+)?(?:jaar|tijdvak)\s+\d{4}|(?:for|in)\s+(?:the\s+)?(?:financial\s+)?years?\s+\d{4}|expires?\s+on|valid\s+until|under\s+år\s+\d{4}|(?:para|en)\s+el\s+(?:ejercicio|año)\s+\d{4})\b''')
AMEND=re.compile(r'''(?ix)\b(?:portant\s+(?:modification|abrogation|adaptation)|modifiant(?:\s+et\s+complétant)?\s+(?:le|la|l[’']\w+|les)|w\s+sprawie\s+ogłoszenia|zmieniając\w*|nowelizując\w*|novelizující|ktorým\s+sa\s+mení|modifica\w*\s+el|tot\s+wijziging\s+van|zur\s+Änderung\s+(?:de\w*|eine\w*)|ändring\s+i|o\s+sprememb\w*)\b''')
ACTION=re.compile(r'''(?ix)\b(?:modifié\w*\s+comme\s+suit|est\s+(?:ajouté\w*|complété\w*|remplacé\w*|inséré\w*|modifié\w*)|sont\s+(?:inséré\w*|remplacé\w*|modifié\w*)|prend\s+la\s+teneur|teneur\s+suivante|nouvelle\s+teneur|est\s+rédigé\w*|lire\s+comme\s+suit|wordt\s+(?:ingevoegd|gewijzigd|vervangen)|otrzymuje\s+brzmienie|erhält\s+folgende\s+Fassung|wird\s+wie\s+folgt|shall\s+be\s+substituted|is\s+amended\s+as\s+follows|queda\s+redactad\w*|se\s+(?:sustituye|modifica|añade)\s+el)\b''')
CONVERT=re.compile(r'''(?ix)\b(?:s[’']entend\w*\s+comme\s+(?:fait\w*|visant)|(?:sont|est)\s+(?:à\s+lire|considéré\w*|réputé\w*)\s+comme|renvois?\s+aux?\s+dispositions?\s+abrogées?|shall\s+be\s+(?:read|construed|understood)\s+as\s+(?:a\s+)?references?|gelten\s+als\s+Verweis\w*|se\s+entenderán?\s+hech\w*|les\s+références?\s+(?:aux?|à)\s+.{1,70}\s+sont\s+remplacées?)\b''')
@lru_cache(24000)
def document(title):
    if R.TEMP_TITLE.search(title) or R._time_bound(title,None,YEAR) or SPENT.search(title) or any(int(m[1])<YEAR for m in R.DATED_ON.finditer(title)):
        return 'unknown','temporary-or-dated-act'
    if R.AMEND.search(title) or AMEND.search(title):return 'unknown','amending-act'
    if R.TREATY.search(title):return 'unknown','treaty'

def supplementary(x,title,t,a,b,meta):
    veto=document(title)
    if veto:return veto
    # Bounded scan even when the publisher indexed the whole act as one block.
    w=t[max(0,a-1400):b+1100];i=min(a,1400);j=i+b-a
    before=w[:i];local=w[max(0,i-350):j+400];raw=w[i:j];start=t[:320]
    s,s0=R._sent2(w,i)
    if R.SAVING.search(s) or R.SAVING_LEAD.search(before[-450:]) or R.SAVING_STRONG.search(local):return 'unknown','potential-saving'
    if CONVERT.search(local):return 'unknown','conversion-in-citing-text'
    if SPENT.search(local) or SPENT.search(start) or R._time_bound(s,raw,YEAR) or any(int(m[1])<YEAR for m in R.UNTIL.finditer(s)):
        return 'unknown','temporary-or-dated-clause'
    if R.IMPL.search(w) or R.IMPL.search(start):return 'unknown','implementation'
    if R._quoted_block(t,a) or R.INSTR.search(before) or ACTION.search(local) or ACTION.search(start) or R.CLAUSE.search(s):return 'unknown','amendment'
    if R.AMENDED_BY.search(before[-300:]) or R.BASED_ON.search(before[-45:]):return 'unknown','amendment-or-description'
    if R.NOTE.search(s) or R._paren_note(w,i,j):return 'unknown','potential-note'
    if any(R.TRANS.search(m) for m in meta):return 'unknown','other-heading'
    if re.search(r'(?i)\b(?:repealing|amending|modifiant|abrogeant|zur änderung|zur aufhebung|tot wijziging|tot intrekking|zmieniając\w*|uchylając\w*|que deroga|por la que se modifica|om ändring|om upphävande|o razveljavitvi|o spremembi)\b',before[max(0,s0,i-400):]):return 'unknown','nested-reference'
