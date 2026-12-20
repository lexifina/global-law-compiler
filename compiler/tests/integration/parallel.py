"""Conservative candidate projection, never a persistent or legal key."""
import re


def candidate(work):
    if not isinstance(work, str):
        return None
    s = re.sub(r'^(?:w|leg):(?:(?:s|2|n|l):)?', '', work)
    collection, _, path = s.partition('/')
    if not collection or not path:
        return None
    if collection in ('us-sal-split', 'lv-vestnesis-split'):
        collection = collection.removesuffix('-split')
    return collection + '/' + path


def slots(a, b):
    if not a or not b:
        return 'absent'
    if [c for p, c in a] != [c for p, c in b]:
        return 'changed'
    return 'same' if a == b else 'parallel'
