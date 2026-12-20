"""FLAG-10339: a printed anchor is not an inferred ordinal."""
import hashlib
import os
from pathlib import Path
import re

import pytest


@pytest.fixture(scope='module')
def at():
    sample = os.getenv('P9_BE_EF16035')
    if not sample:
        pytest.skip('set P9_BE_EF16035 to be/trees or be/rerun/trees')
    root = Path(sample).absolute() / 'blobs'
    for d in [*reversed(root.parents), root]:
        if d.name == '..' or d.is_symlink() or (d / 'SEALED.md').exists():
            pytest.skip('requires direct unsealed trees')
    adapter = pytest.importorskip('compiler.frontends.multilang.adapter')
    keys = pytest.importorskip('glcv.keys')

    def read(digest, path, start, visible, *, owners=False, rows=False):
        blob = root / digest
        assert not blob.is_symlink()
        raw = blob.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        text = adapter.as_text(raw)[start:].decode().splitlines()[0]
        assert re.sub('<[^>]*>', '', text).startswith(visible)
        out = {}
        adapter.emit(out, 'BE', path, raw, keys, 'test', path.rsplit('/', 1)[0])
        if rows:
            return out['node']
        if owners:
            return [n for n in out['node'] if n['kind'] == 'provision'
                    and any(a < start < b for _, a, b, *_ in n['segments'])]
        node, = [n for n in out['node'] if n['kind'] == 'provision' and n['segments'][0][1] == start]
        return node
    return read


@pytest.mark.xfail(reason='FLAG-10339 printed through markup', strict=False)
@pytest.mark.parametrize('digest,act,start,visible,num', [
    ('39dc4303fc9c856d3b672f32fc62fae83fe6ac824e2de7596eb04f36ea847b7c',
     'accord/affaires-etrangeres-commerce-exterieur-cooperati/2023/2025A05489', 0, 'Article 1er', '1'),
    ('be35c3bac329fa10276b81811553ae25afb53fd751482c1ba7cfdb2827e78034',
     'arrete/sante-publique-securite-chaine-alimentaire-envir/2023/2023042642', 5327, 'Art. 5/1', None),
    ('987aa8cbbb373594b70cd3ab517b301eecf7a5ea1cb7fb295299eeb43af20ffe',
     'loi/sante-publique-securite-chaine-alimentaire-envir/2024/2024003986', 348, 'Art.  2.', '2'),
])
def test_marked(at, digest, act, start, visible, num):
    n = at(digest, act + '/text.md', start, visible)
    assert n['label_source'] in ('text', 'publisher_markup')
    assert ' '.join(n['label_raw'].rstrip('.').split()) == ' '.join(visible.rstrip('.').split())
    if num:
        assert n['ext']['label_key'] == num


@pytest.mark.xfail(reason='FLAG-10339 explicit file label', strict=False)
def test_file(at):
    n = at('1c97cfa1c34a9f84c113d8548f7ef8d890163517ee14df3e0db5ae5f71fedcba',
           'verfassung/art-005.md', 0, 'Die Wallonische Region')
    assert n['label_source'] == 'file_name' and '005' in n['label_raw']


def test_letter_key(at):
    n = at('39dc4303fc9c856d3b672f32fc62fae83fe6ac824e2de7596eb04f36ea847b7c',
           'accord/affaires-etrangeres-commerce-exterieur-cooperati/2023/2025A05489/text.md',
           16262, 'Art. N.')
    assert n['ext']['label_key'] == 'n'


@pytest.mark.xfail(reason='FLAG-10342 dotted budget articles', strict=False)
@pytest.mark.parametrize('start,num', [(102234, '2.16.2'), (103397, '2.16.3'), (123954, '2.16.25')])
def test_dotted_budget_articles(at, start, num):
    """FLAG-10342: printed siblings are not body text of Art 2.16.1."""
    n = at('bc9dd7593e6cb384b767f8e3e91827c12ae06e0f3896952235c99ed986da4485',
           'loi/strategie-appui/2022/2022043150/text.md', start, 'Art ' + num + ' ')
    assert n['ext']['label_key'] == num


@pytest.mark.xfail(reason='FLAG-10343 article followed by first subclause', strict=False)
@pytest.mark.parametrize('start,num', [(4941, '4'), (13324, '5'), (18373, '9')])
def test_annex_subclause(at, start, num):
    n = at('43228aa8c1a535eafa1751a3c576ce534d5453d495609606e995f49a7aafd532',
           'arrete/french-community/2003/2003029437/text.md', start,
           f'Art. {num}. {num}.1.')
    assert n['ext']['label_key'] == num
    assert n['label_raw'].rstrip('.') == 'Art. ' + num


@pytest.mark.xfail(reason='FLAG-10344 trailing division', strict=False)
@pytest.mark.parametrize('digest,path,start,visible', [
    ('b5666b6ebdffae7560e1e53c52f1b23c75cb28b7b4152651d32b8e3a98f3bcbb',
     'arrete/affaires-sociales-sante-publique-environnement-e/1999/1999022113/text.md', 21470, 'Section'),
    ('d90d937a31a31d2bd0a1f85f727ab0ba8bfcc0bcdca2deec18054460940e2260',
     'arrete/communaute-germanophone/2006/2006033067/text.md', 4714, 'CHAPITRE'),
    ('f2063faef26da14e827e153fb67390efd7ab57e235b4e7432544eaa904c7571f',
     'arrete/communaute-germanophone/2008/2008033033/text.md', 18825, 'CHAPITRE'),
    ('d27dd7ba0c2efd57d5f053f2df3f920175107a6adf52ce0164c93fee3f7bfeb6',
     'arrete/communications/1997/1997014136/text.md', 10677, 'CHAPITRE'),
    ('baed8ce4d877ae2bcd32719e1e2334d175de627d200dbb5d23a85459fdc384ff',
     'arrete/communications/2001/2001014004/text.md', 144729, 'Section'),
    ('60f53c667c659f31ceaf55ce1311f47b5144799b4383a05448dd98c1a95ceee4',
     'arrete/emploi-travail-concertation-sociale-securite-soc/2007/2007200858/text.md', 39991, 'CHAPITRE'),
    ('0b9e74a22be1a9b17dd069997f7400e7626082e9fb9fecf0dad7558161b98132',
     'arrete/emploi-travail-concertation-sociale/2004/2004202560/text.md', 4166, 'CHAPITRE'),
    ('524cc41078683277b166499ab4bd1276f5898f9e88050cd7d2e99f12d87febc7',
     'arrete/emploi-travail-concertation-sociale/2011/2011012011/text.md', 19824, 'CHAPITRE'),
    ('b8dbcfe4ef2430b7633e43f744c7285d650bba0d8058a0ad9ca8b4858fe885bd',
     'arrete/emploi-travail-concertation-sociale/2014/2014200091/text.md', 41707, 'Section'),
    ('d349e4ccebf23d53725ace697fb70cee1e68965b4b1ee5b6181ddc6c25a13d77',
     'arrete/emploi-travail-concertation-sociale/2017/2017011571/text.md', 83246, 'CHAPITRE'),
    ('ac02f8443cd9c62722f818a1ebd06aaaffbf0ca98eee0d365cf5f099ab83fcac',
     'arrete/emploi-travail/1998/1998012394/text.md', 5397, 'Section'),
    ('5bdc9359fd4edeb70c7acfe5adbf4e2149eb7fb395ac9328df060e970f083f04',
     'arrete/finances/1997/1997003366/text.md', 10734, 'CHAPITRE'),
    ('1b3041d147f1b6e405ba334c4cd36307b6fbbeb1c4d9af5f536a4152e047b73c',
     'arrete/french-community/1998/1998029548/text.md', 9181, 'Section'),
    ('f001241b8959b63ca21e39cbd8cddab393847a68d8999db3caca8e0cad97d97d',
     'arrete/french-community/2021/2021040193/text.md', 2312, 'CHAPITRE'),
])
def test_division_ownership(at, digest, path, start, visible):
    owners = at(digest, path, start, visible, owners=True)
    assert not owners
    nodes = at(digest, path, start, visible, rows=True)
    assert any(n['kind'] == 'heading' and seg[1] == start
               for n in nodes for seg in n.get('segments', []))


@pytest.mark.parametrize('digest,path,start,visible', [
    ('53842f95b47ebd1896b2d2932b97bf9f89f89143140b3a193cf1ba92c6e69ade',
     'arrete/autorite-flamande/2016/2017020161/text.md', 5816, 'Hoofdstuk'),
    ('53842f95b47ebd1896b2d2932b97bf9f89f89143140b3a193cf1ba92c6e69ade',
     'arrete/autorite-flamande/2016/2017020161/text.md', 38861, 'Afdeling'),
    ('d3c7a24bdfa5b002f95cec567c0141ad9fa529f4f8e2dbced6aa4324554fc015',
     'arrete/emploi-travail/1998/1998012202/text.md', 27639, 'Titre'),
])
def test_prose_ownership(at, digest, path, start, visible):
    owners = at(digest, path, start, visible, owners=True)
    assert len(owners) == 1


@pytest.mark.xfail(reason='FLAG-10345–10347 packed annex boundaries', strict=False)
@pytest.mark.parametrize('digest,path,start,visible,kind', [
    ('19ed0dfcac66aeb93c8fa520b21c1f33f2dc09fdcd66d6eb3267f31e58b752b7',
     'arrete/emploi-travail-concertation-sociale/2003/2003012427/text.md', 11411, 'La Ministre', 'annex'),
    ('19ed0dfcac66aeb93c8fa520b21c1f33f2dc09fdcd66d6eb3267f31e58b752b7',
     'arrete/emploi-travail-concertation-sociale/2003/2003012427/text.md', 11999, 'Vu pour', 'heading'),
    ('d170ebbe23a4825caea52051aaabde51b2cb50c8e1c06b53ab3e03ea75620646',
     'arrete/justice/2001/2001009664/text.md', 2739, 'Préambule', 'annex'),
    ('d334a13c3301535311ffabe15958f942b9bbfe2af48215e5bef707a39d29d7bf',
     'arrete/interieur/2004/2003000934/text.md', 64495, 'Brüssel, den', 'provision'),
])
def test_packed_ownership(at, digest, path, start, visible, kind):
    nodes = at(digest, path, start, visible, rows=True)
    owners = [n for n in nodes if any(a <= start < b for _, a, b, *_ in n['segments'])]
    assert owners
    if visible == 'Préambule':
        assert any(n['kind'] == 'heading' and n['segments'][0][1] == start for n in owners)
    else:
        assert not any(n['kind'] == kind for n in owners)
        assert any(n["kind"] == "signature" for n in owners)


@pytest.mark.xfail(reason='FLAG-10344 packed articles in Book VI', strict=False)
@pytest.mark.parametrize('start,label', [
    (5348, 'Art. VI.1-5'),
    (8099, 'Art. VI.1-6'),
    (14378, 'Art. VI.1-13'),
    (17206, 'Art. VI.1-17'),
    (23374, 'Art. VI.1-23'),
    (28176, 'Art. VI.1-28'),
    (29264, 'Art. VI.1-29'),
    (31245, 'Art. VI.1-31'),
    (31953, 'Art. VI.1-32'),
    (38518, 'Art. VI.1-40'),
    (40679, 'Art. VI.1-43'),
    (41859, 'Art. VI.1-44'),
    (43644, 'Art. VI.1-46'),
    (44819, 'Art. VI.1-48'),
    (59421, 'Art. VI.2-6'),
    (61618, 'Art. VI.2-8'),
    (62799, 'Art. VI.2-10'),
    (64251, 'Art. VI.2-12'),
    (66845, 'Art. VI.2-14'),
    (69098, 'Art. VI.2-15'),
    (71179, 'Art. VI.3-3'),
    (71467, 'Art. VI.3-4'),
    (73683, 'Art. VI.3-6'),
    (81684, 'Art. VI.3-25'),
    (100274, 'Art. VI.3-47'),
    (107836, 'Art. VI.3-62'),
    (108033, 'Art. VI.3-63'),
    (109918, 'Art. VI.3-67'),
    (113235, 'Art. VI.4-2'),
    (123764, 'Art. VI.4-14'),
    (124074, 'Art. VI.4-15'),
    (125075, 'Art. VI.4-17'),
])
def test_book_vi(at, start, label):
    node = at('d349e4ccebf23d53725ace697fb70cee1e68965b4b1ee5b6181ddc6c25a13d77',
              'arrete/emploi-travail-concertation-sociale/2017/2017011571/text.md',
              start, label + '.-')
    assert node['label_raw'].rstrip('.- ') == label


def test_form_date_is_not_execution(at):
    """The blank form in the model annex is not an execution of the act."""
    start = 14725
    nodes = at('169f0a322e3cd69c7abc16d3cb0fa19ad18c1cb9615ce425dce6957b94c94ed4',
               'accord/brussels-capital/2014/2014A31304/text.md', start,
               'Fait à ........., le .../.../20...', rows=True)
    owners = {n['kind'] for n in nodes if any(a <= start < b for _, a, b, *_ in n['segments'])}
    assert owners & {'annex', 'provision', 'form'}
    assert 'signature' not in owners


@pytest.mark.xfail(reason='FLAG-10351 packed BE siblings and captions', strict=False)
@pytest.mark.parametrize('digest,path,start,visible,role', [
    ('22b6b828f967901a0b03309b108776ddb9ee317712bcc0229cc8e1a971a55743',
     'arrete/classes-moyennes-agriculture/1998/1998016155/text.md',
     6236, 'Distribution gratuite', 'division'),
    ('8c20fd394fe8c2d08f2b3dabf69a7c9ccda19486ad76aaa241c26e9faaa4bb63',
     'arrete/communaute-flamande/1998/1998035830/text.md',
     14299, 'Procédure', 'division'),
    ('ab30a8aef881f605de441d9de00a00832b2ca49dd2fbb591567a1e1a5dfdd79f',
     'arrete/communaute-germanophone/2008/2008033037/text.md',
     1227, 'Entrée en vigueur', 'division'),
    ('84693e636931c7d78465372d144171d8ffcb09275fcaa1908d964a4bf883bd31',
     'arrete/economie-pme-classes-moyennes-energie/2016/2016011029/text.md',
     54667, 'Article 30 Responsabilité La', 'provision'),
    ('84693e636931c7d78465372d144171d8ffcb09275fcaa1908d964a4bf883bd31',
     'arrete/economie-pme-classes-moyennes-energie/2016/2016011029/text.md',
     55005, 'PARTIE V. - Protection et pré', 'division'),
    ('84693e636931c7d78465372d144171d8ffcb09275fcaa1908d964a4bf883bd31',
     'arrete/economie-pme-classes-moyennes-energie/2016/2016011029/text.md',
     55061, 'Article 31 Protection et prés', 'provision'),
    ('4a14247761970f695c3244025af871160591c642748536bb8ee1ad472a31cbc6',
     'arrete/mobilite-transports/2016/2016014132/text.md',
     9972, 'Application', 'division'),
    ('54822b235bc41105ae0563b09d5f65de02fe4248dbb4ecde49be1d30e446d197',
     'autre/economie-pme-classes-moyennes-energie/2006/2006023306/text.md',
     372, "CHAPITRE Ier. - Champ d'applic", 'division'),
    ('6287d61d4032f80544374ad818baf12a16297264ba1feb7ed7cd93c0aa270be3',
     'decret/region-wallonne/2001/2001027238/text.md',
     279, 'CHAPITRE Ier. - Généralités', 'division'),
    ('23d829cfd7437634e12a7d61c5cba964e3dd246ea6ba2bc9c087fb0df63bb58a',
     'decret/wallonia-service/2016/2016205146/text.md',
     331, 'CHAPITRE Ier. - Définitions', 'division'),
    ('d6cacae069b4e6499df2f61d485070328764fc4e4fbabdb41bffe02c9511b7f2',
     'loi/affaires-etrangeres-commerce-exterieur-cooperati/2012/2013015024/text.md',
     3519, 'Article 2 Definitions For the', 'provision'),
    ('73fae6718316a9189eee9692d76932358d93351f7fa27dbacf21e0489db1d335',
     'loi/chancellerie-premier-ministre/2005/2005021182/text.md',
     204, 'TITRE Ier. - Disposition gén', 'division'),
    ('bfc0f986c00e1ca44d1756125737867fa956672ab5853d5875fad9b6a43a7c13',
     'loi/chancellerie-premier-ministre/2010/2010201991/text.md',
     244, 'TITRE 1er. - Disposition gén', 'division'),
    ('202b87af75618ca718baa3d51b6d74dea82674b001752766f7f4f348632424aa',
     'loi/mobilite-transports/2010/2010014128/text.md',
     284, 'TITRE 1er. - Dispositions gén', 'division'),
    ('4644071349e3bbae693369ec2abf9e22b91664cd5e93afc62e770985e8219754',
     'loi/mobilite-transports/2011/2011014073/text.md',
     288, 'CHAPITRE 1er. - Généralités', 'division'),
    ('eea1fb901e0bf67f59c5774d53ee4684176d7a056d5a4d7dc85f3c929e4f65a5',
     'reglement/cocof/2021/2021021202/text.md',
     957, "Article 2 Les crédits d'engag", 'provision'),
    ('1163a78b796f84eee615cab27ed9cfa7fb0ccf56772500bd471916a36e193f50',
     'arrete/mobilite-transports/2025/2025007996/text.md',
     114655, 'NOTA. Pour les citernes', 'note'),
    ('eea1fb901e0bf67f59c5774d53ee4684176d7a056d5a4d7dc85f3c929e4f65a5',
     'reglement/cocof/2021/2021021202/text.md',
     756, 'Article 1er', 'provision'),
])
def test_packed_boundary(at, digest, path, start, visible, role):
    nodes = at(digest, path, start, visible, rows=True)
    excluded = ('heading',) if role == 'note' else ('provision', 'note')
    owners = [n['kind'] for n in nodes if n['kind'] in excluded
              and any(a < start < b for _, a, b, *_ in n['segments'])]
    assert not owners, (path, start, owners)
    if role == 'provision':
        assert any(n['kind'] == role and n['segments'][0][1] == start for n in nodes)
