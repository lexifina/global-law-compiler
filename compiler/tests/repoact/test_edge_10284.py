from compiler.frontends.repoact.adapter import layout, _kind


def test_bracketed_schedules():
    start = '부 칙 <조례 제1호>\n이 조례는 공포한 날부터 시행한다.\n\n'
    cs = layout(start + '[별표 1] 목록\n[별표 2] 한도')[4]
    assert [_kind(c['path']) for c in cs[-2:]] == ['annex', 'annex']
    assert not any(_kind(c['path']) == 'annex' for c in layout(start + '[별표 1]에 따른다.')[4])
