"""Disjoint printed page interruptions, in UTF-8 byte offsets."""
import re


DASH = re.compile(rb'(?m)^[ \t]*-[ \t]*[1-9]\d{0,3}[ \t]*-[ \t]*$')
# Slovak page footers: 'Strana 2 z 7', 'Strana 2 zo 7', 'Strana 2/7', with or without the act's code before them
# ('VZN 4/2011 Strana 2 z 7', 'ZD 15/2008 2 z 5', 'ZD 15/2008 2z5', 'ZD č. 6/2024 Strana 2'); a bare 'Strana 2' or
# '2 z 5' only after the code ('strana' alone is also a contracting party).
_SK_CODE = rb'(?:VZN|ZD)[ \t]*(?:\xc4\x8d\.[ \t]*)?\d{1,4}[ \t]*/[ \t]*\d{2,4}(?:[ \t]*,[ \t]*\d{1,4}[ \t]*/[ \t]*\d{2,4})*'
_SK_OF = rb'[ \t]*(?:z|zo|/)[ \t]*\d{1,3}'
SPEC = {
    # Isolated recognition fragments at the end of a page, after a line gap
    # and immediately before the next printed article (not list labels).
    'bi': re.compile(rb'(?m)(?<=\n\n)(?:\| ?[A-Za-z]{1,2}|[A-Z]{2} [1-9]|[a-z]{2})'
                     rb'(?:\n\n[a-z]{1,2})?$(?=\n{2,5}Article \d+\b)'),
    'us': re.compile(rb'\[\[Page \d+ STAT\. \d+\]\]'),
    'sk': re.compile(rb'(?m)^[ \t]*(?:' + _SK_CODE + rb'[ \t]*(?:Strana[ \t]+\d{1,3}(?:' + _SK_OF + rb')?|\d{1,3}'
                     + _SK_OF + rb')|Strana[ \t]+\d{1,3}' + _SK_OF + rb')[ \t]*$'),
    'de': re.compile(rb'(?m)^(?:(?:[ \t]*|[^\n]{0,120}\S[ \t]{5,})Seite [1-9]\d{0,3}|(?:[ \t]*|[^\n]{0,180}\S[ \t]{3,}|'
                     rb'[^\n]{1,90}(?:satzung|ordnung)[^\n]{0,80} )Seite \d+ von \d+)'
                     rb'[ \t]*$(?:\n(?:der )?Gemeinde [^\n.,;:()]{1,48}$)?', re.I),
    'br': re.compile((r'(?m)^(?:(?:(?:Rua|Praça|Pç\.|Av\.) [^\n]{3,200}\n)?'
                      r'CEP[: ]+[^\n]{3,40} CNPJ[^\n]{0,140}\n+)?[ \t]*Página(?:: *\d+| +\d+ *de *\d+)[ \t]*$'
                      r'(?:\n+PREFEITURA MUNICIPAL DE [^\n]{3,90}\n+PODER EXECUTIVO'
                      r'(?:\n+GABINETE DO PREFEITO)?$)?').encode()),
    'fr': re.compile(rb'(?m)^(?:[^\n]{0,120}\S[ \t]{4,}|[ \t]*)Page \d+[ \t]{4,}\d\d/\d\d/\d{4}[ \t]*$'),
    'aw': re.compile(rb'(?m)^[ \t]*Pagina \d+ Afkond[^\n]{2,70}(?:\n[^\n]{0,30})?'
                     rb' \d{4} no *\. ?(?:GT )?\d+[ \t]*$'),
    'id': re.compile(rb'(?m)^[ \t]*(?:Diunduh dari jdih\.[^\n]{1,60}\.go\.id pada [^\n]{5,40}|'
                     rb'www\.jdih\.[\w.]+\.go\.id(?:\s{1,40}/)?|'
                     rb'SK No *\d+ *[A-Z](?:\s{1,160}[^a-z\d\n]{4,40})?|'
                     rb'(?:PRES *IDEN\s{1,100})?REP\w{4,6} INDONES[TI]A)[ \t]*$'
                     rb'(?=\s{1,160}- *\d+ *- *$)'),
}


def spans(country, data, a, b):
    # A bare citation (e.g. 110 STAT. 1632) is part of the text.
    if country in ('id', 'de', 'pl', 'ca', 'efta') and data.find(b'-', a, b) >= 0:
        for m in DASH.finditer(data, a, b):
            yield m.span()
    if country in SPEC:
        end = b + 32 if country == 'bi' else b
        got = []
        for m in SPEC[country].finditer(data, a, end):
            if m.end() <= b:
                got.append(m.span())
                yield m.span()
        if country == 'br':                       # the letterhead printed again on every page (FX1)
            from .brnext import letterhead_spans
            for x, y in letterhead_spans(data, a, b):
                if not any(p < y and x < q for p, q in got):
                    yield x, y
