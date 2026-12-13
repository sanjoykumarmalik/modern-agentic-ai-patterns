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
checks=0
for window in range(70,111):
    for delta in range(0,21):
        x=dict(cases[0],adjustment=delta)
        y=run(x,dict(read('config.json'),window=window))
        if (y['status']=='ready')!=(60+delta+25<=window):
            raise SystemExit('mandatory feasibility mismatch')
        if y['status']=='ready':
            units=60+delta+sum(v for k,v in x['optional'] if k in y['kept'])
            if units!=y['input_units'] or units+25>window:
                raise SystemExit('reservation mismatch')
        checks+=1
print(checks,'capacity checks')
