"""Check each decision at the shard's own pair of journal heads.

Supply independently authenticated, contiguous chains for ONE issuer, not
merged chains. These indexes check membership at a cut, not authenticity.
The decision profile has one immutable binding per decision per journal.
"""


class JournalCut:
    def __init__(self, registry, bindings):
        self.registry, self.bindings = {}, {}
        self.mints, self.retirements, self.decisions = {}, {}, {}
        for r in registry:
            self.registry[r['seq']] = r['hash']
            ops = {'mint': self.mints, 'retire': self.retirements}[r['op']]
            if r['key'] in ops:
                raise ValueError('duplicate operation')
            ops[r['key']] = r['seq']
        for r in bindings:
            self.bindings[r['seq']] = r['hash']
            if r['decision'] in self.decisions:
                raise ValueError('duplicate decision')
            self.decisions[r['decision']] = r['seq'], r['work'], r['expression']

    def check(self, registry, binding, decision, work, expression):
        issues = set()
        for (seq, digest), index, name in ((registry, self.registry, 'registry'),
                                          (binding, self.bindings, 'binding')):
            if type(seq) is not int or seq not in index or index[seq] != digest:
                issues.add(f'invalid {name} head')
        if issues:
            return issues
        if decision not in self.decisions:
            issues.add('no binding')
        else:
            seq, w, x = self.decisions[decision]
            if seq > binding[0]:
                issues.add('before binding')
            if (w, x) != (work, expression):
                issues.add('wrong binding')
        for k in (work, expression):
            if k not in self.mints:
                issues.add('no mint')
            elif self.mints[k] > registry[0]:
                issues.add('before mint')
            if k in self.retirements and self.retirements[k] <= registry[0]:
                issues.add('retired')
        return issues
