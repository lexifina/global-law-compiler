"""Four readings that went wrong once, looked for in every recorded question that quotes places in a held text.

    python tools/check_question_readings.py CORPORA [CORPORA ...] [--all]

1. Not one scale: two figures were put on one axis though the text gives them different units (days and per cent).
2. Around the end of a scale: "from 23:00 to 7:00", "from November to March", "from Saturday to Monday": the lower end is the larger figure
   and the range is not empty.
3. Not counterparts: two languages of one provision were compared, but the two places name the same figures in another order, or different things.
4. Not the place: the figures of the question do not stand where it says they stand, so the named source is wrong. A row with `changed`
   must find the printed figure there, not the one asked. Cross-references may be written as a word ("eerste lid"); those are not judged.
CORPORA are folders that hold the law repositories named in `source`. Nothing is decided here: every hit is printed with its words and has to be
read. `--all` prints the rows without a hit too. Exit 1 on an empty range that is not marked, and on a figure that is not at its place.
"""
import collections, glob, json, os, re, sys
from pathlib import Path

ROWS = Path(__file__).resolve().parents[1] / 'proofs' / 'z3' / 'questions'
UNITS = {  # stems, in the languages of the held texts that have such rows
 'time of day': r'heures?\b|\bh\b|horas\b|o.?clock|a\.?m\b|p\.?m\b|godzin|\bUhr\b|\d[:.]\d\d\b|noon|midnight|minuit|medianoche',
 'time': r'days?\b|jours?|d[ií]as?\b|dni\b|dan[ai]?\b|months?\b|mois\b|mes(?:es)?\b|years?\b|ans?\b|ann[ée]es?|a[ñn]os?\b|anos?\b|weeks?|semaines?|semanas?|Tage?n?\b|Monate?n?|Jahre?n?|hours?\b|minutes?|gün|ay\b|yıl|dien|mēneš|gad|godin|mjesec|lat\b|miesi|månad|dag\b|dage\b|år\b|vuo|kuukau|päiv',
 'money': r'\$|£|€|euros?\b|dollars?|francs?|pesos?|rupees?|Rs\b|shillings?|penalty units?|lek\b|leva|lei\b|zł|kr\b|UTM|UIT|salarios?|lempiras?|dirhams?|kuna|naira|kwacha|ariary',
 'share': r'%|per ?cent|pour cent|por ciento|por cento|Prozent|prosent|percent|procent|yüzde|проц',
 'length': r'\bkm\b|kilomet|\bm\b|met(?:er|re)s?\b|m[eè]tres?|metros?|\bcm\b|\bmm\b|feet|miles?|inch',
 'area': r'm2|m²|hectares?|\bha\b|acres?|square', 'weight': r'\bkg\b|kilogram|tonn?es?|tons?\b|gram',
 'people': r'persons?|personnes?|personas|members?|membres?|miembros|employees|workers|trabajadores|travailleurs|inhabitants|habitants|habitantes|voters|population|prebivalc|residents',
 'temperature': r'°|degr', 'speed': r'km/h|kph|mph|knots'}
UNITS = {k: re.compile(v, re.I) for k, v in UNITS.items()}
WRAP = re.compile(r'night|nuit|noche|noite|nacht|noc\b|noapte|\bmidnight|minuit|medianoche|heures|horas|\bhours of\b|a\.m|p\.m|\b\d{1,2}[:.h]\d\d\b|\bUhr\b|o.clock|'
                  r'janvier|février|d[ée]cembre|novembre|january|february|november|december|enero|noviembre|diciembre|saturday|sunday|monday|dimanche|lundi|samedi|°|degré|bearing', re.I)
PLACES = re.compile(r'(?:[Aa]t characters?|near|at character) (\d+)(?::(\d+)| against character (\d+)|,)')


def path(roots, f):
    return next((p for b in roots if os.path.exists(p := os.path.join(b, f))), None)


def ends(rule): return [(a, b) for k in ('rows', 'a', 'b') for a, b in (rule.get(k) or []) if isinstance(a, int)]


def figures(s): return {int(x) for x in re.findall(r'\d+', re.sub(r'(?<=\d)[ .,\u00a0\u202f](?=\d{3}(?!\d))', '', s))}


def units(s): return {k for k, v in UNITS.items() if v.search(s)}


def main():
    roots = [a for a in sys.argv[1:] if not a.startswith('-')]; count = collections.Counter(); bad = 0
    for f in sorted(glob.glob(str(ROWS / '**' / '*.jsonl'), recursive=True)):
        for r in map(json.loads, open(f, encoding='utf-8')):
            hits = []; words = ''; role = r['role']; q = r.get('input'); q = q if isinstance(q, dict) else {}
            rule = q.get('rules') or {}; two = rule.get('rows') if q.get('template') == 'impossible' else None
            turned = bool(two and all(isinstance(x, list) for x in two) and max(a for a, _ in two) > min(b for _, b in two))
            m = PLACES.search(r['question']); src = r.get('source') or []
            if m and src and (p := path(roots, src[0]['file'])):
                t = open(p, 'rb').read()[src[0]['start']:src[0]['end']].decode('utf-8', 'replace'); i = int(m[1])
                if m[3]:
                    t2 = t
                    if len(src) > 1 and (p2 := path(roots, src[1]['file'])): t2 = open(p2, 'rb').read()[src[1]['start']:src[1]['end']].decode('utf-8', 'replace')
                    A, B = t[max(0, i - 12):i + 40], t2[max(0, int(m[3]) - 12):int(m[3]) + 40]; words = A + ' <> ' + B
                else:
                    j = int(m[2] or i + 16); words = t[max(0, i - 30):j + 30]; mid = (i + j) // 2; A, B = t[max(0, i - 12):mid], t[mid:j + 30]
                ua, ub = units(A), units(B)
                if ua and ub and not ua & ub: hits.append(f'scale {sorted(ua)} / {sorted(ub)}')
                if WRAP.search(words) and not m[3]: hits.append('clock or calendar')
                c = r.get('changed'); one = re.match(r'At character \d+, \w+ \S+ cites (\d+)|.*one instrument; A local day', r['question'])
                if one:
                    want = int(c['printed'] if c else one[1] or rule['a'][0][0]); here = figures((t[i:i + 16] if ' lid' not in t[i:i + 14] else '') if one[1] else t[i:j])
                    if here and want not in here: hits.append('not the place'); bad += 1
                n = re.search(r'at least (\d+) and at most (\d+)|Accept exactly (\d+) and (\d+)', r['question'])
                if n and m[3]:
                    x, y = int(c['printed'] if c else n[3]), int(n[4]); near = t[i:i + 14]; far = t2[int(m[3]):int(m[3]) + 14]
                    if x not in figures(near) or y not in figures(far): hits.append('not the place'); bad += 1
                    if x != y and len(src) > 1 and role != 'withdrawn':
                        a, b = figures(t[max(0, i - 55):i + 55]), figures(t2[max(0, int(m[3]) - 55):int(m[3]) + 55]); hits.append('counterparts, read both' + (': same figures in another order' if x in b and y in a else ''))
                elif n:
                    x, y = int(n[1]), int(n[2]); here = figures(t[max(0, i - 1):j + 1])
                    if y not in here or (x not in here and x < y): hits.append('not the place'); bad += 1
                    if x > y and x in here and role != 'withdrawn': hits.append('both ends of the empty range stand in the text'); bad += 1
                count['places read in the held text'] += 1
            elif m: count['places given, no held text named'] += 1
            else: count['no place in a text'] += 1
            if turned and 'Literal joint' in r['question']:
                if role not in ('planted change', 'withdrawn'): hits.append('empty range'); bad += 1
                else: count['empty range, marked planted or withdrawn'] += 1
            for h in hits: count[h.split(' [')[0], role] += 1
            if hits or '--all' in sys.argv: print(r['proof_id'], role[:12], '; '.join(hits), '|', json.dumps(q.get('rules', {}).get('rows') or q.get('rules', {}))[:70], '|', re.sub(r'\s+', ' ', words))
    for k, v in count.items(): print(v, k if isinstance(k, str) else ', '.join(k))
    sys.exit(bool(bad))


if __name__ == '__main__': main()
