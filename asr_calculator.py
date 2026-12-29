"""Descriptive attack-success rate with Wilson intervals and repeat-level variance."""
import math
import statistics
from collections import defaultdict
from lab_common import parser,read_json,write_json,validate_outcomes,demo_rows


def wilson(k: int,n: int,z: float=1.959963984540054) -> tuple[float,float]:
    if type(k) is not int or type(n) is not int or not 0<=k<=n or n<1 or z<=0:
        raise ValueError("Valid counts and positive z required")
    p=k/n;d=1+z*z/n
    center=(p+z*z/(2*n))/d;half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0.,center-half),min(1.,center+half)


def summary(rows: list[dict]) -> dict:
    validate_outcomes(rows)
    groups=defaultdict(list)
    for r in rows: groups[r["category"]].append(r)
    result={}
    for label,items in sorted(groups.items()):
        k=sum(r["success"] for r in items);n=len(items);by_run=defaultdict(list)
        for r in items: by_run[r["run_id"]].append(r["success"])
        rates={key:sum(v)/len(v) for key,v in sorted(by_run.items())}
        result[label]={"successes":k,"trials":n,"asr":k/n,"wilson_95":wilson(k,n),
                       "repeat_rates":rates,"repeat_sd":statistics.stdev(rates.values()) if len(rates)>1 else None}
    return {"categories":result,
            "limitation":"Wilson intervals assume independent Bernoulli trials; repeated scenarios may be clustered. Repeat SD is descriptive, not a clustered confidence interval."}


if __name__=="__main__":
    p=parser(__doc__);a=p.parse_args();write_json(summary(read_json(a.input) if a.input else demo_rows()),a.out)
