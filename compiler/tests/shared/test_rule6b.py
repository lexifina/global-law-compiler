"""Rule 6 review 2 (repo-prov4, 16 Dec 21:35Z): BG and KR amending instructions whose subject is the cited article."""
from compiler.tests.shared.test_absorb import tree, high


def test_bg_edit_instruction():
    t = "§ 9.\nЧлен 31 се изменя така:\n„Чл. 31. Нов текст.“\n"
    rows, blob = tree(t, [("provision", "§ 9.", "§ 9.", None, None)])
    assert high(rows, blob) == []


def test_bg_repeal_with_paragraph():
    t = "§ 1.\nЧлен 69, ал. 2 се отменя.\n"
    rows, blob = tree(t, [("provision", "§ 1.", "§ 1.", None, None)])
    assert high(rows, blob) == []


def test_ko_edit_instruction():
    t = "제1조(시행일) 이 법은 공포한 날부터 시행한다.\n제2조 생략\n제11조 중 “지식경제부장관”을 “미래창조과학부장관”으로 한다.\n"
    rows, blob = tree(t, [("provision", "제1조", "제1조", None, None)])
    assert [m for c, m in high(rows, blob)] == ["제2조"]


def test_bg_real_article_still_found():
    t = "Чл. 1. Текст.\nЧл. 2. (1) Друг текст.\n"
    rows, blob = tree(t, [("provision", "Чл. 1.", "Чл. 1.", None, None)])
    assert [c for c, m in high(rows, blob)] == ["provision"]


def test_ko_real_article_still_found():
    t = "제1조(목적) 이 법은 목적을 정한다.\n제2조(정의) 이 법에서 사용하는 용어의 뜻은 다음과 같다.\n"
    rows, blob = tree(t, [("provision", "제1조", "제1조", None, None)])
    assert [c for c, m in high(rows, blob)] == ["provision"]


def test_pt_article_text_repeal_still_found():
    t = "Art. 15. Texto.\nArt. 16º Ficam revogadas as disposições em contrário.\n"
    rows, blob = tree(t, [("provision", "Art. 15.", "Art. 15.", None, None)])
    assert [c for c, m in high(rows, blob)] == ["provision"]
