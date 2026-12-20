"""FLAG-20291: legacy Dutch captions are procedure markers only on their own line."""
import unittest

from compiler.frontends.courts.families import family, jx


class ProcedureCaption(unittest.TestCase):
    def test_caption(self):
        stem = 'I. ONTSTAAN EN LOOP VAN '
        for court in ('nl-crvb', 'nl-rvs'):
            for suffix in ('HET GEDING', 'HET GEDING.', 'DE GEDINGEN', 'DE GEDINGEN.'):
                for tail in ('', ' in deze zaak.'):
                    with self.subTest(court=court, suffix=suffix, tail=tail):
                        text = 'Uitspraak\n\n' + stem + suffix + tail + '\n\nVerloop.\n\nII. MOTIVERING\n\nTekst.'
                        nodes = jx.extract(text, family(court))['nodes']
                        starts = [n['start'] for n in nodes if n['kind'] == 'procedure']
                        self.assertEqual(starts, [] if tail else [11])
