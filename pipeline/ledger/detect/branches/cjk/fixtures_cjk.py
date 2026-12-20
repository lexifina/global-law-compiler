"""DET2 18 Dec 2026: planted-error fixtures for the 'cjk' release (Chinese, Japanese, Korean) with negative controls.
Runs the real runner (bin/detect --tree, gate prefilter included) for releases 'current' and 'cjk' and checks:
  1. every planted error is found by 'cjk' with the planted kind, mark offset and rule, and by no other new hit;
  2. no control gets a hit from 'cjk' that 'current' does not also give (controls test the guards);
  3. every hit of 'current' is also a hit of 'cjk' with the same kind, offsets, rule and words (the branch only adds).
Run on the lint server in detect/: ../../venv/bin/python /data/lint/work/det2/fixtures_cjk.py ; writes /data/lint/work/det2/fixtures/result.json"""
import gzip, json, subprocess, sys, shutil
from pathlib import Path
OUT = Path('/data/lint/work/det2/fixtures')

# (id, lang, text, expected) ; expected = None for a control, else (k, mark, rule)
CASES = [
 # Chinese: punctuation (full-width bracket never closed / never opened) and impossible Gregorian dates
 ('zh-par-open', 'zh', '第十二条　当事人应当按照合同约定全面履行自己的义务（包括通知、协助和保密等附随义务。', ('par', '（', 'unmatched')),
 ('zh-par-close', 'zh', '第三十条　本办法自发布之日起施行，原办法同时废止）。有关部门应当做好衔接工作。', ('par', '）', 'unmatched')),
 ('zh-num-feb30', 'zh', '第四十条　本规定自2023年2月30日起施行，由省人民政府负责解释。', ('num', '2023年2月30日', 'invalid date')),
 ('zh-num-sep31', 'zh', '本协定于1958年9月31日在北京签订，一式两份，每份都用中文和匈牙利文写成。', ('num', '1958年9月31日', 'invalid date')),
 # Japanese
 ('ja-par-open', 'ja', '第三条　事業者は、前条の規定による届出をした事項に変更があったときは、遅滞なく（その旨を都道府県知事に届け出なければならない。', ('par', '（', 'unmatched')),
 ('ja-par-close', 'ja', 'この法律は、公布の日から起算して六月を経過した日から施行する）。ただし、次条の規定は公布の日から施行する。', ('par', '）', 'unmatched')),
 ('ja-num-apr31', 'ja', 'この規則は、2019年4月31日から施行し、同日以後に行われる申請について適用する。', ('num', '2019年4月31日', 'invalid date')),
 # Korean
 ('ko-par-open', 'ko', '제5조　사업자는 제3조에 따른 신고사항이 변경된 경우에는 지체 없이（그 내용을 관할 행정청에 신고하여야 한다.', ('par', '（', 'unmatched')),
 ('ko-num-jun31', 'ko', '이 규칙은 2021년 6월 31일부터 시행한다. 다만, 제3조의 개정규정은 공포한 날부터 시행한다.', ('num', '2021년 6월 31일', 'invalid date')),
 ('ko-num-feb29', 'ko', '이 영은 2018년 2월 29일부터 시행하며, 시행 전에 접수된 신청에 관하여는 종전의 규정에 따른다.', ('num', '2018년 2월 29일', 'invalid date')),
 # Controls: balanced or deliberately incomplete text that must give no new hit
 ('zh-ctl-balanced', 'zh', '第五条　国家实行（社会主义）市场经济制度，保障各类市场主体依法平等使用生产要素。', None),
 ('zh-ctl-nested', 'zh', '前款所称有关部门，是指（（一）市场监管部门；（二）生态环境部门）等负有监督管理职责的部门。', None),
 ('zh-ctl-quoted', 'zh', '将第三条修改为：“国务院有关部门（以下简称主管部门。”其余条款不变，自公布之日起施行。', None),
 ('zh-ctl-listlabel', 'zh', '（一）组织实施本办法并负责日常管理工作；\n二）负责监督检查有关单位执行本办法的情况。', None),
 ('zh-ctl-leap', 'zh', '本条例自2020年2月29日起施行，2023年12月31日前已经取得的许可继续有效。', None),
 ('ja-ctl-era', 'ja', 'この政令は、令和5年2月30日から施行する。附則第二項の規定は、公布の日から施行する。', None),
 ('ja-ctl-nested', 'ja', '第二条　この法律において「事業者」とは、（（ア）及び（イ））に掲げる者をいう。', None),
 ('ko-ctl-valid', 'ko', '이 법은 2024년 2월 29일부터 시행한다. 다만, 부칙 제2조는 공포한 날부터 시행한다.', None),
 ('ko-ctl-balanced', 'ko', '제7조　행정청은（필요한 경우）관계 기관의 장에게 자료의 제출을 요청할 수 있다.', None),
 # Regression controls outside zh/ja/ko: both releases must give the same hit
 ('en-same-open', 'en', 'The Minister may, by order (published in the Gazette, prescribe the fees payable under this Act.', 'same'),
 ('zh-same-ascii', 'zh', '依照本法第二十条（第一款)的规定处理，并报上级机关备案，不得拖延或者推诿。', 'same'),
]

def run(release, tree):
    out = OUT / ('out-' + release)
    if out.exists(): shutil.rmtree(out)
    subprocess.run(['./bin/detect', '--release', release, '--tree', str(tree), '--cc', 'cn', '--unit', 'fixtures', '--out', str(out)], check=True,
                   capture_output=True, text=True)
    hits = {}
    for f in out.glob('*/*/hits.gz'):
        for line in gzip.open(f, 'rt'):
            m = json.loads(line); hits.setdefault(m['prov'], []).append((m['k'], m['a'], m['b'], m['rule'], m.get('words')))
    return hits

def main():
    OUT.mkdir(parents=True, exist_ok=True); tree = OUT / 'fixtures.jsonl'
    with open(tree, 'w') as f:
        for cid, lang, text, _ in CASES:
            f.write(json.dumps(dict(act_id='fixture/' + cid, prov_id='fixture/' + cid + '#1', text=text, language=lang, level='acts',
                                    title='Fixture ' + cid, official_url=''), ensure_ascii=False) + '\n')
    cur, cjk = run('current', tree), run('cjk', tree)
    res, bad = [], []
    for cid, lang, text, exp in CASES:
        p = 'fixture/' + cid + '#1'; c, n = set(cur.get(p, [])), set(cjk.get(p, []))
        new = sorted(n - c); lost = sorted(c - n)
        if exp is None: ok = not new and not lost; what = 'control: no new hit'
        elif exp == 'same': ok = not new and not lost and bool(c); what = 'regression: same hit in both releases'
        else:
            k, mark, rule = exp; a = text.index(mark)
            want = (k, a, a + len(mark), rule)
            ok = not lost and [x[:4] for x in new] == [want] and not [x for x in c if x[0] == k]
            what = 'planted %s %r at %d' % (k, mark, a)
        res.append(dict(case=cid, lang=lang, check=what, ok=ok, current=sorted(c), cjk=sorted(n)))
        if not ok: bad.append(cid)
    rel = {r: json.loads(subprocess.check_output(['./bin/detect', '--release', r, '--registry']))['release'] for r in ('current', 'cjk')}
    summary = dict(releases=rel, planted=sum(1 for c in CASES if isinstance(c[3], tuple)), planted_found=sum(r['ok'] for r, c in zip(res, CASES) if isinstance(c[3], tuple)),
                   controls=sum(1 for c in CASES if c[3] is None), controls_clear=sum(r['ok'] for r, c in zip(res, CASES) if c[3] is None),
                   regression=sum(1 for c in CASES if c[3] == 'same'), regression_same=sum(r['ok'] for r, c in zip(res, CASES) if c[3] == 'same'),
                   planted_found_by_current=sum(1 for c in CASES if isinstance(c[3], tuple) and any(x[0] == c[3][0] for x in cur.get('fixture/' + c[0] + '#1', []))),
                   failed=bad)
    (OUT / 'result.json').write_text(json.dumps(dict(summary=summary, cases=res), ensure_ascii=False, indent=1))
    print(json.dumps(summary, ensure_ascii=False))
    for r in res:
        if not r['ok']: print('FAIL', json.dumps(r, ensure_ascii=False))
    sys.exit(1 if bad else 0)

if __name__ == '__main__': main()
