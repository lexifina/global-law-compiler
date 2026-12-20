"""Compare text projections, without treating local addresses as issued keys."""
from collections import Counter


def compare(left, right, empty_digest):
    """Input order is stream order, not necessarily citation or reading order."""
    def project(seq):
        items = list(seq)
        if any(not e or e == '-' for e in items):
            raise ValueError('missing expression')
        return [e for e in items if e != empty_digest], items.count(empty_digest)

    a, la = project(left)
    b, lb = project(right)
    u, v = Counter(a), Counter(b)
    overlap = u & v
    return dict(left_empty=la, right_empty=lb,
                shared_rows=sum(overlap.values()), shared_types=len(overlap),
                unique_both=sum(u[i] == v[i] == 1 for i in overlap),
                left_only=sum((u - v).values()), right_only=sum((v - u).values()),
                bag_change=int(u != v), reorder=int(u == v and a != b),
                disjoint_nonempty=int(bool(a and b) and not overlap),
                nonempty_equal=int(bool(a) and a == b))
