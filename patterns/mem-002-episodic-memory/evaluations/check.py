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
n=hits=0
for tenant,build,reviewed,outcome,day in product(['north','south'],[2,3],[True,False],['resolved','failed','unknown'],[15,16,30,31]):
    e=dict(cases[0]['episodes'][0],tenant=tenant,build=build,reviewed=reviewed,outcome=outcome,day=day)
    hit=run(dict(cases[0],episodes=[e]),read('config.json'))['episode'] is not None
    if hit != (tenant=='north' and build==3 and reviewed and outcome=='resolved' and day in (16,30)):
        raise SystemExit('unexpected recall')
    hits+=hit
    n+=1
print(n,'episode combinations, eligible',hits)
