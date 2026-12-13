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
from itertools import permutations
counts=[0,0]
for rows in permutations(cases[1]):
    recent=sorted(rows,key=lambda r:r['seq'],reverse=True)[:2]
    counts[0]+=set(r['id'] for r in recent)=={'q','s'}
    counts[1]+=run(list(rows),read('config.json'))['ids']==['q','s']
print('complete pairs across 24 permutations, recent vs selected',counts)
