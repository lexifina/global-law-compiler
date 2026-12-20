# Read both sides of the full rule in digest-checked retained text. No legal inference.
reasons={
0:'Supplement 4 compares December bonuses paid with new ones. Same amendment Article 2 already labels changed text new, here labelled old amid two old comparisons.',
1:'1968 ordinance 3 supplement 2 before called after, 3 the same before called before; 4 contrasts versions for part payments.',
2:'1974 rule 186 supplement 1 after called after, 2 before also called after. Paragraphs 3 and 4 actually use both labels.',
4:'Transition paragraph 3 itself calls both the earlier and amended Article 1 text before. It uses the change to reset grade. Paragraphs 4-6 retain distinct old basis.',
5:'2010 ordinance 2 transitional paragraph 2 names the very same pre-amendment ordinance post-amendment. Proviso for the two annual amounts uses that label but does not redefine it.',
10:'Application paragraph 3 runs three months from first of month following day containing day of disaster. Documents before and investigation after, no competing dates.',
11:'Housing change paragraph 2 reads day containing day. Paragraph 1 and the first-day parenthesis say month; cross-reference for increases does not repair general clause.',
12:'2010 ordinance 25 single commencement clause first day of next day after a month, expressly excepts promulgation on first of month.',
13:'Article 21 annual payroll calculation: next day after April 1 labelled March 31. Contrasts next YEAR in same calculation. Holiday deductions cannot shift dates.',
14:'Article 3 closure (3) Dec 29 to Jan 3 next DAY. Holidays excluded and exceptional opening allowed but neither changes the dates.',
15:'Transition paragraph 8 last day of day containing filing day after 30 days; first of month exception confirms monthly context.',
17:'Inserted scholarship paragraph 14(2) day containing day of change, parenthesis month containing day for first of month. Not a removed reading.',
36:'One seniority row 1.20 requires >=4 and <4; 1.19 and 1.21 bracket the gap and 2.20 in next column actually reads >=4 and <5.',
37:'Section IV Sampling table all rows 1-100 skip 16-20; foundation and registered maxima 50/100 permit it. Inspector sampling required even if certifier may sample.',
38:'Section V Sampling table all rows 1-100 skip 16-20; 100 cap, all maxima 50 or 100, footnote only weight, no substitute count.',
43:'Part III section 26 three registration classes 0-10, 11-20 and over 21. Section 26A concerns trainee ratios, not registration. No class for exactly 21.',
50:'Constituent meeting paragraph 3 requires meeting or conference by resident count (<300 or >300); both other 300 mentions also strict. Organisers do not get tie rule.',
53:'Section 114(1) requires Table 1 kit; vessel 1-5,6-19,20-49,over 50. Detached work place separate. Table 2 quantities by type only. No vessel type at 50.',
56:'Constituent meeting resident-count split just before 4.3 is strictly below or above 300. Exactly two mentions in text. Organiser duties no tie rule.'}
why={3:'Nested Mima Article 3 acts on a text preserved before earlier Article 7. Following paragraph confirms nested comparator. Reject.',58:'Sheldon sections 5.12(A),(B) alternative residential status and review. Reject.'}
def check(i,r):
 ok=i in reasons
 assert not (ok and r['limited'])
 r.update(scope_checked=ok,scope_note=reasons.get(i,''),limited=not ok,conflict=i in why)
 if not ok:r['holdReason']=why.get(i,r['holdReason'] or ('Long work or care period may be intended; different beneficiaries or provisos' if r['k']=='nd-03' else 'Potential alternatives, scope or completeness not excluded'))
