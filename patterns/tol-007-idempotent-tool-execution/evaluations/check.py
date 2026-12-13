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
count=0
for faults in product([None,'before','after'],repeat=3):
    attempts=[dict(cases[1][0],fault=f) for f in faults]+[cases[1][0]]
    y=run(attempts,read('config.json'))
    if y['bookings']!=1 or y['outcomes'][-1]['receipt']!=1:
        raise SystemExit('duplicate or lost booking')
    count+=1
print(count,'fault sequences, each ending with one booking')
