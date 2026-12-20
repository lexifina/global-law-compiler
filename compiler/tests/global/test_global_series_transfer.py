"""Range of the printed list only, not resolution or attachment of titles."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


LISTS = (
    ('FR J1', 'ARTICLES 821,890,892,893,899', ' ET SUIVANTS DU CODE RURAL'),
    ('FR J2', 'articles 2,3,4,5 et 6', ' du décret'),
    ('CF', 'articles 13,12 et 17', '.'),
    ('African Union', 'Articles 5,6,12, 13, 20', '.'),
    ('EFTA', 'Articles 11 , 12', '.'),
    ('UEMOA', 'Articles 37\net 38', '.'),
    ('Pacific', 'articles       4,       5    et    6', '.'),
    ('MG', 'articles 103, 106,107,109,111,118,122,125,126,127, 135et 137', '.'),
    ('MR decree', 'articles 7,11, 12, 19et 21', ' du présent décret'),
    ('MR lead', 'articles 13,14,15,16,17,18 ,19,20,21,22,23, 24, 25, 26, 27et 28',
     'ci-après :\n\nArticle 13 :'),
    ('MR title', 'articles 1,3, 4, 5 et 7', 'du décret'),
    ('MR act', 'articles 58,60,61,70,71,72,73,74,75,76,77,78,79, 82, 168, 174 et 188',
     'de la loi'),
)


class Transfer(unittest.TestCase):
    def check(self, scan):
        for label, target, after in LISTS:
            with self.subTest(scope=label):
                prefix = 'Vu : '
                t = prefix + target + after
                self.assertTrue(any(i == len(prefix) and j >= i + len(target)
                                    for i, j in scan(t)))

    @known("FLAG-40204")
    def test_family(self):
        jx = frontend('courts.families.jx')
        fr = frontend('courts.families.fam_fr')
        self.check(lambda t: [(x['start'], x['end'])
                              for x in jx.citations(t, fr.leg, fr.case)])

    def test_pilot_projection(self):
        p = frontend('p6courts.cites')
        self.check(lambda t: [(i, j) for i, j, _, role, _ in p.find('fr-cass', t)
                              if role == 'legislation'])
