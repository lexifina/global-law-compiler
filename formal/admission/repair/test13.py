from merge13 import *
import unittest
class Check(unittest.TestCase):
 def test_ledger(self):
  x=json.loads(P('merge13.json').read_text()); g=data(); d={r['id']:r for r in x['rows']}
  self.assertEqual((len(d),len({r['semantic_sha'] for r in d.values()}),len(x['logs'])),(94,33,18))
  self.assertEqual({i for i,r in d.items() if r['representative']!=i},{t['id'] for l in g for t in l if 'L009' in t['codes']})
  for l in g:
   self.assertEqual(len({d[t['id']]['semantic_sha'] for t in l}),1)
   self.assertEqual({d[t['id']]['representative'] for t in l},{t['id'] for t in l if 'L009' not in t['codes']})
 def test_source(self):
  d=json.loads(P('merge13.json').read_text())['logs']
  for p in sources(data()):
   self.assertEqual(sha(excerpt(p)),d[str(p)]['prefix_sha'])
   self.assertEqual(sha(p.read_bytes()),d[str(p)]['source_sha'])
 def test_mutations(self):
  t='def step (n : Nat) := n + 1\ndef rate := step 3\ntheorem case13 (i : Nat) : rate = i → rate = i := by intro h; exact h\n'
  val=lambda s:run(s.encode(),['case13'])[0]['case13']
  baseline=val(t); self.assertEqual(baseline,val(t.replace('(i :','(j :').replace('= i','= j').replace('intro h; exact h','exact id')))
  other=val(t.replace('+ 1','+ 0')); self.assertEqual(other[1],baseline[1]); self.assertNotEqual(other[2],baseline[2])
  self.assertNotEqual(val(t.replace('rate = i','i = rate'))[1],baseline[1])
 def test_opaque(self):
  with self.assertRaisesRegex(ValueError,'unsupported'):
   run(b'opaque u : Nat := 3\ntheorem test13 : u = u := rfl\n',['test13'])
if __name__=='__main__':unittest.main()
