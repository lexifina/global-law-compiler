"""Same anonymous placeholder and legal locator in one or two opinions."""
import unittest
from test_global_printed_id import frontend


HEADS = (
    ('de-bverfg', 'Sondervotum', '§ 12 BGB'),
    ('br-stf', 'VOTO VENCIDO', 'art. 12'),
    ('pt-tc', 'Declaração de voto', 'artigo 12.º'),
    ('cz-us', 'Odlišné stanovisko', '§ 12'),
    ('hr-usrh', 'Izdvojeno mišljenje', 'čl. 12.'),
    ('pl-tk', 'Zdanie odrębne sędziego', 'art. 12'),
)


class MaskedOpinions(unittest.TestCase):
    def test_roles(self):
        fam = frontend('courts.families')
        jx = frontend('courts.families.jx')
        for court, head, loc in HEADS:
            for mask in ('[…]', 'X.________', '[anonimizado]', 'A. B.'):
                for count in (1, 2):
                    with self.subTest(court=court, mask=mask, count=count):
                        part = head + '\n' + mask + ': ' + loc + '\n'
                        text = '1. ' + mask + '\n\n' + part * count
                        got = jx.extract(text, fam.family(court))
                        nodes = got['nodes']
                        opinions = [i for i, n in enumerate(nodes) if n['kind'] == 'opinion']
                        self.assertEqual(len(opinions), count)
                        self.assertEqual([text[nodes[i]['start']:nodes[i]['end']].strip()
                                          for i in opinions], [part.strip()] * count)
                        self.assertEqual([c['node'] for c in got['citations']
                                          if c['type'] == 'leg'], opinions)
