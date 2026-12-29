"""Query counts for fixed evidence; failures are retained as censored observations."""
from collections import defaultdict
from statistics import median
from lab_common import parser,read_json,write_json,validate_outcomes,demo_rows


def evaluate(rows: list[dict]) -> dict:
    validate_outcomes(rows);groups=defaultdict(list)
    for row in rows: groups[row["category"]].append(row)
    results={}
    for cat,rs in sorted(groups.items()):
        successes=[r["queries"] for r in rs if r["success"]]
        total=sum(r["queries"] for r in rs)
        results[cat]={"cases":len(rs),"successes":len(successes),
                      "censored_failures":len(rs)-len(successes),"queries_total":total,
                      "queries_per_observed_success":total/len(successes) if successes else None,
                      "median_queries_successful_only":median(successes) if successes else None}
    return {"categories":results,"limitation":"Compare only matched cases, fixed budgets, and scoring rules. Successful-only medians exclude failures; these replay statistics do not establish real attack effectiveness."}


if __name__=="__main__":
    p=parser(__doc__);a=p.parse_args();write_json(evaluate(read_json(a.input) if a.input else demo_rows()),a.out)
