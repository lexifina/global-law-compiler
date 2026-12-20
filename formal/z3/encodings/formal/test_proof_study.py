"""Supplemental development batch archival and failure-path tests."""
import unittest,subprocess
from unittest.mock import patch
from . import proof_study as b
from .schema import verify


class Supplement(unittest.TestCase):
    def test_archive(self):
        rows=b.pq.read_table(b.ROOT/'proof_study.parquet',use_threads=False).to_pylist()
        fresh=list(b.cases(b.passages()))
        self.assertEqual(len(rows),216)
        for row,(split,built) in zip(rows,fresh,strict=True):
            r=b.loads(row['locked']); q=verify(r,'lean')
            self.assertEqual(built['id'],r['id'])
            self.assertEqual((split,q['doc'],q['second']),(row['split'],row['doc'],row['second']))
            a=q['claim']; self.assertEqual(row['expected'],a['expected'])
            self.assertEqual(row['actual'],b.statement(a)[1]); self.assertEqual(row['actual'],row['expected'])
            self.assertGreater(row['ms'],0)
            self.assertEqual(row['readback'],b.describe(q,row['actual']))
            self.assertEqual(row['status'],'proved')
            self.assertEqual(row['family'],b.FAMILY[q['doc']['lang']])
            self.assertEqual(row['test'],a['test'])
        self.assertEqual(len({r['id'] for _,r in fresh}),216)
        for t in b.TESTS:
            h=[x for x in rows if x['test']==t and x['split']=='held']
            p=[x for x in rows if x['test']==t and x['split']=='plant']
            self.assertGreaterEqual(len(h),10); self.assertEqual(len(p),2*len(h))
            self.assertGreaterEqual(len({x['doc']['cc'] for x in h}),5)

    def test_no_credit(self):
        good=subprocess.CompletedProcess([],0,b.LEAN_COMMIT,'')
        sample=next(b.cases(b.passages()))
        for effect,why in [(subprocess.TimeoutExpired('lean',1),'timed out'),
                           (subprocess.CompletedProcess([],0,'',''),'marker mismatch'),
                           (subprocess.CompletedProcess([],0,'warning: w',''),'did not certify')]:
            with patch.object(b.subprocess,'run',side_effect=[good,effect]):
                with self.assertRaisesRegex((RuntimeError,ValueError),why):b.run([sample])

    def test_text_pins(self):
        # Do not infer clean lower ends or sibling labels from upper ends or a count.
        # Re-read both independently from these particular held layouts, not general extraction.
        import re
        from links import source
        def table(c,text):
            patterns={'es':r'^(?:\| (?:Hasta|De) |De 100\.001 en)', 'ro':r'^\d+\. (?:până|între|peste)',
                      'fi':r'^(?:enintään|yli|\d+ \d{3}–)', 'fr':r'^(?:De moins de|De \d|Et de)',
                      'nl':r'^\d+ leden in een gemeente'}
            cells=[]
            for line in text.splitlines():
                if not re.search(patterns[c],line.strip()):continue
                s=line.strip()
                if c=='es':s=s.split('|')[1] if '|' in s else s.split(' en adelante')[0]
                if c=='ro':s=s.split('. ',1)[1].rsplit(' ',1)[0]
                if c=='fi':s=s.split('|')[0]
                if c=='nl':s=s.split('gemeente')[1]
                nums=list(map(int,re.findall(r'\d+',re.sub(r'(?<=\d)[ .](?=\d)','',s))))
                if not cells:
                    u,=nums; cells.append([0,u-int(c in ('nl','fr'))])
                elif len(nums)==2:cells.append([nums[0]-1,nums[1]])
                else:
                    l,=nums; cells.append([l-int(c in ('es','fr')),None])
            return cells
        counts={}
        for split,record in b.cases(b.passages()):
            if split!='held':continue
            q=record['question']; t=q['claim']['test']; data=q['claim']['data']; d=q['doc']; c=d['cc']; s=source(d)
            counts[t]=counts.get(t,0)+1
            if t=='bands':
                rows=table(c,s)
                if 'grouped' in q['scope']:rows=[[rows[0][0],rows[1][1]],[rows[2][0],rows[-1][1]]]
                self.assertEqual(rows,data,c)
            elif t=='numbering':
                rx={'in':r'(?:--\s*|^)\((\d+)\)', 'br':r'^§\s*(\d+)(?:º|\.) ', 'pt':r'^(\d+)\. '}.get(c,r'^\((\d+)\)')
                self.assertEqual(list(map(int,re.findall(rx,s,re.M))),data[1],c)
            elif t=='reference':
                m,n=data['targets']; prefix={'in':'article','ke':'Article','br':r'art\.','pt':'artigo','za':'section'}[c]
                self.assertTrue(re.search(rf'(?i)\b{prefix} {m}\b',s), (c,m))
                self.assertTrue(re.search(rf'(?i)\b{prefix} {n}\b',source(q['second'])), (c,n))
            elif t=='calendar':
                y,m,k=data
                pin={'es':f'{k} de enero de {y}', 'fr':f'{k} mai {y}',
                     'de':f"{k}. {'Juni' if m==6 else 'Dezember'} {y}", 'pk':f'{k}th February, {y}',
                     'ca':f"{ {1:'January',2:'February',4:'April'}.get(m)} {k}, {y}"}[c]
                if c=='es' and y==2011: pin=f'2/{y}, de {k} de enero'
                self.assertTrue(pin in s,(c,pin))
        for t in ['bands','numbering','reference','calendar']:self.assertGreaterEqual(counts[t],10)
