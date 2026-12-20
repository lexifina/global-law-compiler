"""Cross-script language evidence at the multilingual frontend boundary."""
import unittest
import unicodedata as ud
import importlib.util

if importlib.util.find_spec('compiler') and importlib.util.find_spec('compiler.frontends') and importlib.util.find_spec('compiler.frontends.multilang'):
    from compiler.frontends.multilang import lang
else:
    lang = None


@unittest.skipIf(lang is None, 'multilingual frontend not installed')
class LanguageEvidence(unittest.TestCase):
    def test_complete_tag(self):
        for tag in ('fr', 'de-Latn', 'nl-BE', 'it-Latn-CH', 'rm', 'und', 'ar-001'):
            with self.subTest(tag=tag):
                self.assertTrue(lang.valid_tag(tag))
                self.assertFalse(lang.valid_tag(tag + '\n'))

    def test_equal_spelling(self):
        for s in ('Il a été abrogé.', 'È abrogata.', 'für die Bürger', 'être ou ne pas être'):
            with self.subTest(s=s):
                self.assertEqual(lang.effective(s, 'nl', ['de', 'fr', 'it', 'nl']),
                                 lang.effective(ud.normalize('NFD', s), 'nl', ['de', 'fr', 'it', 'nl']))

    def test_equivalent_detection(self):
        for s in ('Il a été abrogé.', 'È abrogata.', 'für die Bürger', 'être ou ne pas être'):
            with self.subTest(s=s):
                langs = ['de', 'fr', 'it', 'nl']
                self.assertEqual(lang.detect(s, langs)[0], lang.detect(ud.normalize('NFD', s), langs)[0])
