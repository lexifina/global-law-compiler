"""Match an independently materialized node view to a local identity snapshot.

Use after checking the five stores with the core. This joins an *internal*
occurrence to all four target fields at once. A matching pair on the wrong
node, work or edition is not a pass. Not a citation interface.
"""


class Projection:
    def __init__(self, rows, generation):
        self._left = {}
        for row in rows:
            n = row['new_occurrence']
            if row['generation'] != generation or n is None:
                continue
            previous = self._left.get(n)
            if row.get('outcome') == 'settled':
                if previous is None or previous[-1] != 'ambiguous':
                    raise ValueError('no pending occurrence')
            elif previous is not None:
                raise ValueError('duplicate occurrence')
            self._left[n] = (row['work'], row['version'], row['provision_key'],
                             row['pexpr'], row.get('outcome'))

    def visit(self, n, work, version, p, e):
        """Consume each record at most once; also report unconsumed count."""
        wanted = self._left.pop(n, None)
        if wanted is None:
            return ('absent',)
        return tuple(k for k, a, b in zip(('work', 'version', 'p', 'e'),
                                           wanted[:4], (work, version, p, e)) if a != b)

    @property
    def remaining(self):
        return len(self._left)
