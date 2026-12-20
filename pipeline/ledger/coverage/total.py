"""One total of confirmed errors in law, over every type and every method. Each error counts once: the ledger in work/detect joins repeats.
Since 17 Dec 2026 (errors-fix): this file is the ONE source of the headline. States come from detect/states.py (one meaning each; the legacy
status 'once' is no longer shown as 'one yes'). headline = read one by one (confirmed_copy + confirmed_official + confirmed_adjudicated)
+ confirmed_by_kind (certified kinds) + register_attested. Not counted: one_yes, one_no, one_unsure, split, needs_official_check,
needs_independent_read, register_attested_held, rejected, withdrawn, merged, unread. Writes total.json, total_keys.parquet (the counted keys),
states.parquet (the state of every key that is not a plain unread flag) and total_history.jsonl; v_total, the dashboard and the pages read these.
Nothing is ratcheted: a withdrawn or merged error leaves the total, and added and removed are both written to total_history.jsonl.
A confirmed key that leaves without a withdrawal, merge or re-key record is written to vanished.jsonl and alerts (see removal_check)."""
import duckdb, glob, json, os, shutil, time
import fcntl, sys
sys.path.insert(0, '/data/lint/work/detect')
import states as S
D = '/data/lint/work/waves/coverage/'; L = '/data/lint/work/detect/ledger/all.parquet'
LOG = '/data/lint/logs/total.log'
def log(msg):
    line = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()) + ' ' + msg
    print(line)
    try: open(LOG, 'a').write(line + '\n')
    except OSError: pass
# 17 Dec 00:25Z: never read the ledger while it is being rebuilt (00:10Z counted ~1,300 entries of a half-built ledger, removed again at 00:19Z)
try:
    _lk = open('/data/lint/work/detect/.refresh.lock', 'a'); fcntl.flock(_lk, fcntl.LOCK_SH | fcntl.LOCK_NB)
except OSError: log('skipped: ledger is being rebuilt (refresh lock held)'); sys.exit(0)
if time.time() - os.path.getmtime(L) < 120 and not os.environ.get('AFTER_REFRESH'): log('skipped: ledger changed less than 2 minutes ago'); sys.exit(0)   # AFTER_REFRESH: called by auto-refresh.sh right after a completed refresh
# one consistent copy of the ledger, shared with the errors database (build_errors_db.py), so both always give the same total
SNAP = D + 'ledger_snapshot.parquet'
if not os.path.exists(SNAP) or os.path.getmtime(SNAP) < os.path.getmtime(L): shutil.copy2(L, SNAP + '.tmp'); os.replace(SNAP + '.tmp', SNAP)
L = SNAP
q = duckdb.connect(); q.execute("set threads=2"); q.execute("set memory_limit='4GB'")
K = D + 'total_keys.parquet'
cert = S.build(q, L)   # table states; certified classes with their counts (never a key with a reader no, a rejection or a withdrawal)
try:
    import dedupe   # detect/dedupe.py: the same law held in two collections is merged under one key (registers/merged.jsonl), lowering the total
    if dedupe.run(q, L, log): cert = S.build(q, L)
except Exception as e: log('dedupe failed: ' + str(e)[:300])
q.execute(f"create table n as select key, kind, state, family from states where state in {S.COUNTED} and scope in ('law','tax')")
add = rem = 0
if os.path.exists(K): add = q.execute(f"select count(*) from n where key not in (select key from '{K}')").fetchone()[0]; rem = q.execute(f"select count(*) from '{K}' where key not in (select key from n)").fetchone()[0]
sm = S.summary(q); st = sm['states']
tot = q.execute("select count(*) from n").fetchone()[0]; assert tot == sm['headline'] and tot == q.execute("select count(distinct key) from n").fetchone()[0]
legacy = dict(q.execute(f"select status, count(*) from '{L}' where scope in ('law','tax') group by 1").fetchall())
try: p = json.load(open('/data/lint/work/qa/state.json')); a = p['precision']; fp = dict(rate=round(1 - a['value'], 4), low=round(1 - a['high'], 4), high=round(1 - a['low'], 4), n=a['n'], t=p['updated'], frame=p.get('frame', 'legacy publish-ready faults on kept hosts only (not the whole headline)'))
except Exception: fp = {}
g = lambda *k: sum(st.get(x, 0) for x in k)
cc = {}
try:
    import countries as CC   # detect/countries.py: canonical jurisdiction codes (errors-fix, 17 Dec)
    cc = CC.summary(q, 'n', L)
except Exception as e: cc = dict(problem=str(e)[:200])
_pe = len([1 for l in open(S.REG + 'publication_errors.jsonl') if l.strip()]) if os.path.exists(S.REG + 'publication_errors.jsonl') else 0
_now = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
out = dict(t=_now, ledger=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime(os.path.getmtime(L))),
           headline=tot,   # errors in the law
           official_publication_errors=dict(count=_pe, as_of=_now, definition='slips in the official publication (the official repository\'s online text), not errors in the law; never part of the headline'),
           headline_parts=dict(read_one_by_one=sm['read_one_by_one'], certified_kinds=sm['by_kind_certified'], register_attested=sm['register_attested'],
                               certified_by_proof=sm.get('certified_by_proof', 0),   # proof + fidelity route, its own part
                               read_one_by_one_parts=dict(copies=st.get('confirmed_copy', 0), official_pages=st.get('confirmed_official', 0), adjudicated=st.get('confirmed_adjudicated', 0))),   # headline = read_one_by_one + certified_kinds + register_attested + certified_by_proof; the nested parts sum to read_one_by_one
           confirmation_routes=sm.get('routes', {}),   # counted keys per bulk confirmation route (registers/routes.jsonl), one cohort each for later re-checks
           total=sm['read_one_by_one'],   # legacy name, kept read-only: errors read one by one (copy, official, adjudicated); the headline adds certified kinds and register attestations
           added=add, removed=rem, deeper=sm['deeper'], families=sm['families'],
           official=st.get('confirmed_official', 0), copy=st.get('confirmed_copy', 0), adjudicated=st.get('confirmed_adjudicated', 0),
           one_yes=st.get('one_yes', 0), one_no=st.get('one_no', 0), one_unsure=st.get('one_unsure', 0), split=st.get('split', 0),
           needs_official_check=st.get('needs_official_check', 0), needs_independent_read=st.get('needs_independent_read', 0),
           register_attested_held=st.get('register_attested_held', 0), merged=st.get('merged', 0), property=st.get('property', 0),
           publication_errors=_pe,   # errors in the official publication, own figure, never in the headline
           rejected=g('rejected', 'rejected_adjudicated'), withdrawn=st.get('withdrawn', 0),
           unread=legacy.get('flag', 0) - q.execute("select count(*) from states where status = 'flag'").fetchone()[0],
           once=legacy.get('once', 0), unsettled=legacy.get('unsettled', 0),   # legacy aliases, read-only: 'once' = one_yes + one_no + one_unsure + a few held, NOT one yes
           states=st, state_meaning=S.STATES, countries=cc, false_positives=fp,
           by_kind=q.execute("select kind, count(*) from n group by 1 order by 2 desc").fetchall(), certified=dict(classes=cert, total=sm['by_kind_certified']))
q.execute(f"copy (select * from states) to '{D}states.parquet.tmp' (format parquet)"); os.replace(D + 'states.parquet.tmp', D + 'states.parquet')
try:
    import removal_check   # detect/removal_check.py: every key that enters or leaves the count is registered with a reason; a confirmed key
    out['vanished'] = removal_check.run(q, L, K, out['t'], log)   # that leaves without a withdrawal, merge or re-key record alerts (errors-fix, 17 Dec)
except Exception as e: log('removal check failed: ' + str(e)[:300]); out['vanished'] = dict(problem=str(e)[:200])
if add or rem or not os.path.exists(K):
    q.execute(f"copy n to '{K}.tmp' (format parquet)")
    if os.path.exists(K): shutil.copy2(K, D + 'keys_hist/total_keys.' + out['t'].replace(':', '') + '.parquet')
    os.replace(K + '.tmp', K)
    for x in sorted(glob.glob(D + 'keys_hist/*.parquet')):   # keep 7 days (was the last 24 files, about 12 hours)
        if time.time() - os.path.getmtime(x) > 7 * 86400: os.remove(x)
    open(D + 'total_history.jsonl', 'a').write(json.dumps({k: out[k] for k in ('t', 'headline', 'total', 'added', 'removed', 'deeper')} | {'certified': sm['by_kind_certified'], 'attested': sm['register_attested'], 'fp': fp.get('rate'), 'official_publication_errors': _pe}) + '\n')
try:
    import pipeline_check   # detect/pipeline_check.py: inbox files no loader takes, refresh duration vs timeout (errors-fix, 17 Dec)
    out['pipeline'] = pipeline_check.run(log)
except Exception as e: out['pipeline'] = dict(problem=str(e)[:200])
json.dump(out, open(D + 'total.json.tmp', 'w')); os.replace(D + 'total.json.tmp', D + 'total.json')
log(f"headline {tot} (read one by one {sm['read_one_by_one']}, certified {sm['by_kind_certified']}, attested {sm['register_attested']}), added {add}, removed {rem}, deeper {sm['deeper']}")
