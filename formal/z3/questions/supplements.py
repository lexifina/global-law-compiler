"""Crosswalk added waves only, not a reclassification of original locks."""
import json,hashlib,pathlib
root=pathlib.Path('../waves')
original={r['id']:r for r in json.load(open('map.json'))['types']}
source='''13|Which instrument and version on each side?|destination locator ended reservations|Official text, fidelity obligation and date; prospective wording is not in-force law.
13|One aligned language pair, changed value, modality or lost token?|parallel polarity omission|Require the legal role, polarity scope and full field alignment; legitimate adaptations and language status first. Not a test for all meaning shifts.
13|Is there an effect difference in a closed class list?|implementation minimum|Exact vs minimum harmonisation. Need total roster, shared case definitions and authority on both sides. For a minimum only one direction matters.
13|Does one actor on one trigger face opposite commands, amounts or eligibility?|duties ceiling eligibility|A feasible witness in a shared background and two complete consequences. A different deadline or permission alone is not a contradiction. Use the event gate; temporal comparisons require aligned clocks and units.
13|Has the predicate, definition, connective tree, reservation or exception changed?|meaning reservations judgment|Return to readers or the record. A finite admitted rule set can then be checked under explicit assumptions, not by counting words or changed numbers.
14|Is the enabling hook actually there, including its target subpart?|destination locator pinpoint missing|Needs binding instrument identity and exact version. Title phrase and held index are not complete legal evidence.
14|Is the power live, preserved or succeeded on this date?|ended sunset replacement reliance|Need all repeal, saving and transfer rules. A date or no route in an incomplete graph is not loss of power.
14|Is the exercise outside every applicable grant?|powers fees fine|Close the grant and exception sets, incl general and alternate powers; match actor, activity, place, unit and time. Escalate open scope and disputed validity.
14|Creation, merger or abolition followed by use of a name?|name replacement ended|Entity identity is not name equality; obtain transfers and aliases, commencement, reference deeming and a live use rather than history. A changed spelling need not imply an orphan.
14|Who now performs this duty? Can the regulation still bind?|reliance open judgment|Reader or legal record, including institutional continuity, court decision and particular facts. Never infer invalidity from a missing name.'''
out=[]
for line in source.splitlines():
    w,q,ptr,limits=line.split('|');read=root/f'w{w}'/'README.md'
    out.append(dict(wave=int(w),question=q,profiles={k:original[k]['op'] for k in ptr.split()},gate=limits,readme_sha256=hashlib.sha256(read.read_bytes()).hexdigest(),status='crosswalk only; no blind wave rerun'))
json.dump(out,open('supplements.json','w'),indent=2,ensure_ascii=False)
