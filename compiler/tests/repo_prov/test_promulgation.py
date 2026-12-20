"""The promulgator named before the first article is not a closing signature."""
import pytest
from compiler.frontends.repo_prov import embedded


ASSENT = 'La Camera dei deputati ed il Senato della Repubblica hanno approvato;'
OFFICE = 'IL PRESIDENTE DELLA REPUBBLICA'
PROMULGATION = 'Promulga la seguente legge:'
FIRST = b'Art. 1.\nIl testo della convenzione e\' approvato.'


def front(text, *, unit='n:it', filename='normativa/legge/2000/123/preambolo.md', first=FIRST,
          last=True, path='pre', **flags):
    data = text.encode()
    context = dict(file=filename, path=[path], _members={'art:1': first}, **flags)
    pieces = embedded.split_file(data, 0, len(data), 'preamble', context, last=last, unit=unit)
    assert not pieces or embedded._covers(data, 0, len(data), pieces)
    return [(p['kind'], data[p['s']:p['e']].decode(), p.get('orig', False)) for p in pieces or []]


@pytest.mark.parametrize('line', [ASSENT, ASSENT.replace(' approvato', '\napprovato'), ASSENT[:-1] + ':'])
@pytest.mark.parametrize('word', ['Promulga', 'PROMULGA'])
def test_approval_followed_by_promulgation(line, word):
    clause = OFFICE + '\n' + PROMULGATION.replace('Promulga', word)
    assert front(line + '\n\n' + clause) == [('preamble', line, True), ('enacting_words', clause, False)]


@pytest.mark.parametrize('extra', [dict(unit='n:pt'), dict(last=False), dict(first=None), dict(context=['ann:1']),
                                  dict(join=True), dict(form=True), dict(contents=True), dict(reserved=True),
                                  dict(filename='normativa/legge/2000/123/allegati/preambolo.md'),
                                  dict(path='pre:0')])
def test_require_unambiguous_first_article_and_independent_front_file(extra):
    assert not front('\n'.join([ASSENT, OFFICE, PROMULGATION]), **extra)


@pytest.mark.parametrize('lines', [(ASSENT, OFFICE), (OFFICE, PROMULGATION), (ASSENT, OFFICE, 'Firma'),
                                   ('«' + ASSENT, OFFICE, PROMULGATION + '»'),
                                   (ASSENT, OFFICE, PROMULGATION, 'Art. 1.'),
                                   ('> ' + ASSENT, OFFICE, PROMULGATION)])
def test_promulgation_not_inferred_from_office(lines):
    assert not front('\n'.join(lines))
