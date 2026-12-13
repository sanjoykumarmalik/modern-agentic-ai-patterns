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
def feasible(seq):
    available={'raw','fx'}
    for t in seq:
        if not set(t['needs']) <= available:
            return False
        available.add(t['gives'])
    return True
raw=compiled=0
for seq in permutations(cases[0]['tasks']):
    raw+=feasible(seq)
    plan=run(dict(cases[0],tasks=list(seq)),read('config.json'))
    by_id={t['id']:t for t in seq}
    flat=[by_id[k] for wave in plan['waves'] for k in wave]
    compiled+=len(flat)==4 and len(set(t['id'] for t in flat))==4 and feasible(flat)
print('valid supplied orders',raw,'valid compiled orders',compiled)
if (raw,compiled)!=(2,24):
    raise SystemExit('ordering regression')
