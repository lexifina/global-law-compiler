"""Public reader. No builder, answer or salt access."""
from pathlib import Path
import duckdb
DATA=Path(__file__).resolve().parent/'data'

def packets(wave,split='practice',panel='A',version='1.0.1'):
    """Yield anonymous text packets for ONE isolated panel."""
    if type(wave)!=int or not 1<=wave<=12 or split not in ('practice','final') or panel not in ('A','B'):
        raise ValueError('wave=1..12 split=practice|final panel=A|B')
    if version not in ("1.0.1","1.1"):raise ValueError("bad packet version")
    base=DATA if version=="1.0.1" else DATA/"v11"/f"w{wave:02d}"
    with duckdb.connect(config={'threads':2}) as db:
        result=db.execute('select * from read_parquet(?) where wave=? order by case_id',[str(base/f'{split}-{panel}.parquet'),wave])
        keys=[k[0] for k in result.description]
        for row in result.fetchall():yield dict(zip(keys,row))
