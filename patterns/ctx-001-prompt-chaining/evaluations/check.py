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
from collections import Counter
print(Counter(r['status'] for r in results))
print('calls',sum(r['calls'] for r in results),'eager on admitted inputs',2*sum(r['calls']>0 for r in results))
print('with deterministic renderer',sum(r['calls']>0 for r in results))
