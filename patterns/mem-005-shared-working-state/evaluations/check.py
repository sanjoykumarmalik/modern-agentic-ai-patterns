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
from itertools import product
events=[list(v) for v in product(['identity','address'],[0,1,2],['pass','fail'])]
n=0
for pair in product(events,repeat=2):
    r=run(list(pair),read('config.json'))
    if r['revision']!=sum(r[k] is not None for k in ('identity','address')):
        raise SystemExit('lost update')
    if r['ready']!=(r['revision']==2 and r['identity']==r['address']=='pass'):
        raise SystemExit('bad readiness')
    n+=1
print(n,'update pairs')
