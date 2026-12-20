from pathlib import Path
exec(Path('modules/text_work/addcheck.py').read_text().split('if __name__')[0]);import unicodedata
norm=lambda s:''.join(unicodedata.normalize('NFKC',s).split());out={}
for x in read('peer-pages'):
 (tag,a),=[(t,a) for t,a in Z.items() if a['k']==x['k'] and a['url']==x['url']];assert norm(a['words']) in norm(x['quote']) in norm(a['evidence']);c=dict(**x,index=index(a),flag=tag,position=[a['a'],a['b']],alsoDirect=tag=='p4669',retained=not tag.startswith('v'),basis='Held quotation in newerr-d confirmed by that reviewer against official page. Compared short excerpt only. Not another vote or public confirmation.');out[tag]=c;print(x['k'],index(a),'same')
assert len(out)==5;(D/'peer-summary.json').write_text(json.dumps(out,ensure_ascii=False))
