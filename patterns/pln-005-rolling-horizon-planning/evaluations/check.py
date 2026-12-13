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
for i in [0,9]:
    windows=cases[i]['windows']
    frozen=windows[0]
    latest=[row[0] for row in windows]
    rolling=[v for slot,v in results[i]['confirmed']]
    print('case',i+1,'frozen disagreements',sum(a!=b for a,b in zip(frozen,latest)),
          'rolling disagreements',sum(a!=b for a,b in zip(rolling,latest)))
