"""Prove a p-only table delta between independently pinned shard observations.

Input: current JSONL bytes, its SHA256 and the *earlier* SHA256, and prior
provision keys in keyed-row order. No canonicalizing, reordering or patching
of stored files. A refusal to prove is not proof of additional differences.
This is an observation test, not a generator or a minting authority.
"""
import io
import json
import re
from hashlib import sha256


ATOM = re.compile(rb'("provision_key"\s*:\s*")(p:[a-zA-Z0-9]+)"')


def restore(now, current_hash, previous_hash, old_keys):
    if sha256(now).hexdigest() != current_hash:
        raise ValueError('current pin mismatch')
    seen, changes = set(), []
    keys = iter(old_keys)
    out = bytearray()
    for line in io.BytesIO(now):
        row = json.loads(line)
        n, p = row.get('node_key'), row.get('provision_key')
        if not isinstance(n, str) or not n.startswith('n:') or n in seen:
            raise ValueError('missing or duplicate occurrence')
        seen.add(n)
        if p is not None:
            prior = next(keys, None)
            if not isinstance(prior, str) or not re.fullmatch(r'p:[a-zA-Z0-9]+', prior):
                raise ValueError('missing or invalid prior key')
            field = ATOM.search(line)
            if (not field or line.count(b'"provision_key"') != 1
                    or field.group(2).decode() != p):
                raise ValueError('unsupported or ambiguous field')
            if p != prior:
                changes.append((row['tree_id'], n, prior, p))
                line = line[:field.start(2)] + prior.encode() + line[field.end(2):]
        out.extend(line)
    if any(True for _ in keys):
        raise ValueError('excess prior keys')
    if sha256(out).hexdigest() != previous_hash:
        raise ValueError('previous pin not recovered')
    return bytes(out), changes
