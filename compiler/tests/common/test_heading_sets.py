import pytest

from compiler.frontends.common.heading_sets import SETS, headings_for
from compiler.frontends.common.span_close import close_span

# (set, provision text, expected kept text, expected reason) from the B1.7 evidence of 16 Dec.
CUT = [
    ("hu", "24. § A miniszter rendeletben állapítja meg.\n\nVI. FEJEZET\n25. § Ez a törvény", "24. § A miniszter rendeletben állapítja meg.\n"),
    ("pl", "§ 4. Przepisy stosuje się odpowiednio.\n  Rozdział 2.\n§ 5. Kto", "§ 4. Przepisy stosuje się odpowiednio.\n"),
    ("it", "Art. 16\nLe disposizioni si applicano.\nCAPO II\nArt. 17", "Art. 16\nLe disposizioni si applicano.\n"),
    ("cs", "Čl. 3\nTento zákon nabývá účinnosti.\nHLAVA II\nČl. 4", "Čl. 3\nTento zákon nabývá účinnosti.\n"),
    ("cs", "§ 2\nText.\nČÁST DRUHÁ\n§ 3", "§ 2\nText.\n"),
    ("gr", "Άρθρο 5\nΚείμενο.\nΚΕΦΑΛΑΙΟ Β΄\nΆρθρο 6", "Άρθρο 5\nΚείμενο.\n"),
    ("de", "§ 5 Inkrafttreten\nText.\nAbschnitt 2\n§ 6", "§ 5 Inkrafttreten\nText.\n"),
    ("de", "§ 5\nText.\nZweiter Abschnitt\n§ 6", "§ 5\nText.\n"),
    ("ro", "Articolul 3\nText.\nCAPITOLUL II\nArticolul 4", "Articolul 3\nText.\n"),
    ("nl", "Artikel 4\nText.\nHOOFDSTUK 2\nArtikel 5", "Artikel 4\nText.\n"),
    ("en_schedule", "10. Short title.\nThis Act may be cited.\nTHE FIRST SCHEDULE\n[See section 3]", "10. Short title.\nThis Act may be cited.\n"),
    ("en_schedule", "10. Repeal.\nText.\nSCHEDULE\nForm A", "10. Repeal.\nText.\n"),
    ("vi", "Điều 5\nNội dung.\nChương II\nĐiều 6", "Điều 5\nNội dung.\n"),
    ("vi", "Điều 5\nNội dung.\nMục 2. QUY ĐỊNH CHUNG\nĐiều 6", "Điều 5\nNội dung.\n"),
    ("ko", "제5조(목적) 내용.\n제2장 총칙\n제6조", "제5조(목적) 내용.\n"),
    ("ko", "제9조 내용.\n부칙 <제12345호, 2007. 1. 1.>\n제1조", "제9조 내용.\n"),
    ("id", "Pasal 3\nIsi.\nBAB II KETENTUAN UMUM\nPasal 4", "Pasal 3\nIsi.\n"),
    ("id", "Pasal 3\nIsi.\nBagian Kedua\nPasal 4", "Pasal 3\nIsi.\n"),
    ("id", "Pasal 3\nIsi.\nParagraf 2\nPasal 4", "Pasal 3\nIsi.\n"),
]

# Sentences that start with a heading word are not headings.
KEEP = [
    ("pl", "§ 4. Przepisy.\nRozdział 2 stosuje się odpowiednio do spółek.\n"),
    ("de", "§ 5\nAbschnitt 2 gilt entsprechend für die Länder.\n"),
    ("it", "Art. 3\nCapo II del decreto è abrogato.\n"),
    ("en_schedule", "10. Rates.\nSchedule 2 sets out the rates.\n"),
    ("hu", "3. § Szöveg.\nVI. fejezet szerinti eljárásban a hatóság dönt.\n"),
    ("vi", "Điều 5\nChương II của Luật này được áp dụng.\n"),
    ("ko", "제5조 내용.\n제2장에 따른 절차는 다음과 같다. 이 경우 위원회는 이를 심의한다.\n"),
    ("id", "Pasal 3\nBab II berlaku bagi semua pihak.\n"),
]


@pytest.mark.parametrize("name,text,kept", CUT)
def test_cut(name, text, kept):
    data = text.encode("utf-8")
    cut, why = close_span(data, 0, len(data), headings=headings_for(name))
    assert why == "heading"
    assert data[:cut].decode("utf-8") == kept


@pytest.mark.parametrize("name,text", KEEP)
def test_keep(name, text):
    data = text.encode("utf-8")
    assert close_span(data, 0, len(data), headings=headings_for(name)) == (len(data), None)


@pytest.mark.parametrize("name,text,kept", CUT)
def test_default_alone_misses(name, text, kept):
    """Each case is one the default set does not catch (why the sets exist)."""
    data = text.encode("utf-8")
    assert close_span(data, 0, len(data))[1] is None


def test_headings_for():
    assert headings_for("hu", "hu", default=False) == SETS["hu"]
    with pytest.raises(KeyError):
        headings_for("xx")
