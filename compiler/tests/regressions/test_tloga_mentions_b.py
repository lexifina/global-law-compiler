"""A party mentioning legislation does not establish the basis of a judgment."""
from compiler.frontends.p6courts import cites


def test_mentions():
    for court,text in [('fr-cass','Le demandeur mentionne l’article 2 du code civil.'),
                       ('pl-nsa','Strona powołuje art. 2 k.c.'),
                       ('de-bverwg','Die Partei erwähnt § 2 BGB.'),
                       ('nl-hr','De partij noemt artikel 6:162 BW.')]:
        assert [r[2] for r in cites.find(court,text)] == ['citation']


def test_final_stop():
    for court in ('fr-cass','pl-nsa','de-bverwg','nl-hr'):
        text='ECLI:EU:C:2024:AB.CD.'
        assert cites.find(court,text)==[(0,len(text)-1,'citation','decision','ecli')]
