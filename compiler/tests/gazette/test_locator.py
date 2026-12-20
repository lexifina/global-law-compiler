"""A pointer to a retained facsimile isn't the instrument's operative text."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass, index_row
from compiler.tests.gazette.test_absorption import rows


TR = '---\nlanguage: tr\ntext_quality: facsimile_only_do_not_index\n---\n\n'
POINTER = ('Official Gazette facsimile. Consult the entire issue for related tables, annexes or corrections. '
           'The native text layer is unsuitable for indexing.')
TITLE = '試験に関する条例'
NUMBER = '県条例第二号'
JP = (f'---\ntitle: {TITLE}\nnumber: {NUMBER}\nlanguage: ja\ntranscription_status: Operative text is the retained '
      'official PDF. Column positions are locators, not a transcription.\n---\n\n')
LOCATOR = '試験県報原本：pdf/' + '0'*64 + '.pdf、[14]。'
CAPTION = TITLE + '\n' + NUMBER


def test_facsimile_only():
    assert rows(TR + POINTER + '\n')[-1] == ('note', POINTER)


def test_locator_only():
    assert rows(JP + CAPTION + '\n\n' + LOCATOR + '\n')[-2:] == [('heading', CAPTION), ('note', LOCATOR)]


def test_indexed_pointer_explained_without_a_content_key():
    for text in (JP + CAPTION + '\n\n' + LOCATOR, TR + POINTER):
        b, [(_, st)] = bundle([(rec('pointer'), text.encode())])
        all_pass(b)
        assert st['provisions'] == 0
        assert st['unparsed'] == 0
        assert not any(n.get('provision_key') for n in b.rows('node'))
        assert index_row('2:test', 'pointer', rec('pointer')['work'], 1, st)['explanation']
        assert 'explanation' not in index_row('2:test', 'pointer', rec('pointer')['work'], 2, st)


def test_locator_guard():
    assert ('provision', POINTER) in rows(POINTER)
    assert any(k == 'provision' and 'MADDE' in v for k, v in rows(TR + POINTER + '\nMADDE 1 - Metin.'))
    assert any(k == 'provision' and '第１条' in v for k, v in rows(JP + CAPTION + '\n第１条 本文。\n' + LOCATOR))


def test_publication_page_range():
    header = f'---\ntitle: {TITLE}\nnumber: {NUMBER}\nsource_pdf: pdf/2025_71.pdf\n---\n\n'
    page = '試験都公報原本：pdf/2025_71.pdf（2–7頁）。'
    assert rows(header + CAPTION + '\n\n' + page)[-2:] == [('heading', CAPTION), ('note', page)]


def test_empty_source_never_selects_a_profile(tmp_path):
    import hashlib
    from compiler.frontends.gazette.run import tax_profiles

    empty, full = (hashlib.sha256(b).hexdigest() for b in (b'', b'ord'))
    table = tmp_path / 'sources.tsv'
    table.write_text(f'{empty}\t0\tmissing\n{full}\t3\tord\n')
    assert tax_profiles(table) == {full: 'ord'}
