"""Short contract of selected templates; order of sources matters."""
from frontend import source,fields,folders,arity

def typed(k,s,array,obj):
 m=source[k]
 def two(d):return dict(array(d,2),maxItems=2)
 values=dict(readers=two(s()),test=two(s()),case=dict(type='object',additionalProperties=s()),first=array({},3),second=array({},3))
 return {field:values.get(field,s()) for field in fields(m)}

descriptions={
'amendment':'English single-word edit; section label; earlier printed body. Checks for the old word anywhere, not whether the edit took effect.',
'weekday':'Weekday with one printed English date. Against Gregorian calendar only.',
'year':'One English printed day, month and year. Only the year restriction.',
'direction':'English from–to change with stated direction. Same printed unit.',
'interest':'Full-period compounding rule; constructed opening, full years and closing claim. No partial periods.',
'clocks':'English lower and upper counts. Test inclusive intersection, not start of clock.',
'impossible':'English inclusive range, same printed period unit. Existence only.',
'extension':'Irish continuation; identified Act with original sunset. Assumptions on commencement and intervening changes matter.',
'recursion solutions':'Replacement instruction; target code field; code of instrument containing instruction. One edge only, under stated rule. Not the full reference network.',
'missing':'EU redirection clause; given register code. One supplied entry, not a closed register.',
'name':'Former name; printed short title. Expect changes; no date or identity inference.',
'constitutional':'Mention of constitutional article; offered article heading. Compare top-level labels, not legal relevance.',
'federal':'Regional heading then paragraph; linked heading then paragraph. Dotted citation including item, matching text frames only.',
'allocation totals':'Irish seat count; flattened schedule. Assume each number word names a separate capacity. The 1969 case shows why a page image must be checked.',
'feasibility':'Binary incompatibility; constructed demands. Only the indicated choices.',
'record_date':'Spanish action signature; linked event row. Not publication.',
'eu_date':'Directive mention; identifier; adoption date field; dated register entry. Not commencement.',
'treaty_date':'Swiss German agreement mention; title. Printed dates only. Not entry into force.',
'ceiling':'Ordinary arrest time limit; constitutional outer limit. Compare stipulated cases and hours only, not permission or promptness.',
'powers':'Spanish subject with article 149 citation; item cited. Before reservations; does not decide competence.',
'duties precedence':'Two membership clauses, assume common facts and standing together. Not proof of concurrent versions or actual priority.',
'polarity':'English then French clause, one topic. Compare sign on the chosen case, not full equivalence.',
'destination pinpoint':'Kenya cross-reference; proposed article heading; proposed body. Kind or final component only, assuming earlier steps. Not intent.',
'wages':'Local then national hourly minimum. Supply place and case in test. Same covered hour before adjustments. Different floors may coexist.',
'fees':'Constructed fee then enabling ceiling. Supply place and activity in test. Not an enacted amount.',
'treaty':'National restriction; convention minimum. Supply place and work in test. No inference about applicability, exceptions or ratification.',
'ended':'EU clause; identifier; dated register field. Compare repeal day with assumed inclusive window.',
'replacement':'Redirection; target code field; code of containing instrument. Single step, no consolidation.',
'sunset':'End clause; explicit as-of time. No renewals assumed.',
'minimum implementation':'Maltese then EU windows of three headings. State procedure; assume inclusion or equality for this window only.',
'neither both':'Two citizenship-by-birth clauses. State relatives in case; third-state birth with stipulated status from birth. Does not establish nationality.',
'eligibility fine':'Local then higher rule. Supply place, act, object, units and two readers. first and second are separate readings: two [event tag, exact quote, integer] rows and a justification each. Test only fixed election qualifications or a stipulated municipal offence with no special power.',
'parallel':'Two language excerpts and a proposed shared event. Test explicit counts and units under this assumption, not authenticity or equivalence.'}
info={k:v for ks,v in descriptions.items() for k in ks.split()}
assert set(info)==set(source)

def note(k):
 if k not in source:return ''
 m=source[k];meta=', '.join(fields(m));n=arity(k)
 return f'''**Selected text path.** Send outer `type` and `raw`. Inside `raw`: same `type`, `id`, `source`, `docs` ({n} in order: each has `lang`, `ref`, `text`, `sha` = lowercase SHA-256 of UTF-8 text){('; also '+meta) if meta else ''}. {info[k]} Match the supported wording and units; see {folders.get(m,m)}/README.md. Selection itself needs review.

'''
