"""Source-first, narrowly scoped standalone French caption leads for review.

Offsets in the supplied UTF-8 projection, not text after whitespace folding.
A nearby larger reasoning span does not by itself evidence a heading.
"""
import re


_CAPTION = re.compile(
    r'(?:(?:[ÉE]nonc[ée]|Examen) (?:du (?:moyen|grief)|des (?:moyens|griefs))'
    r'|Sur le (?:moyen unique|(?:premier|deuxième|second|troisième|quatrième|'
    r'cinquième|sixième|septième|huitième|neuvième|dixième) moyen)'
    r'|R[ée]ponse de la Cour|Portée et conséquences de la cassation)', re.I)
_BLANK = re.compile(rb'(?:\r?\n){2,}')
_NUMBER = re.compile(rb'[0-9]+\. ')


def french_captions(data):
    """Yield byte start, end and whether numbered prose follows immediately."""
    start = 0
    for separator in _BLANK.finditer(data):
        stop = separator.start()
        if stop - start <= 80 and _CAPTION.fullmatch(data[start:stop].decode('utf-8')):
            yield start, stop, bool(_NUMBER.match(data, separator.end()))
        start = separator.end()


def missing_captions(data, heading_intervals):
    """Compare standalone source blocks to explicit heading intervals only."""
    emitted = set(heading_intervals)
    for item in french_captions(data):
        if item[:2] not in emitted:
            yield item
