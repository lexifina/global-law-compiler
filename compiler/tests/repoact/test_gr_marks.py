"""Ordinal marks in printed columns: preserve spacing, including absent separators."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('sep', ['', '  ', '\u00a0', '\t'])
def test_greek_ordinals(sep):
    one = 'Άρθρο' + sep + 'πρώτο'
    two = 'Άρθρο' + sep + 'δεύτερο'
    rows, st = _nodes('ΝΟΜΟΣ\n' + one + '\nΟρισμοί.\n' + two + ' Μεταβατικές διατάξεις\nΙσχύς.',
                      'n:gr', lang='el')
    assert st['provisions'] == 2
    assert [(n['label_raw'], n['ext']['path']) for n, _ in rows if n['kind'] == 'provision'] == [
        (one, ['art:1']), (two, ['art:2'])]


def test_inline_ordinal_after_opening_article():
    rows, st = _nodes('Άρθρο πρώτο\nΟι όροι ορίζονται. Άρθρο  δεύτερο\nΈναρξη ισχύος.', 'n:gr', lang='el')
    assert st['provisions'] == 2
    assert rows[-1][1] == 'Άρθρο  δεύτερο\nΈναρξη ισχύος.'


@pytest.mark.parametrize(('words', 'n'), [
    ('ενδέκατο', 11), ('δωδέκατο', 12), ('δέκατο τρίτο', 13), ('εικοστό\xa0 πρώτο', 21),
    ('τριακοστό', 30), ('τεσσαρακοστό', 40), ('πεντηκοστό', 50), ('εξηκοστό έβδομο', 67),
    ('εβδομηκοστό', 70), ('ογδοηκοστό', 80), ('ενενηκοστό', 90), ('εκατοστό εικοστό τρίτο', 123),
])
def test_compound_ordinal_uses_entire_number(words, n):
    label = 'Άρθρο ' + words
    rows, _ = _nodes('Άρθρο πρώτο\nΡυθμίσεις.\n' + label + ' Έναρξη ισχύος\nΙσχύς.', 'n:gr', lang='el')
    last = [r for r, _ in rows if r['kind'] == 'provision'][-1]
    assert last['label_raw'] == label
    assert last['ext']['path'] == [f'art:{n}']


def _incorporated(extra):
    return _nodes('ΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ\nΆρθρο πρώτο Κύρωση\nΆρθρο 1 Σκοπός\nΆρθρο 2 Ισχύς\n'
                  'Άρθρο δεύτερο Όροι\nΆρθρο τρίτο Έναρξη\nΆρθρο πρώτο\nΚύρωση\n'
                  'Το κείμενο έχει ως εξής:\n\n' + extra + 'Άρθρο δεύτερο\nΌροι.\nΆρθρο τρίτο\nΙσχύς.',
                  'n:gr', lang='el')


@pytest.mark.parametrize('image', [True, False])
def test_incorporation_without_printed_bodies(image):
    extra = '![Image, official PDF p. 4](assets/' + 'a' * 64 + '.jpeg)\n' if image else ''
    rows, st = _incorporated(extra)
    assert st['provisions'] == 3
    assert st['count_exception'] == dict(basis='contents_only_incorporated_articles', toc_outer=3,
                                        toc_incorporated=2, observed_outer=3, observed_incorporated=0)
    [owner] = [n for n, _ in rows if n['ext'].get('count_exception')]
    assert owner['kind'] == ('unparsed' if image else 'furniture')
    if image:
        assert not any('![Image' in s for n, s in rows if n['kind'] == 'provision')


@pytest.mark.parametrize('body', ['Άρθρο 1 Σκοπός.\n', 'Οι όροι είναι οι ακόλουθοι.\n'])
def test_incorporation_with_other_lines_requires_review(body):
    _, st = _incorporated(body)
    assert 'count_exception' not in st
