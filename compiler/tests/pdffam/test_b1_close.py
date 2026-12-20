"""Gazette transitions and parallel closing blocks. Preserve the numbered runs and all text."""
from compiler.frontends.pdffam import adapter as A


def _sample(body):
    b = (body + "\n").encode()
    root, st = A.build(b, [[1, 0, len(b)]])
    assert not st.get("shallow")

    def walk(n):
        yield n
        for child in n.children:
            yield from walk(child)

    end = 0
    for x, y in sorted(p for n in walk(root) for p in n.lines):
        assert end <= x < y and not b[end:x].decode().strip()
        end = y
    assert not b[end:].decode().strip()
    return [(n.kind, b[s:e].decode()) for n in root.children for s, e in (n.span(),)]


def test_cabinet_signature_approval_and_numbered_restart():
    rows = _sample("1. Внести зміни, що додаються.\n2. Ця постанова набирає чинності.\n"
                   "Прем’єр-міністр України А. ААА\nЗАТВЕРДЖЕНО\nпостановою Кабінету Міністрів України\n"
                   "від 5 лютого 2025 р. № 1\nЗМІНИ,\nщо вносяться у додаток\n"
                   "1. Виключити слово.\n2. Доповнити пункт.\nДодаток 1\nдо Порядку\nПЕРЕЛІК")
    assert [s for k, s in rows if k == "provision"] == [
        "1. Внести зміни, що додаються.", "2. Ця постанова набирає чинності.",
        "1. Виключити слово.", "2. Доповнити пункт."]
    assert ("signature", "Прем’єр-міністр України А. ААА") in rows
    assert any(k == "heading" and s.startswith("ЗАТВЕРДЖЕНО") for k, s in rows)
    assert any(k == "annex" and s.startswith("Додаток 1") for k, s in rows)


def test_following_instrument_in_same_gazette():
    rows = _sample("1. Затвердити зміни.\n2. Ця постанова набирає чинності.\n"
                   "КАБІНЕТ МІНІСТРІВ УКРАЇНИ\nПОСТАНОВА\nвід 5 лютого 2025 р. № 2\nКиїв\nПро зміни\n"
                   "1. Внести зміни, що додаються.\n2. Набирає чинності.\nПрезидент України А. ААА")
    assert [s for k, s in rows if k == "provision"] == [
        "1. Затвердити зміни.", "2. Ця постанова набирає чинності.",
        "1. Внести зміни, що додаються.", "2. Набирає чинності."]
    assert ("signature", "Президент України А. ААА") in rows


def test_parallel_signoff_with_interleaved_last_item():
    rows = _sample("1. The provision shall apply.\nDuration of this Order\n2. This Order lasts one day.\n"
                   "Signed on behalf of the Cabinet Secretary for\nTransport.\nCyfnod Para’r Gorchymyn hwn\n"
                   "2. Bydd y Gorchymyn hwn yn para am 1 diwrnod.\nLlofnodwyd ar ran y Dirprwy Weinidog\n"
                   "Dyddiedig\nATODLEN 1\nAtal dros dro\nSCHEDULE 1\nTemporary restriction")
    assert [s for k, s in rows if k == "provision"] == [
        "1. The provision shall apply.", "2. This Order lasts one day."]
    assert ("heading", "Duration of this Order") in rows
    assert not any(k == "signature" and "Bydd" in s for k, s in rows)
    assert any(k == "annex" and s.startswith("SCHEDULE 1") for k, s in rows)


def test_no_cut_for_citation_or_isolated_apparent_head():
    rows = _sample("1. Внести зміни.\n2. У цьому Законі\nПрезидент України здійснює повноваження.\n"
                   "Додаток 1 викласти в такій редакції:\nЗАТВЕРДЖЕНО\nяк текст заголовка.\n"
                   "КАБІНЕТ МІНІСТРІВ УКРАЇНИ\nзгідно із законом.\nApplication\nSigned on behalf of a company.")
    assert len(rows) == 2 and rows[-1][1].endswith("company.")
