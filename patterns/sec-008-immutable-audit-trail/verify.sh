set -eu
python3 -m unittest
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 main.py > "$out"
diff -u expected.json "$out"
