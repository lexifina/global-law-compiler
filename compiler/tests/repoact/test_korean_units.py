"""Provincial and municipal ordinance exports share the same marked headings."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.fixture(params=[('s:kr-49', 'ko'), ('l:kr-41-icheon', 'ko_addenda')])
def kr(request):
    unit, reading = request.param
    return lambda text: _nodes(text, unit=unit, line_reading=reading, lang='ko')[0]


def test_chapter_and_full_designation(kr):
    rows = kr('제1장 총칙\n\n## 제1조(목적)\n제1조(목적) 본문.\n제2장 기준\n\n'
              '## 제4조의2(사업)\n제4조의2(사업) 본문.\n제3장 적용을 준용한다.\n## 제5조(기준)\n본문.')
    assert [s for n, s in rows if n['kind'] == 'heading'] == ['제1장 총칙', '제2장 기준']
    articles = [(n, s) for n, s in rows if n['kind'] == 'provision']
    assert [n['label_raw'] for n, _ in articles] == ['제1조', '제4조의2', '제5조']
    assert articles[1][0]['ext']['path'] == ['art:4-2']
    assert articles[1][1].endswith('준용한다.')


def test_schedule_reset_and_plain_addendum(kr):
    rows = kr('## 제1조(목적)\n본문.\n## 부 칙\n\n부 칙\n\n## 제1조(시행일)\n본문.\n'
              '## 제2조(경과조치)\n별표 5부터 별표 7까지를 각각 삭제한다.\n'
              '부 칙 〈2022ㆍ9ㆍ30 조례 제1857호〉\n## 제1조(시행일)\n본문.\n제2조 및 제3조 생략\n'
              '## 부 칙 <제3호>\n부 칙 <제3호>\n이 조례는 공포한 날부터 시행한다.\n별표')
    assert [n['kind'] for n, s in rows] == [
        'provision', 'heading', 'provision', 'provision', 'heading', 'provision',
        'note', 'heading', 'provision', 'annex']
    assert rows[3][1].endswith('삭제한다.')
    assert rows[6][1] == '제2조 및 제3조 생략'
    assert rows[7][1].count('부 칙') == 2
    assert len({tuple(n['ext']['path']) for n, s in rows if n['kind'] == 'provision'}) == 5
    assert rows[2][0]['parent_key'] == rows[3][0]['parent_key'] != rows[5][0]['parent_key']


def test_table_and_form_outside_effective_date(kr):
    rows = kr('## 제1조(목적)\n본문.\n## 부 칙\n부 칙\n이 조례는 공포한 날부터 시행한다.\n'
              '별표 1_ 기준\n별지 제1호서식_ 제안서\n[별지 제2호서식] 요청서')
    assert [s for n, s in rows if n['kind'] == 'annex'] == [
        '별표 1_ 기준', '별지 제1호서식_ 제안서', '[별지 제2호서식] 요청서']
    assert rows[-1][0]['parent_key'] == rows[0][0]['parent_key']


def test_plain_in_addendum(kr):
    rows = kr('제1장 총칙\n\n## 제1조(목적)\n제1조(목적)\n본문.\n'
              '부 칙 <조례 제1호, 2025. 1. 1.>\n제 1조(시행일)\n본문.\n'
              '제 3조(다른 조례의 개정)\n제7조 중 다음과 같이 한다.\n제4조의3제3항 본문.\n'
              '## 부 칙\n## 제1조(기준)\n제1조(기준)\n제2조(목적)에 따른다.\n별표 1_기준')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == [
        '제1조', '제 1조', '제 3조', '제1조']
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'annex'] == ['별표 1']
    assert rows[0][0].get('label_raw') == '제1장'


def test_dated_chapter_and_nested_sections(kr):
    rows = kr('제1장 총칙\n## 제1조(목적)\n본문.\n제2장 사업 <신설 2025. 12. 31.>\n\n'
              '## 제2조(기준)\n본문.\n제3장 용도지역.용도지구 안에서의 행위제한\n\n'
              '제1절 기준\n## 제3조\n본문.\n제2절 삭제 <2018.4.10.>\n## 제4조\n삭제\n'
              '제3절 적용을 준용한다.\n## 제5조(기준)\n본문.')
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'heading'] == [
        '제1장', '제2장', '제3장', '제1절', '제2절']
    assert rows[4][1].endswith('행위제한') and rows[5][1] == '제1절 기준'
    assert rows[4][0]['parent_key'] != rows[5][0]['parent_key']
    assert rows[8][1].endswith('준용한다.')


def test_omission_only_addendum(kr):
    rows = kr('## 제1조(목적)\n본문.\n## 부 칙 <제4188호, 2025. 12. 31.>\n\n'
              '부 칙 <제4188호, 2025. 12. 31.>\n제2조 생략\n## 부 칙\n이 조례는 공포한 날부터 시행한다.')
    assert [n['kind'] for n, s in rows] == ['provision', 'heading', 'note', 'heading', 'provision']
    assert rows[2][1] == '제2조 생략'


def test_underscore_is_part_of_designation(kr):
    rows = kr('## 제1조(목적)\n본문.\n별표_2_기준\n별표_3_요율\n[별표 5] 기준')
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'annex'] == ['별표_2', '별표_3', '[별표 5]']
