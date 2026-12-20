"""F1 recall detector `context-swap` (real-word error): a correctly spelt word that never stands next to either of its
neighbours anywhere else in the country's held law, while a word one letter away stands next to BOTH neighbours
often ("prazo de quadro anos" -> "quatro": "de quadro" and "quadro anos" unseen, "de quatro" and "quatro anos"
common).  Counts: out/lex_<unit>.tsv and out/bigram_<unit>.parquet (correction notices excluded).
API: Ctx(unit, t).scan(text) / scan_many({prov: text}) -> [(start, end, score, sub, why)]
CLI: ctxword.py sample <unit> <n_prov> <n_show> [t]   reading sample of flags on random held provisions"""
import sys, os, re, json, collections as C, unicodedata
O = '/data/lint/work/flagging/recall/out/'
VERSION = '0.3'
ONE_SIDE = os.environ.get('F1_CTX_ONE') == '1'; RATIO = float(os.environ.get('F1_CTX_RATIO', '50'))
L = re.compile(r'[^\W\d_]+', re.U)
STOP = set('de da do das dos em no na nos nas a o as os e ou que se por para com ao aos à às um uma uns umas é'.split())
def dels(w): return {w[:i] + w[i + 1:] for i in range(len(w))}
class Ctx:
    def __init__(self, unit, t=10, fmin=30):
        import duckdb
        self.t, self.fmin = int(t), fmin
        self.n = {}
        for l in open(O + f'lex_{unit}.tsv'):
            w, n, a = l.rstrip('\n').split('\t'); self.n[w] = int(n)
        c = duckdb.connect(config={'threads': 2, 'memory_limit': '6GB'})
        self.B = {}
        cur = c.execute(f"select a, b, n from read_parquet('{O}bigram_{unit}/part_*.parquet')")
        while True:
            rows = cur.fetchmany(200000)
            if not rows: break
            for a, b, n in rows: self.B[a + ' ' + b] = n
        self.idx = C.defaultdict(list)
        for w, n in self.n.items():
            if n >= fmin and len(w) >= 3:
                for d in dels(w): self.idx[d].append(w)
    def b(self, a, c): return self.B.get(a + ' ' + c, 0)
    def neigh(self, w):
        out = set(self.idx.get(w, ()))
        for d in dels(w):
            if self.n.get(d, 0) >= self.fmin and len(d) >= 3: out.add(d)
            for v in self.idx.get(d, ()):
                if len(v) == len(w): out.add(v)
        out.discard(w); return out
    def scan(self, text):
        toks = [(m.start(), m.end(), m[0]) for m in L.finditer(text)]
        out = []
        for i in range(1, len(toks) - 1):
            s, e, w0 = toks[i]
            if not w0.islower() or len(w0) < 3: continue
            w = w0; p = toks[i - 1][2].lower(); q = toks[i + 1][2].lower()
            # neighbours must be in the same phrase (no line break or sentence stop between)
            if re.search(r'[.;:\n]', text[toks[i - 1][1]:s]) or re.search(r'[.;:\n]', text[e:toks[i + 1][0]]): continue
            if self.n.get(w, 0) < 3: continue           # non-words belong to rare-variant
            bw1, bw2 = self.b(p, w), self.b(w, q)
            if ONE_SIDE:
                if bw1 >= 2 and bw2 >= 2: continue
            elif bw1 >= 2 or bw2 >= 2: continue
            nw = self.n.get(w, 1); pw = (bw1 + 0.5) * (bw2 + 0.5) / nw
            best = None
            for v in self.neigh(w):
                a, c = self.b(p, v), self.b(v, q)
                if a >= self.t and c >= self.t and (best is None or min(a, c) > best[1]):
                    if ONE_SIDE and (a * c / self.n[v]) < RATIO * pw: continue
                    best = (v, min(a, c), a, c)
            if not best: continue
            v, sc, a, c = best
            if v in STOP and w in STOP: continue
            sub = 'word form' if (v.startswith(w) or w.startswith(v)) and abs(len(v) - len(w)) <= 2 else 'real word'
            sub += '; both sides unseen' if (bw1 < 2 and bw2 < 2) else '; one side unseen'
            out.append((s, e, (85 if sc >= 50 else 75) + (5 if (bw1 < 2 and bw2 < 2) else -10), sub, f'"{p} {w} {q}": "{p} {w}" {bw1}x, "{w} {q}" {bw2}x in held law; "{p} {v}" {a}x and "{v} {q}" {c}x'))
        return out
    def scan_many(self, texts): return {k: self.scan(t) for k, t in texts.items()}
if __name__ == '__main__':
    if sys.argv[1] == 'sample':
        import duckdb, random
        unit, nprov, nshow = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        X = Ctx(unit, *(sys.argv[5:6]))
        c = duckdb.connect(config={'threads': 3, 'memory_limit': '4GB'})
        rows = c.execute(f"""select p.prov_id, p.text from read_parquet('/data/lint/index/{unit}/provisions.parquet') p
          join read_parquet('/data/lint/index/{unit}/quality.parquet') q using (prov_id)
          where q.quality='ok' and not regexp_matches(p.act_id, 'rectifica|retifica') and hash(p.prov_id || 'f1') % 1000 < {max(1, nprov * 1000 // 1036530)}""").fetchall()
        fl = []; words = 0
        for prov, t in rows:
            t = t or ''; words += len(t.split())
            for s, e, sc, sub, why in X.scan(t): fl.append(dict(prov=prov, words=t[s:e], why=why, ctx=t[max(0, s - 80):e + 60].replace('\n', ' ')))
        random.seed(23); random.shuffle(fl)
        with open(O + f'sample_ctx_{unit}.jsonl', 'w') as fh:
            for f in fl[:nshow]: fh.write(json.dumps(f, ensure_ascii=False) + '\n')
        print(json.dumps(dict(provisions=len(rows), words=words, flags=len(fl), per_million_words=round(1e6 * len(fl) / max(words, 1), 1))))
def run_work(a):
    unit, k, n, t = a
    import duckdb, hashlib; os.nice(12)
    X = Ctx(unit, t)
    c = duckdb.connect(config={'threads': 1, 'memory_limit': '2GB'})
    cur = c.execute(f"""select p.prov_id, p.act_id, p.text from read_parquet('/data/lint/index/{unit}/provisions.parquet') p
        join read_parquet('/data/lint/index/{unit}/quality.parquet') q using (prov_id)
        where q.quality <> 'unread' and hash(p.prov_id) % {n} = {k} and not regexp_matches(p.act_id, 'rectifica|retifica|errat|corrig')
          and not regexp_matches(p.text, '(?i)onde se l[êe]|deve ler-se')""")
    out = []
    while True:
        rows = cur.fetchmany(3000)
        if not rows: break
        for prov, act, txt in rows:
            for s, e, score, sub, why in X.scan(txt or ''):
                out.append(dict(prov=prov, act=act, start=s, end=e, words=txt[s:e], score=score, sub=sub, why=why, context=txt[max(0, s - 150):e + 150]))
    with open(f'/data/lint/work/flagging/recall/pool/parts/cs_{unit}_{k:02d}.json', 'w') as fh: json.dump(out, fh, ensure_ascii=False)
    return len(out)
if __name__ == '__main__' and sys.argv[1] == 'run':
    from multiprocessing import Pool
    import duckdb, hashlib
    unit, procs, t = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 10
    NT = 24; os.makedirs('/data/lint/work/flagging/recall/pool/parts', exist_ok=True)
    todo = [(unit, k, NT, t) for k in range(NT) if not os.path.exists(f'/data/lint/work/flagging/recall/pool/parts/cs_{unit}_{k:02d}.json')]
    with Pool(procs) as p:
        for r in p.imap_unordered(run_work, todo): print('part rows', r, flush=True)
    res = [json.load(open(f'/data/lint/work/flagging/recall/pool/parts/cs_{unit}_{k:02d}.json')) for k in range(NT)]
    c = duckdb.connect(config={'threads': 2, 'memory_limit': '2GB'})
    meta = {a: (u, 'primary' if pr else 'secondary', y) for a, u, pr, y in c.execute(f"select act_id, official_url, \"primary\", year from read_parquet('/data/lint/index/{unit}/acts.parquet')").fetchall()}
    n = 0
    with open(f'/data/lint/work/flagging/recall/pool/context_swap_{unit}.jsonl', 'w') as fh:
        for rows in res:
            for r in rows:
                u, lvl, y = meta.get(r['act'], (None, 'secondary', None))
                key = 'f1cs:' + hashlib.sha256(f"{r['prov']}|{r['start']}|{r['end']}|{r['words']}".encode()).hexdigest()[:32]
                fh.write(json.dumps(dict(key=key, cc=unit, level=lvl, lang='pt', act=r['act'], prov=r['prov'], part='national', unit=unit,
                    kind='Wording', words=r['words'], url=u, why='Wrong word? ' + r['why'], first=None, checked=[], found_by=['script'],
                    status='flag', scope='law', observations=1.0, ambiguous=False, detector='context-swap', version=VERSION, also=[], proved_by=[],
                    start=r['start'], end=r['end'], score=r['score'], sub=r['sub'], act_year=y, context=r['context']), ensure_ascii=False) + '\n'); n += 1
    print(unit, 'flags', n)
