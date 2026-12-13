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
n=success=0
for a,b in product(['R','D','X',None],repeat=2):
    res=run(dict(cases[0],choices=[a,b]),read('config.json'))
    if (res['status']=='ready')!=([a,b]==['R','X']):
        raise SystemExit('unexpected disclosure')
    n+=1
    success+=res['status']=='ready'
print(n,'return paths, ready',success)
print('section bodies for return and delivery',sum(len(r['read']) for r in results[:2]),'eager',6)
