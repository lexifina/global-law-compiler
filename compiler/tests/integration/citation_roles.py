"""Distinguish node slots, pending address profiles, and unrelated sigils.

'paired' describes the shape of two adjacent fields, not registration. No field
in a child or extension object can complete a partial pair on its parent.
"""
import re

if __package__:
    from .whole import provision_shape
else:
    from whole import provision_shape


EXPRESSION = re.compile('e:[a-f0-9]{64}')


def inspect_row(row):
    findings = []
    claims = set()
    reserved = set()
    if 'provision_key' in row or 'expression_key' in row:
        p, e = row.get('provision_key'), row.get('expression_key')
        reserved.update(('provision_key', 'expression_key'))
        if e is not None and isinstance(e, str):
            claims.add(e)
        if (p is not None and not provision_shape(p)) or (
                e is not None and not (isinstance(e, str) and EXPRESSION.fullmatch(e))):
            findings.append('node:invalid')
        elif p and e:
            findings.append('node:paired')
        else:
            findings.append('node:' + ('p-only' if p else 'e-only' if e else 'vacant'))
    ext = row.get('ext')
    if isinstance(ext, dict):
        candidate = ext.get('provision_candidate')
        reserved.add('ext.provision_candidate')
        fields = ext.keys() & {'pexpr', 'expression_key'}
        if candidate and not fields:
            findings.append('ext:candidate-only')
        for field in sorted(fields):
            key = 'ext.' + field
            reserved.add(key)
            e = ext[field]
            if isinstance(e, str) and EXPRESSION.fullmatch(e):
                claims.add(e)
                findings.append(key + (':candidate' if candidate else ':e-only'))
            else:
                findings.append(key + ':invalid')
    if len(claims) > 1:
        findings.append('expression conflict')

    def walk(x, path):
        if path in reserved:
            return
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, path + '.' + k if path else k)
        elif isinstance(x, list):
            for v in x:
                walk(v, path + '[]')
        elif isinstance(x, str) and x.startswith(('p:', 'e:')):
            findings.append(path + ':other-' + x[0])

    walk(row, '')
    return findings
