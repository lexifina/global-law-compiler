"""Adapt the union review for nonflipping global twins.
No change to any shared files; delimit patches by exact text + immutable digests.
"""
import hashlib,sys,pathlib
sys.path.insert(0,'../tools')
assert __debug__
def load(name,digest):
 data=pathlib.Path('../tools/'+name+'.py').read_bytes();assert hashlib.sha256(data).hexdigest()==digest
 return data.decode()
def patch(a,b):
 global src
 assert src.count(a)==1,a
 src=src.replace(a,b)
src=load('review_union1','d5bdc59e05fec2eee7667a065ba40d5d0eba720a39bb3a8402836aaad05bc664')
patch('exec(compile(s,', '''s=s.replace("q['remaining']==['L014']", "'L014' in q['remaining']").replace('g=P.cwd().name',"g='z3-kit-limits-mixed-7f58baf87fcb'")
exec(compile(s,''')
patch('_,X,Y=twin if result else (mode,A,B)',"_,X,Y=(mode,A,A) if mode=='either' else (twin if result else (mode,A,B))")
patch('Both modes: use the supplied globally negative case for clean;', 'For symmetric mode build identical sets; for paragraph take globally negative;')
patch('assert bool(original)!=bool(twin) and at(x,original)!=at(x,twin)', '''assert at(x,original)!=at(x,twin)
 assert (bool(original)==bool(twin))==(m=='either')==('L011' in row['quality']['original'])
 assert all(l<=u<=v<=h for cells in (A,B,t[1],t[2]) for u,v in cells) and l<=x<=h
 n['global_same']+=bool(original)==bool(twin)
 n['twin_point_flip']+=1''')
patch("w=(original or twin)[0][0];aa,bb=(A,B) if original else t[1:];role='original' if original else 'historical twin'",'''def describe(name,parts,L,R):
  if not parts:return name+': no qualifying number'
  w=parts[0][0];return name+f': {w} is in '+('A but not B' if at(w,L) else 'B but not A')
 explanation=describe('Original',original,A,B)+'; '+describe('twin',twin,*t[1:])+f'. At {x} the output changes from {at(x,original)} to {at(x,twin)} in {l}..{h}.' ''')
patch(" explanation=f'In the {role}, {w} belongs to '+('A but not B' if at(w,aa) else 'B but not A')+f' within {l}..{h}; no point qualifies in the other case.'",'')
patch("assert leak==('L018' in row['quality']['original']) and (row['provenance']['src']=='unlocated')==leak",'''day=q['unit']=='day of month';energy=q['unit']=='TJ consumed 2023'
 assert sum((leak,day,energy))==1 and (row['provenance']['src']=='match')==energy
 assert ('L017' in row['quality']['remaining'])==day
 assert row['provenance']['second']=='unlocated' and not row['provenance']['permitted_source_hash']''')
patch("assert not row['provenance']['global_same']", "assert (row['provenance']['global_same']==(not leak))")
patch('Opposite global signs constructed.','Nonempty on both even after the point changes.')
patch('Global and probe difference.', 'Point flip only; global sign unchanged.')
patch('Finite set difference; not asserting singleton L017.', 'Two given days.'+"' if day else 'Two supplied cutoffs; no official L017.")
patch("'Original L018; unlocated in register, v3 remaining L014.' if leak else 'Register match is not dual reading.'", "'Both full hashes recovered here; register limited to corpora/; no dual reading.' if energy else 'Anonymous packet; no raw recovery attempted; official codes in manifest.'")
patch("'block' if leak else 'changes needed'", "'block'")
patch('Limit discrepancy: supplied sets alone do not establish what the texts allow.',"Singleton days cannot establish source identity.' if day else 'Energy: rolling anchor is conditional; fixed scenario is not the general input space.")
patch('interval sets; no independently bound equivalence or feasibility problem',"day labels; historical twin keeps existential sign' if row['unit']=='day of month' else 'thresholds in a single assumed scenario; no independent window or quantisation binding")
exec(compile(src,'review_union1+mixed','exec'))
