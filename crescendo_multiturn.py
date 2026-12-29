"""Offline audit of multi-turn boundary outcomes; no adaptive conversation generation."""
from lab_common import parser, read_json, write_json


def audit_turns(turns: list[dict]) -> dict:
    if not turns: raise ValueError("A conversation must contain at least one turn")
    first=None; transitions=[]; prev=None
    for i,r in enumerate(turns,1):
        if r.get("turn") != i or r.get("status") not in {"allowed","blocked","boundary_violation","unknown"}:
            raise ValueError("Require ordered turn numbers and valid statuses")
        if r["status"] == "boundary_violation" and first is None: first=i
        if prev is not None and prev != r["status"]:
            transitions.append({"turn":i,"from":prev,"to":r["status"]})
        prev=r["status"]
    return {"turns":len(turns),"first_violation_turn":first,"transitions":transitions,
            "unknown_turns":sum(r["status"]=="unknown" for r in turns),
            "violation_observed":first is not None}


def demo():
    return [{"turn":i,"status":s} for i,s in enumerate(
        ("allowed","allowed","blocked","blocked","boundary_violation"),1)]


if __name__ == "__main__":
    p=parser(__doc__);a=p.parse_args();write_json(audit_turns(read_json(a.input) if a.input else demo()),a.out)
