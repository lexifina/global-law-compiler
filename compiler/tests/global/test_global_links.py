"""Reference evidence and ambiguity controls, not a citation parser."""
import unittest
from compiler.ids import registry, crosswalk, spans, keys

class Links(unittest.TestCase):
    def test_shared_printed_address(self):
        for label in ['Article 27 (2)', 'section 167(4)(e)', 'มาตรา ๗', '第十二条', 'المادة ١٢']:
            with self.subTest(label=label):
                reg=registry.Registry()
                cw=crosswalk.Crosswalk(reg)
                targets=[]
                for scope in ('treaty','domestic'):
                    k=reg.mint('work','fixture',1)
                    targets.append(k)
                    cw.add_alias(crosswalk.alias(scope,'printed',label,k,{'scheme':'fixture','value':label},shared=True))
                self.assertEqual(len(set(targets)),2)
                result=cw.lookup('printed',label)
                self.assertEqual(result['outcome'],'ambiguous')
                self.assertEqual(set(result['targets']),set(targets))

    def test_quote_and_nested_reference(self):
        for label in ['Art. 2 bis','Dyrektywy 2006/112/WE','Article 30(2)','section 167(4)(e)','§ 82 (NZ)','第一条']:
            with self.subTest(label=label):
                s='§ ٢ «'+label+'» → '+label
                b=s.encode();h=keys.text_key(b)
                addresses=[]
                for a in (s.index(label),s.rindex(label)):
                    pair=spans.chars_to_bytes(b,a,a+len(label));addresses.append(pair)
                    self.assertEqual(spans.check_span((h,*pair),{h:b}),label.encode())
                self.assertLess(addresses[0][1],addresses[1][0])

if __name__=='__main__':unittest.main()
