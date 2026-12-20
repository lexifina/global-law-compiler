"""A section wrapper alone is not evidence of a new legal provision."""
import pytest
import unittest

try:
    from compiler.frontends.fmx import adapter
    from compiler.ids import keys
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler.frontends', 'compiler.frontends.fmx', 'compiler.ids'):
        raise
    raise unittest.SkipTest('mount Formex and harness') from exc


@pytest.mark.parametrize("field", ['006', '006.001'])
@pytest.mark.xfail(reason="FLAG-10214", raises=AssertionError, strict=False)
def test_section_wrapper(field):
    article = ('<ARTICLE IDENTIFIER="006"><TI.ART>Article 6</TI.ART>'
               '<PARAG IDENTIFIER="006.001"><NO.PARAG>1.</NO.PARAG>'
               '<ALINEA>Scope.</ALINEA></PARAG></ARTICLE>')
    versions = []
    for date, body in [('2020-01-01', article),
                       ('2021-07-01', '<DIVISION><TITLE>SECTION 2</TITLE>'
                        + article + '</DIVISION>')]:
        data = ('<CONS.ACT><DIVISION><TITLE>CHAPTER IV</TITLE>'
                + body + '</DIVISION></CONS.ACT>').encode()
        rec = dict(path='fixture', celex='02011R0282-' + date.replace('-', ''),
                   source_url='urn:test', record_celex='32011R0282', version_date=date)
        out = {}
        adapter.emit(out, rec, data, set(), keys, 'test', 'fixture.xml')
        rows = {n['ext']['identifier']: n for n in out['node']
                if n.get('ext', {}).get('identifier')}
        if set(rows) != {'006', '006.001'}:
            pytest.fail('identifier set changed')
        versions.append(rows)
    a, b = (v[field] for v in versions)
    if a.get('label_raw') != b.get('label_raw'):
        pytest.fail('label changed')
    if not b.get('provision_key') and not b['ext'].get('identity_pending'):
        pytest.fail('missing identity disposition')
    assert a.get('provision_key') == b.get('provision_key')
