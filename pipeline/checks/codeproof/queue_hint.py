"""Private, advisory scheduling only. No reader, evidence or decision here."""
from collections import defaultdict
import re
if __package__:
    from .priority import hints
else:
    from priority import hints


def order(rows, *, cell, eligible, arm='unit'):
    """Return a permutation; never emit or remove a flag. Use on one pre-screened
    queue of verified, masked, unread real groups only. Existing slots for
    protected groups (cell key) and pinned rows (eligible=False) stay fixed.
    Use a unique group id; never supply outcomes. False/unsupported hint =
    original rank among other fallback items. A caller may take a prefix.
    """
    if arm not in ('unit','replay','mutation'):raise ValueError('unknown queue hint')
    src=list(rows);result=src.copy();seen=set();cells=defaultdict(list)
    for i,row in enumerate(src):
        key=row['group']
        if not key or key in seen:raise ValueError('one record per real group required')
        seen.add(key)
        if eligible(row):cells[cell(row)].append(i)
    def priority(i):
        row=src[i];k=row.get('k');clip=row.get('clip');lang=row.get('lang')
        if (row.get('verified') is not True or k not in ('par','seq','dup') or
            not isinstance(clip,str) or not 0<len(clip)<4096 or
            not isinstance(lang,str) or not re.fullmatch('[a-z]{2}',lang)):
            raise ValueError('ineligible input: check caller scope')
        return not getattr(hints(k,lang,clip),arm)
    for ids in cells.values():
        for target,index in zip(ids,sorted(ids,key=priority)):
            result[target]=src[index]
    return result
