"""Published language paths must preserve the evidence in the twins registry."""
import unittest


class AuthenticPaths(unittest.TestCase):
    def test_constitution(self):
        from compiler.frontends.multilang import corpus as c
        from compiler.frontends.multilang import twins

        for folder, lang in [("constitution", "fr"), ("grondwet", "nl"), ("verfassung", "de")]:
            with self.subTest(folder=folder):
                act = c.act_of("BE", folder + "/art-189.md")
                self.assertEqual(twins.authentic("BE", "constitution", lang), "authentic")
                self.assertEqual(c.authentic("BE", act, lang), "authentic")

    def test_scope(self):
        from compiler.frontends.multilang import corpus as c

        self.assertEqual(c.authentic("BE", "wetboek/strafwetboek", "nl"), "unknown")
        self.assertEqual(c.authentic("CH", "101", "rm"), "unknown")
        self.assertEqual(c.authentic("CH", "101", "it"), "authentic")
