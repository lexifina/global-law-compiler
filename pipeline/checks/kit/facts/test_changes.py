import unittest,json
from .recover import match
from .cleared import authorize,ALLOW
from .source import meta,verify
from .review import reviewed
from .batch import records,TABLES

class Recovery(unittest.TestCase):
    def test_strict(self):
        self.assertIsNone(match(['x x'],1,1,'x'))
        self.assertIsNone(match(['x','x'],1,2,'x'))
        self.assertEqual(match(['x','x'],2,2,'x'),(2,3,'bounded_exact'))
        self.assertEqual(match(['e\u0301'],1,1,'é'),(0,2,'canonical'))
        self.assertEqual(match(['**abc**','xyz'],1,2,'abc\nxyz'),(0,11,'markup'))
        self.assertIsNone(match(['a'],1,1,'a\nabc'))
        t='Source complete block here.'
        self.assertEqual(match([t],1,1,t+'\nextra')[2],'partial_eof')
        self.assertIsNone(match([t],1,1,t+'extra'))
        self.assertIsNone(match([t,'z'],1,1,t+'\nextra'))
        self.assertIsNone(match([t],1,1,t[:-1]+'?'))
    def test_proof(self):
        proofs=json.loads((TABLES/'inventory-extra-cleared.json').read_bytes())['proof']
        self.assertEqual({p['unit'] for p in proofs},set(ALLOW))
        for p in proofs:
            part,u=p['part'],p['unit'];m=meta(part,u)
            proof=authorize(part,u,m,['https://'+h if h!='-' else '' for h in p['hosts']])
            self.assertEqual(proof['sha256'],p['sha256']);self.assertEqual(proof['commit'],p['commit'])
            with self.assertRaises(AssertionError):authorize(part,u,m,['https://invalid.example'])
    def test_rows(self):
        for key in ('extra-cleared','recovered-discovery','recovered-constitutions'):
            prev=None;n=0
            for r in records(TABLES/(key+'.parquet')):
                if prev!=r['doc']:
                    prev=r['doc'];t,status=verify(prev);self.assertEqual(status,'verified')
                self.assertEqual(t[r['start']:r['end']],r['raw']);n+=1
            self.assertEqual(n,json.loads((TABLES/(key+'.json')).read_bytes())['counts']['facts'])

class Guards(unittest.TestCase):
    def test_identifiers(self):
        es=reviewed('artículo 149.1.29.ª y 149.1.6.ª, apartado 1.6.a','es')
        self.assertFalse(any(r['kind']=='date' for r in es))
        self.assertIn('1.6.a',[r['data'].get('label') for r in es])
        fr=reviewed('article 311-12 et article 50-0 C','fr')
        self.assertEqual([r['data']['label'] for r in fr if r['kind']=='reference'],['311-12','50-0 C'])
        for r in reviewed('KHK-703/89 md.','tr')+es+fr:
            if r['kind']=='number':self.assertIsNone(r['data']['value'])
        self.assertNotIn('D.LGS. 5',[r['raw'] for r in reviewed('D.LGS. 5 AGOSTO 2022, N. 136','it')])
        self.assertTrue(any(r['kind']=='date' for r in reviewed('01.01.2020','es')))
    def test_lists(self):
        for text,labels in [('المواد 7، 8، 18 والفقرة الأخيرة من المادة 21',['7','8','18','21']),('المادة 7، 8',['7'])]:
            rows=reviewed(text,'ar')
            self.assertEqual([r['data']['label'] for r in rows if r['kind']=='reference'],labels)
            self.assertTrue(all(r['raw']==text[r['start']:r['end']] for r in rows))
        rows=reviewed('中華民國九十八年十二月十五日，自九十八年十一月二十三日施行','zh')
        self.assertEqual([r['data']['calendar'] for r in rows if r['kind']=='date'],['minguo',None])
    def test_pairs(self):
        for t in ('tres coma cincuenta (3,50)','dos con cinco (2,5)'):
            rows=reviewed(t,'es');p=next(r for r in rows if r['kind']=='pair')
            self.assertIsNone(p['data']['word_value']);self.assertIn('possible_decimal_words',p['reasons'])
            self.assertTrue(all('different_printed_values' not in r['reasons'] for r in rows))
        for t,expected in (('three (30)',False),('three (3.00)',True)):
            p=next(r for r in reviewed(t) if r['kind']=='pair');self.assertEqual(p['data']['numeric_equal'],expected)
