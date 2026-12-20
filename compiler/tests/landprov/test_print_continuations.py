"""Continued municipal minutes and wrapped structural titles."""
from _lp_util import build, kind, text


def test_returning_council_masthead():
    continuation = ('T.C.\n\nANKARA BÜYÜKŞEHİR BELEDİYESİ\n\nBELEDİYE MECLİSİ\n\n'
                    'Karar No:2502 15.12.2017\n\n-2-')
    raw = 'görüş ve kanaatine varıldığı,\n\n' + continuation + '\n\nHususları tespit edilmiş olup,'
    out = build({'text.txt': raw.encode()}, 1, single='text.txt', unit='l:tr')
    page, = kind(out, 'furniture', 'running_page')
    assert text(out, page) == continuation


def test_commission_heading_final_period():
    raw = ('Sosyal İşler Komisyonu Raporu.\n\nRapor No: 04 25.06.2021\n\n'
           'BÜYÜKŞEHİR BELEDİYE MECLİSİ BAŞKANLIĞINA')
    out = build({'text.txt': raw.encode()}, 1, single='text.txt', unit='l:tr')
    assert text(out, kind(out, 'heading')[0]) == raw.splitlines()[0]


def test_undotted_council_masthead():
    raw = ('MECLIS KARARI\n\nMeclisimizin 19.12.2008 tarihli toplantısında İmar ve Bayındırlık '
           'Komisyonuna havale edilen Başkanlık Önergesine ilişkin,')
    out = build({'text.txt': raw.encode()}, 1, single='text.txt', unit='l:tr')
    assert text(out, kind(out, 'heading')[0]) == 'MECLIS KARARI'


def test_wrapped_chapter_file():
    raw = '第四章各子系统间\n\n数据接口的设计要求\n'
    out = build({'chap-004-zz-heading-1.md': raw.encode()}, 1, unit='2:cn-gongbao-split')
    assert not kind(out, 'provision')
    assert text(out, kind(out, 'heading')[0]) == raw.strip()


def test_chapter_followed_by_quoted_article():
    raw = '第八章附則\n\n”第三十五条偷漏稅行為,任何人都有權檢舉揭發,。'
    out = build({'chap-008-zz-heading-1.md': raw.encode()}, 1, unit='2:cn-gongbao-split')
    assert text(out, kind(out, 'heading')[0]) == '第八章附則'
    assert text(out, kind(out, 'provision')[0]).startswith('”第三十五条')


def test_final_notice_before_municipal_dateline():
    raw = ('a partir de la entrada en vigencia del presente reglamento.\n'
           'Publíquese. Rige a partir de la firmeza después de su publicación.\n'
           'Ciudad de Bribrí, Talamanca, 12 de mayo del 2015.\n')
    out = build({'articulo-2-transitorio.md': raw.encode()}, 1, unit='l:cr')
    assert text(out, kind(out, 'signature')[0]).startswith('Publíquese.')


def test_orphan_quote_after_chapter_preserves_printed_designation():
    raw = '第八章附則\n\n”第三十五条偷漏稅行為,任何人都有權檢舉揭發,。'
    out = build({'chap-008-zz-heading-1.md': raw.encode()}, 1, unit='2:cn-gongbao-split')
    n, = kind(out, 'provision')
    assert (n['label_raw'], n['label_source']) == ('第三十五条', 'text')
    assert text(out, n) == raw.splitlines()[-1]


def test_printed_item_after_chapter():
    raw = '第四章維護已獲取的權利和國外津貼條款\n\n(一)醫療護理、疾病津貼、生育津貼以及除年金外的職業傷害和職業病津貼一'
    out = build({'chap-004-zz-heading-2.md': raw.encode()}, 1, unit='2:cn-gongbao-split')
    n, = kind(out, 'provision')
    assert (n['label_raw'], n['label_source']) == ('(一)', 'text')
