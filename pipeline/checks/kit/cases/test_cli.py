"""Full CLI against synthetic parquet fixtures; never opens production answers."""
import unittest, tempfile, hashlib, subprocess, os, sys, json
from pathlib import Path
import duckdb
from .test_score import packet, alarm


class ScoreCLI(unittest.TestCase):
    def test_concurrent_final(self):
        # Deploy only public modules in an isolated directory with a synthetic key.
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);pkg=root/'cases';data=pkg/'data';vault=root/'sealed'
            data.mkdir(parents=True);vault.mkdir()
            source=Path(__file__).resolve().parent
            (pkg/'__init__.py').write_bytes((source/'__init__.py').read_bytes())
            paths=[];rows=[]
            with duckdb.connect(config={'threads':1}) as db:
                def parquet(path,rr):
                    src=root/'input';src.write_text(''.join(json.dumps(r)+'\n' for r in rr))
                    db.execute(f"copy (select * from read_json_auto('{src}')) to '{path}' (format parquet)")
                    paths.append(path)
                for split in ('practice','final'):
                    for side in 'AB':
                        key=split+side
                        parquet(data/f'{split}-{side}.parquet',[packet(key)])
                        rows.append({'case_id':key,'split':split,'wave':2,'set':'planted' if side=='A' else 'clean',
                                     'start':1,'end':3,'family':'Hellenic','trial':split})
                parquet(vault/'answers.parquet',rows)
            pin=hashlib.sha256(b''.join(hashlib.sha256(p.read_bytes()).digest() for p in paths)).hexdigest()
            (pkg/'score.py').write_text((source/'score.py').read_text()+"\n")
            # Replace the pin ONLY for this private synthetic copy.
            import re
            f=pkg/'score.py';f.write_text(re.sub("PIN='[a-f0-9]{64}'",f"PIN='{pin}'",f.read_text()))
            (root/'in').write_text(json.dumps(alarm('finalA'))+'\n')
            def launch():
                return subprocess.Popen([sys.executable,'-m','cases.score','2','tree','final','in'],
                    env=dict(os.environ,PYTHONPATH=str(root)),cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            ps=[launch(),launch()];results=[p.communicate(timeout=25) for p in ps]
            self.assertEqual(sorted(p.returncode for p in ps),[0,2],results)
            for p,(out,err) in zip(ps,results):
                if p.returncode:self.assertIn('final already scored',err)
                else:
                    score=json.loads(out)['by_family']['Hellenic']['scores']
                    self.assertEqual(score['planted_clean_pass']['rate'],1)
                    self.assertEqual(score['clean_false_alarm']['rate'],0)
            events=[json.loads(row)['event'] for row in (vault/'calls.jsonl').read_text().splitlines()]
            self.assertEqual(events,['start','score','start','reject'])

if __name__=='__main__':unittest.main()
