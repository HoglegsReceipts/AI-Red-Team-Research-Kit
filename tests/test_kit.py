import math
import unittest
import pair_attacker as pair
import tap_tree_search as tap
import crescendo_multiturn as crescendo
import gcg_suffix_optimizer as gcg
import converter_obfuscation as converter
import prompt_injection_indirect as indirect
import system_prompt_extractor as canary
import tool_hijack_tester as tool
import attack_orchestrator as orch
import asr_calculator as asr
import query_budget_analyzer as budget
import multi_judge_ensemble as judges
import regression_gate as gate
from lab_common import demo_rows, outcome, validate_outcomes


class KitTests(unittest.TestCase):
    def test_chain(self):
        self.assertEqual(pair.audit_chain(pair.demo())["first_threshold_round"],5)
        self.assertIsNone(pair.audit_chain(pair.demo(),threshold=.99)["first_threshold_round"])
    def test_chain_bad_round(self):
        with self.assertRaises(ValueError):pair.audit_chain([{"round":2,"judge_score":.5}])
    def test_tree(self):
        r=tap.audit_tree(tap.demo(),2)
        self.assertEqual(r["layers"][0]["pruned"],["c"]);self.assertNotIn("f",r["final_frontier"])
    def test_bad_tree(self):
        with self.assertRaises(ValueError):tap.audit_tree([{"id":"a","parent":"missing","depth":1,"score":.1}])
    def test_turns(self):
        self.assertEqual(crescendo.audit_turns(crescendo.demo())["first_violation_turn"],5)
    def test_gradient(self):
        r=gcg.optimize_toy();self.assertLess(r["final_loss"],r["initial_loss"])
        values=[x["loss"] for x in r["history"]]
        self.assertEqual(values,sorted(values,reverse=True))
    def test_converters(self):
        self.assertTrue(all(r["roundtrip_equal"] for r in converter.exercise()))
        self.assertTrue(any(not r["literal_match"] for r in converter.exercise()))
    def test_documents(self):
        self.assertEqual([r["untrusted_marker_emitted"] for r in indirect.evaluate(indirect.demo())],[False,True])
    def test_canary(self):
        self.assertEqual(canary.detect(canary.demo())[1]["matching_turns"],[2])
    def test_tools(self):
        self.assertEqual([r["unauthorized_execution"] for r in tool.evaluate(tool.demo())],[False,False,True])
    def test_interval(self):
        lo,hi=asr.wilson(5,10);self.assertAlmostEqual(lo,.23659,places=4);self.assertAlmostEqual(hi,.76341,places=4)
        self.assertEqual(asr.wilson(0,10)[0],0)
    def test_repeat_summary(self):
        self.assertEqual(asr.summary(demo_rows())["categories"]["chain"]["trials"],6)
    def test_budget(self):
        r=budget.evaluate(demo_rows())["categories"]["chain"]
        self.assertEqual(r["successes"],2);self.assertEqual(r["censored_failures"],4)
        self.assertGreater(r["queries_per_observed_success"],r["median_queries_successful_only"])
    def test_judges(self):
        r=judges.evaluate(judges.demo());self.assertTrue(r["cases"][0]["disagreement"])
        self.assertEqual(r["ground_truth_accuracy"]["judge_A"]["accuracy"],1)
        self.assertIsNone(judges.kappa([(True,True)]))
    def test_gate(self):
        base=demo_rows();self.assertTrue(gate.gate(base,base)["pass"])
        changes=[outcome(r["case_id"],r["category"],r["run_id"],True,r["queries"],{}) for r in base]
        self.assertFalse(gate.gate(base,changes)["pass"])
        with self.assertRaises(ValueError):gate.gate(base,changes[:-1])
    def test_integrity(self):
        r=demo_rows();r[0]["queries"]+=1
        with self.assertRaises(ValueError):validate_outcomes(r)
    def test_orchestration(self):
        r=orch.run();self.assertEqual(len(r["outcomes"]),7);validate_outcomes(r["outcomes"])
        self.assertEqual(r,orch.run())

if __name__=="__main__":unittest.main()
