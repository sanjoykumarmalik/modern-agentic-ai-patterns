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
from collections import Counter
print('planner',Counter(r['status'] for r in results))
baseline=[]
for x in cases:
    seq=['inspect']+(['map_groups'] if x['groups'] else [])+['preview','compare']
    baseline.append(run(dict(x,plan=seq),read('config.json')))
print('template',Counter(r['status'] for r in baseline))
print('attempts',sum(len(r['calls']) for r in results),sum(len(r['calls']) for r in baseline))
