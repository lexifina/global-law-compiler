import unittest

from .coverage import ownership_errors, stored_pieces


class StoredSegments(unittest.TestCase):
    def test_role_over_child(self):
        # A hull with one child; own_pieces strips the child's bytes even
        # from declared own roles. Such stripping can hide a double claim.
        class Index:
            tree_nodes = {'tree': [{'node_key': 'p'}, {'node_key': 'c'}]}

            @staticmethod
            def own_pieces(n):
                if n['node_key'] == 'p':
                    return [('tx', 0, 2), ('tx', 4, 6)]
                return [('tx', 2, 4)]

        def errors(*declared):
            def segments(n):
                return declared if n['node_key'] == 'p' else [('tx', 2, 4, None)]
            return ownership_errors({'tx': b'123456'}, stored_pieces(Index, 'tree', segments), [])

        self.assertEqual(errors(('tx', 0, 6, None)), [])
        self.assertEqual(errors(('tx', 0, 2, 'lead_in'), ('tx', 4, 6, 'closing')), [])
        self.assertEqual(errors(('tx', 0, 3, 'lead_in'), ('tx', 4, 6, 'closing')),
                         [('overlap', 'tx', 2, 3, 'p', 'c')])
        self.assertEqual(errors(('tx', 0, 1, 'lead_in'), ('tx', 4, 6, 'closing')),
                         [('gap', 'tx', 1, 2)])
