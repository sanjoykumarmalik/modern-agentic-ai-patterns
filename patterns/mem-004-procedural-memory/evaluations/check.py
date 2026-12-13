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
steps=['identify','check_purpose','confirm_destination','review']
n=valid=0
for length in range(5):
    for seq in product(steps,repeat=length):
        y=run(dict(cases[0],receipts=list(seq)),read('config.json'))
        ok=y['status'] in ('guide','complete')
        if ok!=(list(seq)==steps[:length]):
            raise SystemExit('unexpected prefix')
        valid+=ok
        n+=1
print(n,'histories, valid prefixes',valid)
