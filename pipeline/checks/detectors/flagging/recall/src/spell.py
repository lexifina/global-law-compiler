"""F1 recall detector `rare-variant` (misspelt word): a lower-case word that is (almost) never used in the country's
held law while a word one letter away is used thousands of times.  Lexicon: out/lex_<unit>.tsv (correction notices
excluded).  Distance-1 neighbours through a delete index (substitution, insertion, deletion, adjacent swap).
API: Spell(unit, low, high, ratio).scan(text) -> [(start, end, score, sub, why)]
CLI: spell.py pairs <unit> [low high ratio]   official corrections of kind 'misspelt word': train/test recall,
                                              false flags on the corrected words
     spell.py run <unit> <procs> [low high ratio]  whole held law -> out/flags_rare_variant_<unit>.jsonl"""
import sys, os, re, json, collections as C, unicodedata, hashlib
O = '/data/lint/work/flagging/recall/out/'
VERSION = '0.4'
NOISE = float(os.environ.get('F1_NOISE', '0.012'))
FOREIGN = re.compile(r'(?i)\b(?:the|of|and|shall|which|with|les|des|du|et|est|une|qui|dans|sur|pour|della|delle|degli|il|che|per|non|sono|der|die|und|das|ist|von|el|los|las|del|y|nei|tutti|di|ed|lo|gli)\b')
WEB = re.compile(r'@|www\.|https?:|\.(?:pt|com|org|gov)\b')
ENDS = ('aram', 'eram', 'iram', 'arão', 'erão', 'irão', 'asse', 'esse', 'isse', 'ando', 'endo', 'indo', 'ará', 'erá', 'irá', 'ara', 'era', 'ira', 'ou', 'eu', 'iu', 'ado', 'ido', 'ada', 'ida', 'ados', 'idos', 'adas', 'idas', 'amos', 'emos', 'imos')
W = re.compile(r'(?<![\w\-/.\[\]])([^\W\d_]{4,40})(?![\w\-/\[\]])', re.U)
HYPH = re.compile(r'\w-\s+$')
def fold(s): return ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
def dels(w): return {w[:i] + w[i + 1:] for i in range(len(w))}
class Spell:
    def __init__(self, unit, low=2, high=300, ratio=200, minlen=5):
        self.low, self.high, self.ratio, self.minlen = low, high, ratio, minlen
        self.n = {}; self.acts = {}
        for l in open(O + f'lex_{unit}.tsv'):
            w, n, a = l.rstrip('\n').split('\t'); self.n[w] = int(n); self.acts[w] = int(a)
        self.idx = C.defaultdict(list)
        for w, n in self.n.items():
            if n >= high and len(w) >= minlen - 1:
                for d in dels(w): self.idx[d].append(w)
    def cands(self, w):
        out = set()
        for v in self.idx.get(w, ()): out.add(v)                      # w lacks a letter of v
        for d in dels(w):
            if self.n.get(d, 0) >= self.high: out.add(d)              # w has an extra letter
            for v in self.idx.get(d, ()):                              # one letter replaced, or two swapped
                if len(v) == len(w): out.add(v)
        out.discard(w)
        return out
    def check(self, w):
        lw = w.lower()
        if len(lw) < self.minlen: return None
        c = self.n.get(lw, 0)
        if c > self.low: return None
        best = None
        for v in self.cands(lw):
            nv = self.n[v]
            if nv < self.high or nv < self.ratio * max(c, 1): continue
            if fold(v) == fold(lw) and len(v) == len(lw): sub = 'accent'
            else: sub = 'letters'
            if best is None or nv > best[1]: best = (v, nv, sub)
        if not best: return None
        v, nv, sub = best
        # the word and its neighbour differ only by a plural/feminine/verb ending: both may be right
        if len(v) != len(lw) and (v.startswith(lw) or lw.startswith(v)) and abs(len(v) - len(lw)) == 1 and (v[-1] in 'sar' or lw[-1] in 'sar'): return None
        return v, nv, c, sub
    def inflected(self, lw):
        for e in ENDS:
            if lw.endswith(e) and len(lw) - len(e) >= 3:
                st = lw[:-len(e)]
                if max(self.n.get(st + 'ar', 0), self.n.get(st + 'er', 0), self.n.get(st + 'ir', 0), self.n.get(st + 'ação', 0)) >= 20: return True
        return False
    def noisy(self, text):
        ws = [w.lower() for w in W.findall(text) if w.islower()]
        if len(ws) < 30: return False
        rare = sum(1 for w in ws if self.n.get(w, 0) <= 2)
        return rare / len(ws) > NOISE
    def scan(self, text):
        out = []
        if not any(self.n.get(w.lower(), 0) <= self.low and len(w) >= self.minlen and w.islower() for w in W.findall(text)): return out
        if self.noisy(text): return out
        for m in W.finditer(text):
            w = m[1]
            if len(w) < self.minlen or self.n.get(w.lower(), 0) > self.low or not w.islower(): continue
            win = text[max(0, m.start() - 70):m.end() + 70]
            if len(FOREIGN.findall(win)) >= 2 or WEB.search(win): continue
            if self.inflected(w.lower()) or HYPH.search(text[max(0, m.start() - 6):m.start()]): continue
            r = self.check(w)
            if r:
                v, nv, c, sub = r
                out.append((m.start(1), m.end(1), 90 if c <= 1 else 80, sub, f'"{w}" occurs {c}x in held law, "{v}" {nv}x'))
        return out
def pid_split(pid): return 'test' if int(hashlib.sha256(str(pid).encode()).hexdigest(), 16) % 3 == 0 else 'train'
def diffword(x, y):
    import difflib
    tx, ty = W.findall(x), W.findall(y)
    ops = [o for o in difflib.SequenceMatcher(None, tx, ty, autojunk=False).get_opcodes() if o[0] != 'equal']
    return [t for o in ops for t in tx[o[1]:o[2]]], [t for o in ops for t in ty[o[3]:o[4]]]
if __name__ == '__main__':
    mode, unit = sys.argv[1], sys.argv[2]
    if mode == 'pairs':
        args = [float(a) for a in sys.argv[3:6]] if len(sys.argv) > 5 else []
        S = Spell(unit, *[int(a) for a in args]) if args else Spell(unit)
        res = C.defaultdict(C.Counter); ex = C.defaultdict(list); yw = C.Counter()
        for l in open(O + 'located_pt.jsonl'):
            r = json.loads(l)
            if r['kind'] != 'misspelt word' and not (r['kind'] == 'wrong name' and r['sub'] == 'name misspelt'): continue
            sp = pid_split(r['pid']); dx, dy = diffword(r['x'], r['y'])
            lowx = [w for w in dx if w.islower()]
            if not lowx: res[sp]['changed word not lower-case (name, heading)'] += 1; continue
            res[sp]['pairs (lower-case changed word)'] += 1
            fx = S.scan(r['x']); fy = S.scan(r['y'])
            hit = [f for f in fx if r['x'][f[0]:f[1]] in dx]
            if hit: res[sp]['caught: changed word flagged'] += 1
            if hit and any(f[4].split('"')[3] == w.lower() for f in hit for w in dy): res[sp]['caught with the official replacement as suggestion'] += 1
            fyy = [f for f in fy if r['y'][f[0]:f[1]] in dy]
            if fyy: res[sp]['false: corrected word flagged in Y'] += 1
            yw[sp] += len(W.findall(r['y'])); res[sp]['flags anywhere in Y'] += len(fy)
            key = 'caught' if hit else 'missed'
            if len(ex[sp, key]) < 8: ex[sp, key].append(dict(x=dx[:3], y=dy[:3], n_x=[S.n.get(w.lower(), 0) for w in dx[:3]], why=hit[0][4] if hit else ''))
        out = dict(params=dict(low=S.low, high=S.high, ratio=S.ratio), results={k: dict(v) for k, v in res.items()}, words_in_Y=dict(yw), examples={f'{a}|{b}': v for (a, b), v in ex.items()})
        json.dump(out, open(O + f'spell_pairs_{unit}.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(out['results']))
def run_work(a):
    unit, k, n = a
    import duckdb; os.nice(12)
    S = Spell(unit)
    c = duckdb.connect(config={'threads': 1, 'memory_limit': '3GB'})
    cur = c.execute(f"""select p.prov_id, p.act_id, p.text from read_parquet('/data/lint/index/{unit}/provisions.parquet') p
        join read_parquet('/data/lint/index/{unit}/quality.parquet') q using (prov_id)
        where q.quality <> 'unread' and hash(p.prov_id) % {n} = {k} and not regexp_matches(p.act_id, 'rectifica|retifica|errat|corrig')
          and not regexp_matches(p.text, '(?i)onde se l[êe]|deve ler-se')""")
    out = []
    while True:
        rows = cur.fetchmany(3000)
        if not rows: break
        for prov, act, t in rows:
            for s, e, score, sub, why in S.scan(t or ''):
                out.append(dict(prov=prov, act=act, start=s, end=e, words=t[s:e], score=score, sub=sub, why=why,
                                context=t[max(0, s - 150):e + 150]))
    with open(f'/data/lint/work/flagging/recall/pool/parts/rv_{unit}_{k:02d}.json', 'w') as fh: json.dump(out, fh, ensure_ascii=False)
    return len(out)
if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import Pool
    import duckdb
    unit, procs = sys.argv[2], int(sys.argv[3])
    NT = 24; os.makedirs('/data/lint/work/flagging/recall/pool/parts', exist_ok=True)
    todo = [(unit, k, NT) for k in range(NT) if not os.path.exists(f'/data/lint/work/flagging/recall/pool/parts/rv_{unit}_{k:02d}.json')]
    with Pool(procs) as p:
        for r in p.imap_unordered(run_work, todo): print('part rows', r, flush=True)
    res = [json.load(open(f'/data/lint/work/flagging/recall/pool/parts/rv_{unit}_{k:02d}.json')) for k in range(NT)]
    c = duckdb.connect(config={'threads': 2, 'memory_limit': '2GB'})
    meta = {a: (u, 'primary' if pr else 'secondary', y) for a, u, pr, y in c.execute(f"select act_id, official_url, \"primary\", year from read_parquet('/data/lint/index/{unit}/acts.parquet')").fetchall()}
    n = 0
    with open(f'/data/lint/work/flagging/recall/pool/rare_variant_{unit}.jsonl', 'w') as fh:
        for rows in res:
            for r in rows:
                u, lvl, y = meta.get(r['act'], (None, 'secondary', None))
                key = 'f1rv:' + hashlib.sha256(f"{r['prov']}|{r['start']}|{r['end']}|{r['words']}".encode()).hexdigest()[:32]
                fh.write(json.dumps(dict(key=key, cc=unit, level=lvl, lang='pt', act=r['act'], prov=r['prov'], part='national', unit=unit,
                    kind='Wording', words=r['words'], url=u, why='Misspelt word? ' + r['why'], first=None, checked=[], found_by=['script'],
                    status='flag', scope='law', observations=1.0, ambiguous=False, detector='rare-variant', version=VERSION, also=[], proved_by=[],
                    start=r['start'], end=r['end'], score=r['score'], sub=r['sub'], act_year=y, context=r['context']), ensure_ascii=False) + '\n'); n += 1
    print(unit, 'flags', n)
