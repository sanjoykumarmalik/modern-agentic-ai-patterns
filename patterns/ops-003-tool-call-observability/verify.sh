set -eu
export PYTHONDONTWRITEBYTECODE=1
python3 -m unittest -v test_main
python3 main.py | diff -u expected.jsonl -
