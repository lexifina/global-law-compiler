"""Screen a single-snapshot decision -> work, expression registry union.

Require local mint evidence even when another issuer has minted the same
literal. Report reassignment relative to the first observation of each key.
A change is evidence to inspect editions, not necessarily a bad version.
"""


class Union:
    def __init__(self):
        self.issued = {}
        self.bound = {}

    def bind(self, row, local):
        issues = set()
        for field in ('work', 'expression'):
            key, owner = row[field], row['decision']
            if key not in local:
                issues.add('absent ' + field)
            elif local[key] != field:
                issues.add('wrong ' + field)
            if self.issued.setdefault((field, key), owner) != owner:
                issues.add('reused ' + field)
            if self.bound.setdefault((field, owner), key) != key:
                issues.add('changed ' + field)
        return issues
