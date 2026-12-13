import json, subprocess, sys
from pathlib import Path
actual=json.loads(subprocess.check_output([sys.executable,"src/main.py"]))
expected=json.loads(Path("examples/expected.json").read_text())
if actual != expected:
    raise SystemExit("Replay mismatch. Inspect config and input before accepting changes.")
for i,result in enumerate(actual):
    print(i+1,result)
