import json,math,re
from fractions import Fraction
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def tokens(text):return set(re.findall("[a-z0-9]+",text.lower()))

# core
def fuse(rankings,k):
    if type(k) is not int or k<1:
        raise ValueError("rank constant")
    scores={}
    for ranking in rankings:
        for rank,key in enumerate(dict.fromkeys(ranking),1):
            scores[key]=scores.get(key,Fraction())+Fraction(1,k+rank)
    return sorted(scores,key=lambda key:(-scores[key],key))
# core

def search(case):
    org,query,vector,code=case
    if (type(vector) is not list or len(vector)!=2 or
        any(type(x) not in (int,float) or not -1<=x<=1 for x in vector)
        or not math.hypot(*vector) or type(query) is not str
        or type(code) is not str or (code and code not in tokens(query))):
        raise ValueError("request")
    lex=[];dense=[]
    for key,(owner,text,v) in CFG["docs"].items():
        if owner!=org or (code and code not in tokens(text)):continue
        words=len(tokens(query)&tokens(text))
        sim=sum(x*y for x,y in zip(vector,v))/(math.hypot(*vector)*math.hypot(*v))
        if words:lex.append((-words,key))
        if sim>0:dense.append((-sim,key))
    ranks=[[key for _,key in sorted(hits)[:CFG["depth"]]] for hits in (lex,dense)]
    return dict(lexical=ranks[0],vector=ranks[1],fused=fuse(ranks,CFG["k"]))

if __name__=="__main__":
    print(json.dumps([search(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
