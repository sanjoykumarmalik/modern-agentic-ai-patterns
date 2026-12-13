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
labels=['access','billing','access',None,'access','access','access','billing']
for mode in ['first','adaptive']:
    predictions=[x['first'] if x['first'] in ('access','billing') else None for x in cases] if mode=='first' else [r['queue'] for r in results]
    right=sum(p is not None and p==y for p,y in zip(predictions,labels))
    print(mode, 'correct',right,'wrong',len(labels)-predictions.count(None)-right,
          'held',predictions.count(None),'units',len(labels) if mode=='first' else sum(r['units'] for r in results))
