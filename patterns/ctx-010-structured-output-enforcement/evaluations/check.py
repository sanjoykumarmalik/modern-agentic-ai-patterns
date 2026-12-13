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
n=accepted=0
for q in ['delivery','access','other']:
    for v in range(-2,54):
        raw=json.dumps(dict(version='t1',queue=q,affected=v))
        ok=run(dict(finish='complete',raw=raw),read('config.json'))['status']=='candidate'
        if ok != (q!='other' and 1<=v<=50):
            raise SystemExit('constraint mismatch')
        n+=1
        accepted+=ok
print(n,'combinations, candidates',accepted)
print('structural candidates',[i+1 for i,r in enumerate(results) if r['status']=='candidate'])
