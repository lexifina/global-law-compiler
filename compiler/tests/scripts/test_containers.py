"""A structured annex owns its text only via its children. A flat one stays a leaf."""
import pytest

from compiler.frontends.scripts import b1


def index(gid, text):
    data = text.encode()
    digest = b1.sha(data)
    out = {'tree': []}
    marks = b1.read_marks(gid, data)
    rec = dict(gid=gid, unit='n:xx', act=1, file='x.md')
    b1.nodes(out, 't:' + '1' * 64, data, digest, marks, rec, 'w:x')
    return b1.checks.Index(b1.Bundle(manifest={}, tables=out, blobs={digest: data}))


@pytest.mark.parametrize('gid,title', [('ru-Cyrl/1', 'Приложение № 1'),
                                        ('ky-Cyrl/1', 'Приложение № 2')])
@pytest.mark.parametrize('items', ['', '1. Метод.\n2. Порядок.\n'])
def test_container(gid, title, items):
    before = '# Документ\n\n1. Утвердить.\n\n'
    ix = index(gid, before + title + '\nПРАВИЛА\n\n' + items)
    ann, = [n for n in ix.nodes if n['kind'] == 'annex']
    assert b1.checks.c02_roles(ix)['ok']
    assert b1.checks.c02_content_model(ix)['ok']
    children = ix.children.get(ann['node_key'], [])
    if not items:
        assert not children
        return
    assert [c['kind'] for c in children] == ['heading', 'paragraph', 'paragraph']
    assert [c.get('label_raw') for c in children[1:]] == ['1.', '2.']
    assert not ix.own_words(ann).strip()
    s, e = children[0]['segments'][0][1:3]
    assert s == len(before.encode()) and e == s + len((title + '\nПРАВИЛА\n\n').encode())


@pytest.mark.parametrize('prefix', ['', '## '])
@pytest.mark.parametrize('line,expect', [('Член.27', True), ('Член. 27', True),
                                         ('За Член.27', False), ('Член.27 од Законот', False),
                                         ('Член.19', False)])
def test_numbered_gap(prefix, line, expect):
    text = '# Закон\n\n' + ''.join(prefix + h + '\nТекст.\n' for h in ('Член 26', line, 'Член 28'))
    ix = index('mk-Cyrl/1', text)
    arts = [n for n in ix.nodes if n['kind'] == 'provision']
    assert [a['ext']['label'] for a in arts] == (['26', '27', '28'] if expect else ['26', '28'])
    if expect:
        assert arts[1]['label_raw'] == line


def test_repeated_dot_ambiguous():
    ix = index('mk-Cyrl/1', 'Член 26\nТекст.\nЧлен.27\nЧлен.27\nЧлен 28\nТекст.')
    assert [a['ext']['label'] for a in ix.nodes if a['kind'] == 'provision'] == ['26', '28']


@pytest.mark.parametrize('formula,expected', [
    ('Signé à Rabat, le 15 mars.', True),
    ('Fait à Tunis le 15 mars.', True),
    ('Fait à Alger, le Aouel Joumada.', True),
    ('Je certifie que le texte discuté à Alger le 20 est conforme.', False),
    ('Fait à Alger, le 10 ' + 'x' * 400, False),
])
def test_formula(formula, expected):
    data = ('Art. 2. — Texte.\n' + formula + '\n').encode()
    marks = b1.read_marks('ar-Arab/1', data, '2:dz-test')
    assert any(lab.kind == 'signature' for a, b, lab in marks) is expected
