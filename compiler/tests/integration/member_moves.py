"""Exact, directional reconciliation of a publisher's listing correction."""
from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class Slot:
    member: tuple  # independently matched source, member, edition, rendition, ...
    ordinal: int   # within matched member, zero based
    label: str | None
    content: str
    work: str
    tree: str
    node: str
    p: str

    def locator(self):
        return self.work, self.tree, self.node, self.p


@dataclass(frozen=True)
class Move:
    member: tuple
    label: str | None
    content: str
    before: tuple
    after: tuple

    @classmethod
    def of(cls, a, b):
        return cls(a.member, a.label, a.content, a.locator(), b.locator())


def reconcile(aligned, declared):
    """Check an independently aligned, complete stream including unchanged rows.

    This is only for a one-to-one listing repair. (p, own content) is a
    diagnostic probe, NOT a citation. Require both directions to be exact on
    affected probes; do not assume unique probes in unrelated editions.
    """
    links = set()
    seen = [set(), set()]
    queries = [Counter(), Counter()]
    for link in declared:
        if link in links:
            raise ValueError('duplicate evidence')
        links.add(link)
        for i, loc in enumerate([link.before, link.after]):
            _, _, node, p = loc
            if node in seen[i] or (p, link.content) in queries[i]:
                raise ValueError('multiple targets')
            seen[i].add(node)
            queries[i][p, link.content] = 0
    if queries[0].keys() & queries[1].keys():
        raise ValueError('recycled probe')
    stable = changed = 0
    for a, b in aligned:
        for i, slot in enumerate((a, b)):
            if (type(slot.ordinal) is not int or slot.ordinal < 0 or
                    not slot.member or not slot.content or not all(slot.locator())):
                raise ValueError('partial alignment')
            probe = slot.p, slot.content
            if probe in queries[1-i]:
                raise ValueError('probe exists in opposite cut')
            if probe in queries[i]:
                queries[i][probe] += 1
        if (a.member, a.ordinal, a.label, a.content) != (
                b.member, b.ordinal, b.label, b.content):
            raise ValueError('not the same slot')
        if a.work == b.work and a.p == b.p:
            if a.node in seen[0] or b.node in seen[1]:
                raise ValueError('recycled locator')
            stable += 1
            continue
        move = Move.of(a, b)
        if a.work == b.work or a.p == b.p or move not in links:
            raise ValueError('unexplained move')
        links.remove(move)
        changed += 1
    if links or any(n != 1 for q in queries for n in q.values()):
        raise ValueError('unused link or ambiguous historic lookup')
    return stable, changed
