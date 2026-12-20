"""One-rule publications and short amendments: keep the printed address and credit lines."""
import pytest

from .test_verify3_fdb1c89 import _lay, _owner
from .test_repoact import all_pass, bundle, rec

CT = ('# 22-27-A7\n\nRegulations of Connecticut State Agencies\n\n'
      '## Sec. 22-27-A7. No fee\n\nThe fee shall not apply.\n\n'
      '(Adopted effective March 9, 1999; Amended August 3, 2022 )\n')
KS = ('# Fees.\n\nKansas Administrative Regulations\n\nBoard\n\nArticle 72.—Naturopathy\n\n'
      '100-72-1. Fees.\n\nThe following fees shall be collected.\n\n'
      '(Authorized by K.S.A. 65-7203 ; implementing K.S.A. 65-7207 ; effective Oct. 16, 2008.)\n')
KY = ('# 201 KAR 4:030. Authority after licensure.\n\nShown in Emergency Regulations\n\n'
      'Shown for Amendments\n\nActual Regulation Body\n\n# 201 KAR 4:030. Authority after licensure.\n\n'
      '## RELATES TO:\n\nNot available\n\n## STATUTORY AUTHORITY:\n\nNot available\n\n'
      '## NECESSITY, FUNCTION, AND CONFORMITY:\n\nNot available\n\n## Section 1.\n\nNot available\n\n'
      'History\n\nAddendum\n\nForms (Trailing Info)\n')
FI = ('1307/2021 Laki lain muuttamisesta\n\nEduskunnan päätöksen mukaisesti muutetaan seuraavasti:\n\n'
      '## 8 luku Vanhentumisesta\n\n### 12 § Aika\n\nA.\n\n### 12 b § Ehto\n\nB.\n\n'
      'Helsingissä 22.12.2021\n\nTasavallan Presidentti A. B.\n')
LB = ('# مرسوم\n\nان المجلس الشرعي يقرر:\n\n## مادة 1\n\nالمتن\n\n---\n\nمفتي الجمهورية اللبنانية\n')


@pytest.mark.parametrize('src, key, label, tail, typ', [
    (CT, 'sec:22-27-a7', 'Sec. 22-27-A7.', '(Adopted', 'note'),
    (CT.replace('(Adopted effective', '(Effective'), 'sec:22-27-a7', 'Sec. 22-27-A7.', '(Effective', 'note'),
    (CT.replace('(Adopted effective March 9, 1999; Amended August 3, 2022 )',
                'Notes: For 2014 repeal, see Sec. 54 of Public Act 14-187. (June 11, 2014)'),
     'sec:22-27-a7', 'Sec. 22-27-A7.', 'Notes:', 'note'),
    (KS, 'reg:100-72-1', '100-72-1.', '(Authorized by', 'note'),
    (KY, 'sec:1', 'Section 1.', 'History', 'note'),
    (LB, 'art:1', 'مادة 1', 'مفتي', 'furniture'),
    (LB.replace('ان المجلس الشرعي يقرر:\n\n', ''), 'art:1', 'مادة 1', 'مفتي', 'furniture'),
    (FI, 'par:12b', '12 b §', 'Helsingissä', 'furniture'),
    (FI.replace('## 8 luku Vanhentumisesta\n\n### 12 § Aika\n\nA.\n\n', '').replace('Helsingissä 22.12.2021',
        'Naantalissa ja Helsingissä 4.7.2025'), 'par:12b', '12 b §', 'Naantalissa', 'furniture'),
])
def test_display_witnesses(src, key, label, tail, typ):
    data = src.encode()
    b, _ = bundle([(rec('display'), data)])
    all_pass(b)
    ns = list(b.rows('node'))
    provs = [n for n in ns if n['kind'] == 'provision']
    assert provs[-1]['ext']['path'] == [key]
    assert provs[-1]['label_raw'] == label
    assert any(n['kind'] == typ and tail.encode() in data[a:z] for n in ns for _, a, z, _ in n['segments'])
    heads = [data[a:z].decode() for n in ns if n['kind'] == 'heading' for _, a, z, _ in n['segments']]
    if src == FI:
        assert provs[0]['ext']['path'] == ['par:12']
        assert '## 8 luku Vanhentumisesta' in heads
    if src == KS:
        assert 'Article 72.—Naturopathy' in heads
    if src == KY:
        assert not any(n['kind'] == 'division' for n in ns)


@pytest.mark.parametrize('src', [CT.replace('# 22-27-A7', '# 22-27-A9'),
                                 KS.replace('Article 72', 'Article 71'),
                                 KY.replace('Actual Regulation Body', 'Referenced provision'),
                                 FI.replace('muutetaan seuraavasti:', 'Esimerkki:'),
                                 LB.replace('ان المجلس الشرعي يقرر:', '«')])
def test_no_witness(src):
    _, cs = _lay(src)
    assert cs[0]['path'] == ['text']


def test_effective_is_not_enough():
    lines, cs = _lay(CT.replace('(Adopted effective March 9, 1999; Amended August 3, 2022 )',
                                '(Effective on payment of the fee.)'))
    assert _owner(lines, cs, '(Effective')[0][0] == 'provision'


def test_fi_commencement_and_record():
    text = FI.replace('Helsingissä', 'Tämä laki tulee voimaan 1 päivänä tammikuuta 2022.\n\n'
                      'HE 123/2021\n\nLaVM 11/2021\n\nEV 169/2021\n\nHelsingissä')
    lines, cs = _lay(text)
    assert _owner(lines, cs, 'Tämä') == [('provision', ['body'])]
    for p in ('HE', 'LaVM', 'EV'):
        assert _owner(lines, cs, p)[0][0] == 'note'
    b, _ = bundle([(rec('display'), text.encode())])
    all_pass(b)


def test_no_date_inside_attachment():
    lines, cs = _lay(FI + '\n### Liite 1\n\nAppendix\n')
    assert _owner(lines, cs, 'Appendix')[0][0] != 'furniture'


def test_display_after_front_matter():
    lines, cs = _lay('---\ntitle: Example\n---\n\n' + LB)
    assert _owner(lines, cs, '## مادة') == [('provision', ['art:1'])]


def test_dotted_paragraph_and_date():
    lines, cs = _lay(FI.replace('12 b § Ehto', '12 b §.').replace('22.12.2021', '7 päivänä joulukuuta 1962.'))
    assert _owner(lines, cs, '### 12 b') == [('provision', ['par:12b'])]
    assert _owner(lines, cs, 'Helsingissä')[0][0] == 'furniture'


@pytest.mark.parametrize('prefix,art,raw,key', [
    ('Department—\n\nDivision', '72', '100-72-1.', '100-72-1'),
    ('Board', '72b', '100-72b-1a.', '100-72b-1a'),
    ('Board', '72', '100 -72-1x .', '100-72-1x'),
    ('Board', '72', '100-72‑1.', '100-72-1'),
    ('Board', '72', '100-72- 1.', '100-72-1'),
    ('Board', '72', '100-72-1.', '100-72-1'),
])
def test_ks_variants(prefix, art, raw, key):
    t = KS.replace('Board', prefix).replace('Article 72', 'Article ' + art).replace('100-72-1.', raw)
    _, cs = _lay(t)
    assert cs[1]['path'] == ['reg:' + key]
    assert cs[1]['label_raw'] == raw and cs[1]['context'] == ['art:' + art]
    assert cs[2]['path'] == ['note:history']
    b, _ = bundle([(rec('display'), t.encode())])
    all_pass(b)


@pytest.mark.parametrize('echo', ['100-72-1.', '100-72-1', '100-72-1. Fees. Each agency shall file.'])
def test_ks_display_and_echo(echo):
    bare = len(echo) <= 10
    t = KS.replace('The following fees shall be collected.', echo)
    if bare:
        t = t.replace('# Fees.', '# Transferred\n.').replace('Fees.', 'Transferred.').replace(
            '2008.)', '2008 to K.A.R. 9-15-1 .)')
    _, cs = _lay(t)
    assert [c['path'][0] for c in cs] == ['note:publisher', 'reg:100-72-1', 'note:history']
    b, _ = bundle([(rec('display'), t.encode())])
    all_pass(b)


def test_ks_two_addresses():
    _, cs = _lay(KS.replace('The following fees', '100-72-2. The following fees'))
    assert cs[0]['path'] == ['text']


@pytest.mark.parametrize('destination', ['agency 66', '36-27-3'])
def test_ks_transfer_notice(destination):
    t = KS.replace('Board', '## Department').replace('Article 72', '## Article 72')
    _, cs = _lay(t.replace('2008.)', f'2008 to {destination}.)'))
    assert [c['path'][0] for c in cs] == ['note:publisher', 'reg:100-72-1', 'note:history']
