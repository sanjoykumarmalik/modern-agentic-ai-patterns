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
n=sent=0
for enabled,consent,now,used,fault in product([False,True],[False,True],[9,10],[0,1,2],[None,'policy','timeout']):
    x=dict(cases[0],approval=cases[0]['approval'] if consent else None,now=now,used=used,fault=fault)
    y=run(x,dict(read('config.json'),enabled=enabled))
    allowed=enabled and consent and now==9 and used<2 and fault!='policy'
    if y['calls']!=int(allowed) or y['used']!=used+int(allowed):
        raise SystemExit('admission mismatch')
    n+=1
    sent+=y['calls']
print(n,'decision combinations, attempts',sent)
