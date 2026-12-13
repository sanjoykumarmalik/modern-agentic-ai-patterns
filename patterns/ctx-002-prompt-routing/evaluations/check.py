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
gold=['late','damage',None,None,'damage','late','damage',None,None,'late','damage',None]
def score(pred):
    return dict(correct=sum(v is not None and v==g for v,g in zip(pred,gold)),
                wrong=sum(v is not None and v!=g for v,g in zip(pred,gold)),
                held=pred.count(None))
def keyword(m):
    l=any(w in m.lower() for w in ('late','overdue'))
    d=any(w in m.lower() for w in ('broke','damage'))
    return None if l==d else ('late' if l else 'damage')
print('keyword',score([keyword(x['message']) for x in cases]))
print('routed',score([r['template'].split('.')[0] if r['template'] else None for r in results]))
print('draft',score([r['template'].split('.')[0] if r['ask'] else None for r in results]))
