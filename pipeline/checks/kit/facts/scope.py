"""Summarize language evidence without printing any source text or identities."""
from .audit import DIR,G,KEY
from .value_probe import probe
import csv

def scope():
    detail={};summary=probe(detail)
    with (DIR/'scores.csv').open() as f:rows=list(csv.DictReader(f))
    assert len(detail)==21 and summary['provisions']==1050
    lines=['# Development scope — binary presence and supplemental shape controls',
           '50 provisions each. Read across for how many *positive provisions in the first reading* supported each recall estimate. Zero = unmeasurable, not perfect. Precision and recall plus confusion counts in scores.csv. Final columns: numeric run exact span + same digits / runs (wider ordinals excluded from numerator); same date components / order controls; withheld month and day / ambiguous shapes. Neither control tests legal role. See ../README.md and ../value_probe.py.',
           '|family|language|n|'+'|'.join(KEY.values())+'|digits|dates|deferred|', '|---'*18+'|']
    for fam,langs in G.items():
        for l in langs.split():
            d=detail[l];assert d['provisions']==50
            scores={r['type']:r for r in rows if r['language_or_group']==l}
            fields=[fam,l,50]
            for k in KEY.values():
                r=scores[k];assert sum(int(r[x]) for x in ('tp','fn','fp','tn'))==50
                fields.append(int(r['tp'])+int(r['fn']))
            for a,b in [('same_digits','runs'),('same_components','order_controls'),('ambiguous_deferred','ambiguous')]:
                fields.append(f'{d[a]}/{d[b]}' if d[b] else '—')
            lines.append('|'+'|'.join(map(str,fields))+'|')
    return '\n\n'.join(lines[:2])+'\n\n'+'\n'.join(lines[2:])+'\n'

if __name__=='__main__':print(scope(),end='')
