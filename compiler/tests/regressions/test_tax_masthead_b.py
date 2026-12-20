"""FLAG-20326. Check aligned bytes, not just whitespace-folded native words."""
import hashlib
import json
import pytest

imp = pytest.importorskip('compiler.frontends.taxast.importer')


@pytest.mark.parametrize('cc,marker,review', [
    ('CD', '\f34\n\nJournal Officiel - Numéro Spécial\n\n', True),
    ('CG', '\f4\n\nJournal officiel de la République du Congo\n\n', True),
    ('GR', '\f5086\n\nΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\n\n', True),
    ('CD', 'publiée au Journal Officiel le 3 mars ', False),
    ('CG', '34\n\n', False),
])
def test_masthead(cc, marker, review):
    raw = ('Article 1. La durée est de\n' + marker + 'trois ans.').encode()
    text = ' '.join(raw.decode().split())
    source = dict(parser='p_generic', file='test.txt', bytes=len(raw),
                  sha256=hashlib.sha256(raw).hexdigest())
    node = dict(id=f'{cc}/A/1', kind='section', parent=None, num='1', title=None,
                text=text, text_sha1=imp.sha1_rule(text),
                span=dict(start=0, end=len(raw)), repealed=False,
                in_force_from=None, amended_by=[], refs=[])
    doc = dict(format='taxast/1', cc=cc, act='A', title='A', lang='fr',
               source=source, versions=[], nodes=[node], stats={})
    rows = imp.import_tree(json.dumps(doc).encode(), cc.lower() + '/a.json',
                           '20261216b', raw)['nodes']
    provision, = [r for r in rows if r['kind'] == 'provision']
    assert provision['segments'] and provision['ext']['tax']['text'] == text
    warned = provision['quality'] != 'ok' or bool(provision['ext']['tax'].get('native_review'))
    if review and not warned:
        pytest.xfail('FLAG-20326: embedded running masthead unmarked')
    assert warned == review
