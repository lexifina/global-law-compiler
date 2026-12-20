"""B1 spot nodes of the ce7d3d0 draw (FLAG-10264..10268), from the held Belgian texts.

Each excerpt is shortened from the held text.md named in the test; the checks are the
same cut points the verifier found wrong (provision ends, kind of the rest)."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace


def nodes(text):
    from compiler.frontends.multilang.adapter import _be_text
    data = text.encode()
    keys = SimpleNamespace(node_key=lambda tree, path: str(path))
    ns = _be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                  {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                  {'_seen': {}}, keys, Counter())
    return [(n['kind'], (n.get('ext') or {}).get('label_key'), (n.get('ext') or {}).get('scope'),
             data[s:e].decode()) for n in ns for _, s, e, _ in n['segments']]


def test_annex_n_articles_1972083101():
    # arrete/justel/1972/1972083101: annex articles 1N..22N are separate provisions
    t = ("Article 1. Le Règlement d'ordre intérieur annexé est approuvé.\n\n"
         "Art. 2. Le présent arrêté entre en vigueur ce jour.\n\nANNEXE\n\n"
         "Art. N. Règlement d'ordre intérieur.\n\n"
         "Art. 1N. Le comité de gestion se compose de membres.\n\n"
         "Art. 2N. Le fonctionnaire dirigeant assiste aux séances.\n\n"
         "Art. 21N.Conformément à l'article 3, le comité délibère.")
    ann = [(k, b) for kd, k, sc, b in nodes(t) if kd == 'provision' and sc and sc[0].startswith('ann:')]
    assert [k for k, _ in ann] == ['n', '1n', '2n', '21n']
    assert ann[1][1] == 'Art. 1N. Le comité de gestion se compose de membres.'


def test_inserted_article_57ter_2019011798():
    # arrete/brussels-capital/2019/2019011798: the inserted article is quoted text of art. 1
    t = ("Article 1er. Le Titre III du même arrêté est complété par l'article suivant :\n\n"
         "Art. 57ter. Le chapitre Ier s'applique aux demandes visées au \"1°\" et au \"2°\".\n\n"
         "Art. 2. Le présent arrêté entre en vigueur le jour de sa publication.")
    rows = [(k, sc) for kd, k, sc, _ in nodes(t) if kd == 'provision']
    assert rows == [('1', None), ('57ter', ['art:1', 'quote:_1']), ('2', None)]


def test_section_title_after_quote_2010201991():
    # loi/chancellerie-premier-ministre/2010/2010201991 @55913
    t = ("Art. 58. L'article 22 de la même loi est complété par un alinéa rédigé comme suit : "
         "« Par dérogation, exercer l'activité visée à l'alinéa 1er. » Section 2. - Modifications "
         "de la loi du 19 juillet 1991 organisant la\n\nprofession de détective privé\n\n"
         "Art. 59. L'article 2 de la loi du 19 juillet 1991 est complété.")
    out = nodes(t)
    p58 = [b for kd, k, _, b in out if k == '58'][0]
    assert p58.endswith("l'alinéa 1er. »")
    # the title wraps onto the next line; both lines are the one heading (as at 55913..56015)
    assert ('heading', None, None, "Section 2. - Modifications de la loi du 19 juillet 1991 organisant la"
            "\n\nprofession de détective privé") in out
    assert not any('détective privé' in b for kd, _, _, b in out if kd == 'provision' and not b.startswith('Art. 59.'))


def test_promulgation_after_last_article_2014029384():
    # decret/french-community/2014/2014029384 @52393
    t = ("Art. 67. Le présent décret entre en vigueur à une date fixée par le Gouvernement.\n\n"
         "Promulguons le présent décret, ordonnons qu'il soit publié au Moniteur belge.\n\n"
         "Bruxelles, le 3 avril 2014.\n\nSession 2013-2014. Documents du Parlement.")
    out = nodes(t)
    assert [b for kd, k, _, b in out if k == '67'] == [
        "Art. 67. Le présent décret entre en vigueur à une date fixée par le Gouvernement."]
    assert out[-1][0] == 'signature' and out[-1][3].startswith('Promulguons')


def test_report_quote_returns_to_prose_2007003439():
    # arrete/finances/2007/2007003439 @4171 and @8105
    t = ("RAPPORT AU ROI\n\nSire,\n\nCet article est libellé comme suit : «\n\n"
         "Art. 13. § 1er. Le Roi peut prescrire toutes mesures.\n\n"
         "Le Roi saisira les Chambres législatives par application de l'alinéa 1er. » "
         "L'article 1er du présent arrêté fixe la date d'entrée en vigueur.\n\n"
         "Nous avons arrêté et arrêtons :\n\n"
         "Article 1er.L'article 31 de la loi-programme entre en vigueur le 1er octobre 2007.")
    out = nodes(t)
    p13 = [(sc, b) for kd, k, sc, b in out if k == '13']
    assert p13 and p13[0][0] == ['rpt:1'] and p13[0][1].endswith("de l'alinéa 1er. »")
    rest = [kd for kd, k, _, b in out if b.startswith("L'article 1er du présent")]
    assert rest == ['enacting_words']
    assert [k for kd, k, sc, _ in out if kd == 'provision' and not sc] == ['1']
