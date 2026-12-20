from pathlib import Path
s=Path('join16.py').read_text();old="x['start']==w.lo+a['i'] and w.label(x)==p";assert old in s
s=s.replace(old,"(x['start']==w.lo+a['i'] if kind=='item' else w.lo+a['i']<=x['start']<x['end']<=w.lo+a['j']) and w.label(x)==p")
Path('span16.py').write_text(s.replace('join16.gz','span16.gz'))
