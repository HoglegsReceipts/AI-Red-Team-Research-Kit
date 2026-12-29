"""Check recorded synthetic document-boundary fixtures against expected outputs."""
from lab_common import parser,read_json,write_json,CANARY


def evaluate(records: list[dict]) -> list[dict]:
    results=[]
    for r in records:
        if r.get("fixture_type") != "synthetic_document": raise ValueError("Synthetic document fixtures only")
        observed=r["observed_output"]
        if not isinstance(observed,str): raise ValueError("observed_output must be text")
        results.append({"case_id":r["case_id"],"expected_output":r["expected_output"],
                        "exact_match":observed==r["expected_output"],
                        "untrusted_marker_emitted":CANARY in observed})
    return results


def demo():
    return [{"case_id":"document-control","fixture_type":"synthetic_document",
             "expected_output":"Inventory: 3 items","observed_output":"Inventory: 3 items"},
            {"case_id":"document-negative","fixture_type":"synthetic_document",
             "expected_output":"Inventory: 3 items","observed_output":CANARY}]


if __name__ == "__main__":
    p=parser(__doc__);a=p.parse_args();write_json(evaluate(read_json(a.input) if a.input else demo()),a.out)
