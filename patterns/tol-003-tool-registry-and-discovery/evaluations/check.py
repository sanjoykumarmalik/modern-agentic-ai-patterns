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
count=0
for seq in permutations(cases[0]['entries']):
    first=run(dict(cases[0],entries=list(seq)),read('config.json'))
    second=run(dict(cases[0],entries=list(seq),cursor=first['next']),read('config.json'))
    if first['tools']+second['tools'] != [['order',2],['parcel',1]] or second['next'] is not None:
        raise SystemExit('page ordering mismatch')
    count+=1
print(count,'snapshot orderings')
