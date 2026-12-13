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
calls=0
for i in range(1000):
    k='O-%03d'%i
    p=dict(name='orders.status.v1',arguments=dict(order_id=k))
    y=run(dict(proposal=p,fault=None),read('config.json'))
    if y['calls']!=int(i in (1,2)):
        raise SystemExit('unexpected dispatch')
    calls+=y['calls']
print('1000 identifiers, authorized reads',calls)
