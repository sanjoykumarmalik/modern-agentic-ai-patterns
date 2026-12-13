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
for tenant,actor,session,t in product(['north','south'],['ana','ben'],['s1','s2'],range(7)):
    row=[t,tenant,actor,session,'use',None]
    y=run([cases[0][0],row],read('config.json'))[-1]
    correct=(tenant,actor,session)==('north','ana','s1') and t<5
    if (y[1]=='O1')!=correct:
        raise SystemExit('scope or expiry defect')
    n+=1
    hits+=correct
print(n,'follow-ups, resolved',hits)
