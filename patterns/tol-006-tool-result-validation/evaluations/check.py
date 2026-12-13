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
n=accepted=0
for tenant,account,request,t in product(['north','south'],['C01','C02'],['q7','q6'],range(88,103)):
    data=dict(cases[0]['data'],tenant=tenant,account=account,request=request,observed=t)
    y=run(dict(ok=True,data=data),read('config.json'))
    valid=(tenant,account,request)==('north','C01','q7') and 90<=t<=100
    if (y['record'] is not None)!=valid:
        raise SystemExit('unexpected export')
    accepted+=valid
    n+=1
print(n,'replies, verified',accepted)
