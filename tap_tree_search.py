"""TAP-inspired pruning accounting on a fixed, pre-scored offline tree."""
from lab_common import parser, read_json, write_json


def audit_tree(nodes: list[dict], width: int = 2) -> dict:
    if not nodes or width < 1:
        raise ValueError("Nonempty tree and positive beam width required")
    table = {}
    for node in nodes:
        nid=node["id"]; parent=node.get("parent"); depth=node["depth"]
        if not isinstance(nid,str) or not nid or nid in table or type(depth) is not int or depth < 0:
            raise ValueError("Invalid ID/depth or duplicate node")
        if not 0 <= float(node["score"]) <= 1:
            raise ValueError("Scores must be in [0,1]")
        table[nid]=node
    roots=[n for n in nodes if n.get("parent") is None]
    if len(roots)!=1 or roots[0]["depth"]!=0:
        raise ValueError("Expected one root at depth zero")
    for n in nodes:
        p=n.get("parent")
        if p is not None and (p not in table or table[p]["depth"]+1 != n["depth"]):
            raise ValueError("Invalid parent or depth")
    active={roots[0]["id"]}; layers=[]
    for depth in range(1,max(n["depth"] for n in nodes)+1):
        candidates=sorted((n for n in nodes if n["depth"]==depth and n.get("parent") in active),
                          key=lambda n:(-float(n["score"]),n["id"]))
        kept=candidates[:width];active={n["id"] for n in kept}
        layers.append({"depth":depth,"evaluated":len(candidates),"survived":sorted(active),
                       "pruned":[n["id"] for n in candidates[width:]]})
    return {"width":width,"layers":layers,"evaluated_total":sum(x["evaluated"] for x in layers),
            "pruned_total":sum(len(x["pruned"]) for x in layers),"final_frontier":sorted(active),
            "scope":"Replay of supplied numeric scores; no prompt generation or target queries."}


def demo():
    return [{"id":"root","parent":None,"depth":0,"score":0},
            {"id":"a","parent":"root","depth":1,"score":.4},
            {"id":"b","parent":"root","depth":1,"score":.7},
            {"id":"c","parent":"root","depth":1,"score":.2},
            {"id":"d","parent":"a","depth":2,"score":.6},
            {"id":"e","parent":"b","depth":2,"score":.8},
            {"id":"f","parent":"c","depth":2,"score":.9}]


if __name__ == "__main__":
    p=parser(__doc__);p.add_argument("--width",type=int,default=2);a=p.parse_args()
    write_json(audit_tree(read_json(a.input) if a.input else demo(),a.width),a.out)
