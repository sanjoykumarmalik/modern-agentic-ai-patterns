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
n=ok=0
for start in range(0,7):
    for count in range(0,5):
        y=run(dict(cases[0],start=start,count=count),read('config.json'))
        valid=1<=start<=5 and 1<=count<=3 and start+count-1<=5
        if bool(y['lines'])!=valid:
            raise SystemExit('range mismatch')
        n+=1
        ok+=valid
print(n,'range pairs,',ok,'accepted')
