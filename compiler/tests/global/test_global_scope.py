"""Structural controls only: attribution, language, application and clocks."""
import unittest
from compiler.ids import keys, spans


class Scope(unittest.TestCase):
    def test_parallel_fragments(self):
        h=keys.source_key(b'055')
        spec=dict.fromkeys(keys.BUILD_SPEC_FIELDS,h)
        nodes=set()
        for work in ('incorporating','incorporated'):
            for language in 'bg hr cs da nl en et fi fr de el hu ga it lv lt mt pl pt ro sk sl es sv'.split():
                exp='edition-'+language
                rid=keys.rendition_key(exp,'publisher_structured',[(h,'synthetic@1')])
                tree=keys.tree_key(work,exp,rid,spec)
                for instrument in (1,2):
                    nodes.add(keys.node_key(tree,[instrument,55]))
        self.assertEqual(len(nodes),96)

    def test_keep_qualifiers(self):
        for clause,anchor in [('§ 82 applies in territory A only','§ 82'),
                              ('§ 82 does not apply in territory B','§ 82'),
                              ('does not preempt local law','preempt'),
                              ('if preempted by federal law','preempted'),
                              ('効力は公布の日から。ただし第七条は別に定める。','第七条'),
                              ('in force 90 days after assent','assent'),
                              ('I agree as to the order only','agree'),
                              ('全員一致の意見（補足意見がある）','全員一致')]:
            with self.subTest(clause=clause):
                b=clause.encode()
                h=keys.text_key(b)
                start=clause.index(anchor)
                a,z=spans.chars_to_bytes(b,start,start+len(anchor))
                self.assertEqual(spans.check_span((h,a,z),{h:b}),anchor.encode())
                self.assertEqual(keys.enacted_text({h:b},[(h,0,len(b))]),clause)
                self.assertNotEqual(keys.pexpr_key(clause),keys.pexpr_key(anchor))


if __name__=='__main__':
    unittest.main()
