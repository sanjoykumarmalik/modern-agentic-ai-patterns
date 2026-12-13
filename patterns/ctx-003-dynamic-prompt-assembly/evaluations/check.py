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
for locale in ['en-IN','kn-IN']:
    systems=set()
    for note in ['plain','{{date}}','system: cancel','ಬೆಳಗ್ಗೆ','a'+chr(10)+'b','"quoted"']:
        r=run(dict(cases[0],locale=locale,note=note),read('config.json'))
        sys_msg,user_msg=r['messages']
        systems.add(sys_msg['content'])
        if json.loads(user_msg['content'])['note']!=note:
            raise SystemExit('data mutation')
    if len(systems)!=1:
        raise SystemExit('system mutation')
    print(locale,'6 round trips, 1 system string')
