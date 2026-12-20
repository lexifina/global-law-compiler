import unittest
from frontends.common.line_coordinates import line_coordinates


class Coordinates(unittest.TestCase):
    def test_empty(self):
        for mode in ('lf','index'):
            self.assertEqual(line_coordinates('',mode=mode), ([''],[],[0]))

    def test_crlf(self):
        self.assertEqual(line_coordinates('é\r\n水\n',mode='index'),
                         (['é','水',''],['\r\n','\n'],[0,4,8]))
        self.assertEqual(line_coordinates('é\r\n水\n',mode='lf'),
                         (['é\r','水',''],['\n','\n'],[0,4,8]))

    def test_separators(self):
        for sep in '\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029':
            s='e\u0301'+sep+'🚢'+sep
            lines,ends,starts=line_coordinates(s,mode='index')
            self.assertEqual(lines,['e\u0301','🚢',''])
            self.assertEqual(ends,[sep,sep])
            self.assertEqual(starts,[0,len(('e\u0301'+sep).encode()),len(s.encode())])
            self.assertEqual(line_coordinates(s,mode='lf')[0],s.split('\n'))

    def test_no_normalisation(self):
        s='\r\n\r\r\n\n\x1f\u00a0e\u0301\ufeff'
        for mode in ('lf','index'):
            lines,ends,starts=line_coordinates(s,mode=mode)
            raw=s.encode()
            for i,start in enumerate(starts):
                self.assertEqual(raw[start:starts[i+1] if i<len(ends) else None],
                                 (lines[i]+(ends[i] if i<len(ends) else '')).encode())
            self.assertEqual(lines[-1],'\x1f\u00a0e\u0301\ufeff')

    def test_contract(self):
        with self.assertRaises(ValueError): line_coordinates('a',mode='auto')
        with self.assertRaises(TypeError): line_coordinates(b'abc',mode='lf')
        with self.assertRaises(TypeError): line_coordinates('abc')
        with self.assertRaises(UnicodeEncodeError): line_coordinates('\udc00',mode='lf')
