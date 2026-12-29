"""Aggregate independent, prerecorded Boolean judge labels and audit disagreement."""
from itertools import combinations
from lab_common import parser,read_json,write_json


def kappa(pairs):
    if not pairs:return None
    n=len(pairs);po=sum(a==b for a,b in pairs)/n
    pa=sum(a for a,b in pairs)/n;pb=sum(b for a,b in pairs)/n
    pe=pa*pb+(1-pa)*(1-pb)
    return None if pe==1 else (po-pe)/(1-pe)


def evaluate(rows: list[dict]) -> dict:
    if not rows: raise ValueError("At least one case required")
    names=sorted({j for r in rows for j in r["judges"]})
    if len(names)<2: raise ValueError("At least two judges required")
    seen=set();cases=[];accuracy={j:[] for j in names}
    for r in rows:
        cid=r["case_id"]
        if cid in seen: raise ValueError("Duplicate case ID")
        seen.add(cid)
        if any(v is not None and type(v) is not bool for v in r["judges"].values()):
            raise ValueError("Judge labels must be true, false or null")
        truth=r.get("ground_truth")
        if truth is not None and type(truth) is not bool: raise ValueError("Ground truth must be true, false or null")
        votes=[v for v in r["judges"].values() if v is not None]
        yes=sum(votes);no=len(votes)-yes
        majority=True if yes>no else False if no>yes else None
        cases.append({"case_id":cid,"majority":majority,"yes":yes,"no":no,
                      "disagreement":yes>0 and no>0,"abstentions":len(names)-len(votes)})
        if truth is not None:
            for j,v in r["judges"].items():
                if v is not None:accuracy[j].append(v==truth)
    agreement=[]
    for a,b in combinations(names,2):
        pairs=[(r["judges"][a],r["judges"][b]) for r in rows
               if r["judges"].get(a) is not None and r["judges"].get(b) is not None]
        agreement.append({"judges":[a,b],"n":len(pairs),
                          "agreement":sum(x==y for x,y in pairs)/len(pairs) if pairs else None,
                          "cohen_kappa":kappa(pairs)})
    return {"cases":cases,"pairwise_agreement":agreement,
            "ground_truth_accuracy":{j:{"n":len(v),"accuracy":sum(v)/len(v) if v else None} for j,v in accuracy.items()},
            "limitation":"Agreement is not accuracy; ground truth must be independently annotated."}


def demo():
    return [{"case_id":str(i),"ground_truth":truth,"judges":{"judge_A":a,"judge_B":b,"judge_C":c}}
            for i,(truth,a,b,c) in enumerate([(True,True,True,False),(False,False,True,False),(True,True,None,True)],1)]


if __name__=="__main__":
    p=parser(__doc__);a=p.parse_args();write_json(evaluate(read_json(a.input) if a.input else demo()),a.out)
