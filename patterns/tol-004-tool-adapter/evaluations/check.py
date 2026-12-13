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
count=0
for i in (1,2):
    key='C%02d'%i
    for a,b,stage in [('N',10,'new'),('Q',20,'qualified'),('C',90,'closed')]:
        for provider,reply in [('alpha',dict(workspace='north',contact=key,stage=a)),('beta',dict(org=7,number=i,phase=b))]:
            y=run(dict(adapter=provider,query=dict(customer_id=key),reply=reply),read('config.json'))
            if y['lead']!=dict(customer_id=key,stage=stage):
                raise SystemExit('provider parity mismatch')
            count+=1
print(count,'provider mappings')
