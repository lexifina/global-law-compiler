"""FX9 (18 Dec 2026): Russian signer titles that open the signing block after the last point."""
from compiler.frontends.scripts import b1


def test_office_titles():
    for t in ("Первый заместитель главы", "Заместитель Руководителя Аппарата,", "Руководитель аппарата",
              "Управляющий делами", "Секретарь Совета депутатов"):
        assert b1._OFFICE.match(t), t
    assert not b1._OFFICE.match("заместителя главы администрации муниципального округа Н.И.Сигаеву.")


def test_signing_block_with_title_over_two_lines():
    text = ("## 1.\n\n1. Утвердить порядок.\n\n## 2.\n\n2. Опубликовать постановление.\n\n"
            "Заместитель Руководителя Аппарата,\nначальник управления делопроизводством\n"
            "Исполнительного комитета            Н.И. Галиева\n")
    A = text.encode("utf-8")
    m = b1.read_marks("ru-Cyrl/1", A, "l:ru-naberezhnye-chelny")
    sig = [A[a:b].decode("utf-8") for a, b, lab in m if lab.kind == "signature"]
    assert sig == ["Заместитель Руководителя Аппарата,"]


def test_collection_marked_sub_points_are_items():
    A = "## 2.13. Показатели доступности:\n\n## 1) равные права;\n\n## 2) транспортная доступность.\n".encode("utf-8")
    assert [lab for _, lab in b1._items(A, md_paren=True)] == ["2.13.", "1)", "2)"]
    assert [lab for _, lab in b1._items(A)] == ["2.13."]
