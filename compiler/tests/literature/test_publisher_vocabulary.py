"""FLAG-30118: native, foreign and restored default vocabularies."""
import unittest

try:
    from compiler.frontends.publisher.adapter import scan, kind_of, Ctx, PROFILES
except ModuleNotFoundError as error:
    if error.name != 'compiler.frontends.publisher':
        raise
    PROFILES = None


@unittest.skipIf(PROFILES is None, 'requires publisher branch')
class Vocabulary(unittest.TestCase):
    def check_units(self, profile, data):
        elements, _ = scan(data)
        ctx = Ctx(PROFILES[profile], data, elements)
        self.assertEqual([e.attrs.get('id') for e in elements
                          if kind_of(ctx, e) == ('node', 'provision')], ['a', 'c'])

    def test_uslm(self):
        self.check_units('uslm', b'<courtRules xmlns="http://xml.house.gov/schemas/uslm/1.0">'
                         b'<courtRule id="a"/><courtRule xmlns="urn:other" id="b"/>'
                         b'<courtRule id="c"/></courtRules>')

    def test_gii(self):
        content = b'<metadaten><enbez>1</enbez></metadaten></norm>'
        self.check_units('gii', b'<dokumente><norm id="a">' + content +
                         b'<norm xmlns="urn:other" id="b">' + content +
                         b'<norm id="c">' + content + b'</dokumente>')
