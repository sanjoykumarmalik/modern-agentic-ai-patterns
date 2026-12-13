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
keys=expected_keys=['A/inspect','A/preview','A/compare','B/inspect','B/map_groups','B/preview','B/compare']
false_ready=[0,0,0]
for mask in range(128):
    p=[k for i,k in enumerate(keys) if mask & (1<<i)]
    verdicts=[{'A/compare','B/compare'}.issubset(p),set(keys)==set(p),
              run(dict(cases[1],passed=p),read('config.json'))['status']=='complete']
    for j,v in enumerate(verdicts):
        false_ready[j]+=int(v and mask!=127)
print('false completions: compare-only, flat exact, hierarchical',false_ready)
