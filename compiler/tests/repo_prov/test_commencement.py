"""Partial commencement is expression evidence, not an inferred effective date."""
import pytest

from compiler.frontends.repo_prov import folder, ids

KO = '이 법은 공포한 날부터 시행한다. 다만, 제5조의 개정규정은 6개월이 경과한 날부터 시행한다.'
TW = '本法自公布日施行。但修正之第十條條文，自公布後六個月施行。'


@pytest.mark.parametrize('lang,words,expected', [
    ('ko', KO, True), ('ko', KO.replace('다만,', '단,'), True),
    ('ko', KO.replace('부터 시행한다.', '부터 적용한다.', 1), False),
    ('ko', KO[:-5] + '적용한다.', False), ('ko', '이 법은 공포한 날부터 시행한다.', False),
    ('zh-Hant', TW, True), ('zh-Hant', '本法除第五條自一月一日施行外，自公布日施行。', True),
    ('zh-Hant', '本法自公布日施行。但第五條施行日期，由行政院定之。', True),
    ('zh-Hant', '本法自公布日施行。但行政院得定其施行日期。', False),
    ('zh-Hant', KO, False), ('ko', TW, False), ('ja', TW, False),
])
def test_mark(lang, words, expected):
    from compiler.frontends.repo_prov.commencement import mark
    assert mark(words, lang) == {'parts_unstated': expected}


def root(tmp, unit, files):
    for name, content in files.items():
        p = tmp / 'demo' / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content + '\n')
    one = {}
    rec = dict(unit=unit, act='demo', path='demo', root=str(tmp), title='Test', work='w:' + unit + '/demo',
               expression='current', holding=unit, retrieved_from='file:' + str(tmp) + '/demo', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    tid, _ = folder.emit_act(one, rec, ids, 'dev', {})
    assert one['tree'][0]['tree_id'] == tid
    assert one['tree'][0]['build_spec']['expression'] == 'current'
    ext = next(n['ext'] for n in one['node'] if n['kind'] == 'instrument')
    assert 'valid_from' not in ext
    return ext, {n['ext']['member']: n['ext']['source_path'] for n in one['node'] if 'member' in n.get('ext', {})}


def test_ko_scope_and_provenance(tmp_path):
    ext, paths = root(tmp_path, 'n:kr', {
        'art-0001.md': KO, 'buchik-19991212-1234.md': '부칙\n제1조(시행일) ' + KO,
        'buchik-20180710-10002.md': '부칙\n제1조(시행일) 이 법은 공포한 날부터 시행한다.\n제2조(경과조치) ' + KO,
        'buchik-19930821-5001.md': '부칙\n' + KO})
    assert ext['parts_unstated'] is True
    assert sorted(paths[k] for k in ext['commencement_members']) == [
        'demo/buchik-19930821-5001.md', 'demo/buchik-19991212-1234.md']


def test_tw_last_number_not_lexical_last(tmp_path):
    ext, paths = root(tmp_path, 'n:tw', {'article/9.md': TW, 'article/10.md': '附則', 'article/10-1.md': TW})
    assert ext['parts_unstated'] is True
    assert [paths[k] for k in ext['commencement_members']] == ['demo/article/10-1.md']


@pytest.mark.parametrize('unit,files', [
    ('n:tw', {'article/9.md': TW, 'article/10.md': '本法自公布日施行。'}),
    ('n:kr', {'art-0001.md': KO, 'buchik-20140101-1.md': '부칙\n제2조(시행일) ' + KO}),
    ('n:jp', {'article/10.md': TW}),
])
def test_no_unscoped_evidence(tmp_path, unit, files):
    ext, _ = root(tmp_path, unit, files)
    assert 'parts_unstated' not in ext and 'commencement_members' not in ext


@pytest.mark.parametrize('line,positive', [
    ('제2조 경과조치', False), ('## 제1조의2(특례)', False), ('제2조', False),
    ('제2조에 따른 규정은', True), ('제2조의2에 따른 규정은', True),
])
def test_ko_next_article_not_line_initial_reference(line, positive):
    from compiler.frontends.repo_prov.commencement import evidence
    data = ('제1조(시행일)\n' + line + '\n' + KO).encode()
    assert bool(evidence('n:kr', [('buchik-19900101-2345.md', data)])) == positive


@pytest.mark.parametrize('first,valid', [('부칙\n제1조(시행일)', True), ('부칙 제2조제1항을 다음과 같이 한다.', False)])
def test_undated_member_needs_own_title(tmp_path, first, valid):
    ext, _ = root(tmp_path, 'n:kr', {'buchik.md': first + '\n' + KO})
    assert bool(ext.get('parts_unstated')) == valid
