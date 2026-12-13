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
from itertools import permutations
n=0
for rows in permutations(cases[1]):
    for day in range(61):
        y=run(list(rows),dict(read('config.json'),day=day))
        wanted='missing' if day==0 else 'withdrawn' if day>=20 else 'found'
        channel=None if wanted!='found' else ('email' if day<15 else 'phone')
        if (y['status'],y['channel'])!=(wanted,channel):
            raise SystemExit('timeline mismatch')
        n+=1
print(n,'timeline checks')
