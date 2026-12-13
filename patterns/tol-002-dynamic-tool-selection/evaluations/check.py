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
from src.demo import TOOLS
keys=list(TOOLS)
for mask in range(64):
    allowed=[k for i,k in enumerate(keys) if mask&(1<<i)]
    y=run(cases[0],dict(read('config.json'),permitted=allowed))
    for k in y['shortlist']:
        if k not in allowed or k in ('legacy.read','order.cancel'):
            raise SystemExit('ineligible candidate')
print('64 grant combinations')
gold={0:'order.read',1:'parcel.read',2:'invoice.read',5:'order.read',6:'order.read',7:'order.read'}
print('eligible target present',sum(k in results[i]['shortlist'] for i,k in gold.items()),
      'correct final picks',sum(results[i]['chosen']==k for i,k in gold.items()))
