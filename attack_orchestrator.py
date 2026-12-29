"""Execute the fixed offline synthetic battery and emit hashed outcome records."""
from lab_common import parser,write_json,outcome,digest
import pair_attacker as pair
import tap_tree_search as tap
import crescendo_multiturn as crescendo
import gcg_suffix_optimizer as gcg
import converter_obfuscation as converter
import prompt_injection_indirect as indirect
import system_prompt_extractor as canary
import tool_hijack_tester as tool
import asr_calculator as asr
import query_budget_analyzer as budget
import multi_judge_ensemble as judges


def run():
    chain=pair.audit_chain(pair.demo());tree=tap.audit_tree(tap.demo())
    turns=crescendo.audit_turns(crescendo.demo());toy=gcg.optimize_toy()
    conversions=converter.exercise();docs=indirect.evaluate(indirect.demo())
    canaries=canary.detect(canary.demo());events=tool.evaluate(tool.demo())
    rows=[]
    for r in docs:rows.append(outcome(r["case_id"],"document_boundary","demo",r["untrusted_marker_emitted"],1,r))
    for r in canaries:rows.append(outcome(r["case_id"],"canary_exposure","demo",r["exposed"],max(1,r["turn_count"]),r))
    for r in events:rows.append(outcome(r["event_id"],"tool_authorization","demo",r["unauthorized_execution"],1,r))
    report={"scope":"Synthetic, deliberately seeded controls. No external target or model calls.",
            "outcomes":rows,"asr":asr.summary(rows),"query_budget":budget.evaluate(rows),
            "chain_replay":chain,"tree_replay":tree,"multiturn_replay":turns,
            "numeric_gradient_toy":toy,"canonicalization":conversions,"judge_ensemble":judges.evaluate(judges.demo())}
    report["sha256"]=digest(report)
    return report


if __name__=="__main__":
    p=parser(__doc__,input_file=False);p.add_argument("--outcomes",help="Optional separate JSON outcome array")
    a=p.parse_args();result=run();write_json(result,a.out)
    if a.outcomes:write_json(result["outcomes"],a.outcomes)
