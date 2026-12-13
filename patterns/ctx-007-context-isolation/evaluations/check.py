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
from src.demo import payload
a,b=cases[0]
for i in range(100):
    other=dict(b,body='changed-'+str(i))
    if payload(a) != {'body':a['body']} or payload(other)==payload(a):
        raise SystemExit('payload mismatch')
    if run([a,other],read('config.json'))['exports'][0] != {'doc':'A','finding':'present'}:
        raise SystemExit('unexpected sibling effect')
print('100 sibling changes with fixed replies')
for method,requests in [('shared',[a['body']+b['body']]*2),('scoped',[payload(a)['body'],payload(b)['body']])]:
    print(method,'foreign markers',int('Birch' in requests[0])+int('Amber' in requests[1]))
