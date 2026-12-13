from pathlib import Path
import json, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.demo import run
def read(p):
    return json.loads(Path(p).read_text())
cases=read('examples/input.json')
results=[run(x, read('config.json')) for x in cases]
if results != read('examples/expected.json'):
    raise SystemExit('Replay mismatch')
count=0
for units in range(4,9):
    for day in range(3,8):
        for effect in ['none','held','unknown']:
            x=dict(cases[0],offer=dict(units=units,day=day),effect=effect)
            y=run(x,read('config.json'))
            if (y['status']=='review') != (effect=='none' and units>=6 and day<=5):
                raise SystemExit('threshold mismatch')
            count+=1
print(count,'boundary combinations')
plans=[r for r in results if r['status']=='review']
print('replacement steps',sum(len(r['add']) for r in plans),'full rebuild',4*len(plans))
