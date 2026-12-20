"""Extra location and effect checks across explicit and inline editorial material."""
import re
DIR=re.compile(r'(?i)(?:^|/)(annex|anex|allegat|schedule|preamb|liite|bijlag|anlage|za[lł]|pr[ií]loh|prilog|lisa|not[ae])')
SK_NOTE=re.compile(r'''(?im)(?:\b(?:poznámk\w*|odkaz\w*|príloh\w*|zoznam|znení|ktorým sa|prechodn\w*|mení|dopĺňa|znie|vypúšť\w*|znejú|nahrádz\w*|zrušuje)\b|^\s*„|^\s*\d+[a-z]?\))''')
IT_NOTE=re.compile(r'''(?im)(?:\b(?:note?\s+(?:all?[’' ]|a[gli]{1,3}\b|di |della |dell.art)|nota\s+(?:al|a|di)\b|aggiornamento|omissis|testo\s+(?:vigente|dell.art)|note?:|riferimenti\s+normativi|note\s*$|avvertenza\b)|^\s*-{4,})''')
IT_DESCRIPTION=re.compile(r'''(?ix)\b(?:in\s+attuazione|attuazione\s+dell\w*|recepimento|recepit\w*|come\s+modificat\w+|visti?|vist[ae]|considerat[oa]|tenuto\s+conto|ritenut[ao]|abrogat[ao]|sostituit\w+|rimpiazzat[ao]|aggiunt[oa]|inserit[oa]|(modifiche|modificazioni)\s+(?:del|al|all)|recante|detta\s+norme|all[’']articolo.{1,55}\b(?:del\s+decreto|della\s+legge)|[ea]ntecedent\w*|fino\s+(?:a|al|alla|all))\b''')
PT_DESCRIPTION=re.compile(r'''(?ix)\b(?:transpõe|transposiç\w+|transpor|redação\s+(?:do|dada|da)|alterad[oa]\w*\s+pel[oa]|revoga\w*|continuam|antes\s+d[ao]|em\s+vigor\s+(?:em|na)|substituíd\w*|foi\s+(?:publicad\w*|estabelecid\w*)|que\s+altera)\b''')
MT_LIST=re.compile(r'''(?im)^(?:\s*\d+[.)]\s*)?(?:schedule\b|(?:\s*(?:council|commission|european parliament and council)\s+)?(?:directive|regulation)\s+(?:\(\w+\)\s*)?(?:no\.?\s*)?\d+/)''')
DESCR=re.compile(r'''(?ix)\b(?:as\s+amended\s+by|alterad[oa]s?\s+pel[oa]|modificad[oa]s?\s+por|wie\s+geändert|modifi(?:é|ée)s?\s+par|modifiant|como\s+alterad\w*|come\s+sostituit\w*|gewijzigd\s+bij|muutmise\s+kohta|as\s+it\s+had\s+effect|having\s+regard\s+to|mille\w*\s+muudetakse)\b''')
RANGE=re.compile(r'\b(?:19|20)\d\d\s*[-–]\s*(?:19|20)\d\d\b')

def location(x,file,t,a,b):
    lang=x['lang'];m=DIR.search(file)
    if m:
        z=m[1].lower()
        return ('unknown' if z.startswith('not') else 'recital' if z=='preamb' else 'annex'),'location-file'
    pre=t[max(0,a-480):a];post=t[b:b+380];near=' '.join((pre+' '+post).split());intro=' '.join(t[:350].split())
    if lang=='sk' and (SK_NOTE.search(t,0,b+650) or re.search(r'(?i)\bú\.\s*v\.',near)):return 'unknown','amendment-or-note'
    if lang=='it':
        if IT_NOTE.search(t,0,b) or IT_NOTE.search(t[b:b+120]):return 'unknown','publication-note'
        if IT_DESCRIPTION.search(near) or IT_DESCRIPTION.search(intro):return 'unknown','amendment-or-description'
    if lang=='pt' and (PT_DESCRIPTION.search(near) or PT_DESCRIPTION.search(intro)):return 'unknown','amendment-or-description'
    if lang=='en' and MT_LIST.search(t[t.rfind('\n',0,a)+1:b+60]):return 'unknown','potential-list'
    if lang in ('et','fi') and re.search(r'(?im)^\s*(?:[¹²³\d]+\s+|\*+|\[\^?\d+\])(?:[a-z]\)\s*)?(?:Nõukogu|Euroopa|Komisjoni|EL\b|Direktii\w*|Määrus\w*)\b',t[max(0,a-220):b]):return 'unknown','potential-list'
    if DESCR.search(' '.join(pre[-240:].split())):return 'unknown','embedded-amendment'
    if RANGE.search(near):return 'unknown','year-range'
