"""Project untrusted annotations into a fixed read-only view."""
import json
from pathlib import Path

# excerpt
def project(row, cfg):
    source, revision, proposal = row
    def hold(reason):
        return dict(mode="review", reason=reason, annotations=[])
    if source != cfg["source"] or type(revision) is not int or revision != cfg["rev"]:
        return hold("source")
    if type(proposal) is not list or not 1 <= len(proposal) <= cfg["max"]:
        return hold("size")
    annotations = []
    seen = set()
    for item in proposal:
        if type(item) is not dict or set(item) != {"span","label"}:
            return hold("shape")
        span, label = item["span"], item["label"]
        if type(span) is not str or span not in cfg["spans"] or span in seen:
            return hold("reference")
        if label not in cfg["labels"]:
            return hold("label")
        seen.add(span)
        annotations.append([span,label])
    return dict(mode="preview",reason=None,annotations=annotations)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([project(x,read("config")) for x in read("cases")],indent=2))
