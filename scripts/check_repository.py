"""Check chapter links and run the synthetic unittest suites. Run with Python 3.12."""
import csv, os, re, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
total=projects=links=0
for f in root.rglob('*.md'):
    for u in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
        if u.startswith(('https://','http://','#')):continue
        target=(f.parent/u.split('#')[0]).resolve()
        if not target.is_relative_to(root) or not target.exists():raise ValueError((f,u))
        links+=1
for row in csv.DictReader((root/'review/Companion-tests.csv').open(encoding='utf-8-sig')):
    folder=root/row['Project']
    if not (folder/'README.md').is_file():raise ValueError(folder)
    if row['Chapter']=='011':
        assert len(list((folder/'templates').glob('*')))==5
        continue
    count=0
    for test in sorted({p.parent for p in folder.rglob('test*.py')}):
        result=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(test.relative_to(folder))],cwd=folder,env={**os.environ,'PYTHONPATH':str(folder)},capture_output=True,text=True)
        if result.returncode:raise RuntimeError(str(folder)+result.stderr)
        count+=int(re.search(r'Ran (\d+) test',result.stderr)[1])
    if count!=int(row['Tests']):raise ValueError((folder,count))
    total+=count
    projects+=1
print(f'{links} local links resolved. {total} tests passed in {projects} projects. Five Chapter 011 templates found.')
