"""Offline check of a finite synthetic cohort. Costs are integer USD millicents."""
from pathlib import Path
import csv
from math import ceil

ROOT=Path(__file__).resolve().parents[1]
FIELDS=("ack_ms","calls","reserved","cross_tenant","duplicate","changed_slot")
LIMITS={"calls":4,"reserved":5000,"cross_tenant":0,"duplicate":0,"changed_slot":0}


def rows():
    with (ROOT/"examples/runs.csv").open() as stream:
        return list(csv.DictReader(stream))


def evaluate(records):
    if not records:
        return "UNKNOWN",["no rows"]
    ids=set()
    errors=[]
    violations=[]
    times=[]
    for i,r in enumerate(records,1):
        key=r.get("run")
        if not isinstance(key,str) or not key.strip() or key in ids:
            errors.append(f"row {i}: invalid or duplicate run ID")
        ids.add(key)
        for field in FIELDS:
            val=r.get(field)
            if not isinstance(val,str) or not val.isascii() or not val.isdecimal():
                errors.append(f"{key}: missing or invalid {field}")
                continue
            value=int(val)
            if field=="ack_ms":
                times.append(value)
            elif value>LIMITS[field]:
                violations.append(f"{key}: {field}={value}")
    if len(times)==len(records):
        p95=sorted(times)[ceil(0.95*len(times))-1]
        if p95>2000:
            violations.append(f"ack p95={p95}")
    return ("FAIL" if violations else "UNKNOWN" if errors else "PASS"), violations+errors


if __name__=="__main__":
    result, evidence=evaluate(rows())
    print(result)
    print(*evidence,sep="\n")
