"""A French authority before recitals is part of the preamble, not a signature."""
import pytest
from compiler.frontends.repo_prov import adapter, embedded as em


_PRES = 'Le Président de la République,'
_PM = 'Le Premier ministre,'
_RECITAL = 'Vu la Constitution, notamment son article 12 ;'
_EXEC = 'decret-executif/2011/11-123/visas.md'
_PRES_DZ = 'decret-presidentiel/2011/11-123/visas.md'
_TN = 'decrets/2003/1000-1999/1332-organisation-du-service/fr/preambule.md'
_TITLE = 'Décret n° 2003-1332 du 1er juin 2003, portant organisation du service.'
_T1 = 'Article premier. – Le service est créé.'
_D1 = '# Art. 1\nLe service est créé.'


def split(lines, *, unit='n:dz', file=_EXEC, path='pre', first=_D1, other=None, last=True,
          first_flags=None, **flags):
    data = adapter.as_text('\r\n\r\n'.join(lines).encode())
    sib = file.rsplit('/', 1)[0] + '/art-001.md'
    files = [(sib, None, None, None, first.encode(), None)]
    chunks = {sib: [dict(path=['art:1'], **(first_flags or {}))]}
    if other:
        files.append((other, None, None, None, first.encode(), None))
        chunks[other] = [dict(path=['art:1'])]
    c = dict(path=[path], file=file, _members=em._member_index(files, chunks, unit), **flags)
    parts = em.split_file(data, 0, len(data), 'preamble', c, unit=unit, last=last)
    assert not parts or em._covers(data, 0, len(data), parts)
    return [(p['kind'], data[p['s']:p['e']].decode(), p.get('orig', False)) for p in parts or []]


@pytest.mark.parametrize('file,office', [(_EXEC, _PM), (_PRES_DZ, _PRES)])
def test_algerian_visas(file, office):
    pre = [office, 'Sur le rapport du ministre des finances,', _RECITAL]
    assert split(['# Visas', *pre, 'Décrète :'], file=file) == [
        ('heading', '# Visas', False), ('preamble', '\n\n'.join(pre), True),
        ('enacting_words', 'Décrète :', False)]


@pytest.mark.parametrize('variant,clause', [('', 'Décrète :'), ('', 'Prend le décret dont la teneur suit :'),
                                          (' Présidentiel', 'Prend le décret Présidentiel dont la teneur suit :')])
def test_tunisian_heading(variant, clause):
    title = _TITLE.replace('Décret', 'Décret' + variant)
    pre = [_PRES, 'Sur proposition du ministre des finances,', _RECITAL]
    assert split([title, *pre, clause], file=_TN, first=_T1, unit='n:tn') == [
        ('heading', title, False), ('preamble', '\n\n'.join(pre), True), ('enacting_words', clause, False)]


@pytest.mark.parametrize('options', [dict(last=False), dict(path='text'), dict(unit='n:fr'), dict(file=_PRES_DZ),
                                     dict(file='annexe/' + _EXEC), dict(first='# Art. 1'), dict(first=_T1),
                                     dict(first_flags={'form': True}), dict(other='annexe/art-001.md'),
                                     dict(context=['ann:1']), dict(join=True), dict(contents=True),
                                     dict(form=True), dict(reserved=True)])
def test_same_directory_independent_article_required(options):
    assert not split(['# Visas', _PM, _RECITAL, 'Décrète :'], **options)


@pytest.mark.parametrize('body', [[], ['Sur le rapport du ministre,'], ['«' + _RECITAL + '»'],
                                  ['> ' + _RECITAL], [_RECITAL, 'Article 3. Le service est créé.'],
                                  [_RECITAL, 'Décrète :', _RECITAL], [_RECITAL, 'Vu le modèle : « texte »']])
def test_office_is_not_sufficient(body):
    assert not split(['# Visas', _PM, *body, 'Décrète :'])


@pytest.mark.parametrize('bad', [_TITLE.replace('1332', '1323'), _TITLE.replace('2003', '2004'), 'Décret'])
def test_title_must_match_record(bad):
    assert not split([bad, _PRES, _RECITAL, 'Décrète :'], unit='n:tn', file=_TN, first=_T1)
