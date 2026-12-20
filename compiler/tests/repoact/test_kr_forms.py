from compiler.frontends.repoact import adapter


def test_detached_korean_lists():
    body = "부 칙 <조례 제1호>\n이 조례는 공포한 날부터 시행한다.\n\n"
    for tail in ("별표_1_목록\n별표_2_목록", "[별지 제1호서식] 신청서\n[별지 제2호서식] 통지서"):
        chunks = adapter.layout(body + tail + "\n", None)[4]
        assert [(adapter._kind(c["path"]), c["a"]) for c in chunks] == [
            ("provision", 0), ("annex", 3), ("annex", 4)]
    assert len(adapter.layout(body + "별표 1에 따른다.\n", None)[4]) == 1


def test_label_of_trailing_forms():
    body = '부 칙 <조례 제1호>\n이 조례는 공포한 날부터 시행한다.\n별표_1_목록\n[별지 제2호서식] 통지서\n'
    cs = adapter.layout(body, None)[4]
    assert [c['label_raw'] for c in cs[-2:]] == ['별표_1', '[별지 제2호서식]']
