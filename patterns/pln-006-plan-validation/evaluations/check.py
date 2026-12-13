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
admitted=0
for steps in permutations(cases[0]['steps']):
    plan=dict(cases[0],steps=list(steps))
    ok=run(plan,read('config.json'))['status']=='admit'
    independent=(set(steps[:2])=={'snapshot','drain'} and steps[2:]==('apply','probe','restore_traffic'))
    if ok!=independent:
        raise SystemExit('precondition mismatch')
    admitted+=ok
print('known-name baseline 120, admitted',admitted,'rejected',120-admitted)
