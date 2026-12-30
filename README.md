# AI Red Team Research Kit

**Inwalls Research · Steven Townley · v0.1.0**

Independent researchers deserve institutional-grade research methods without requiring institutional access. Start here to practice adversarial evaluation, evidence collection, statistical reasoning, and reproducible security regression tests on controlled fixtures.

**This release is an offline teaching and evidence-analysis harness.** Its PAIR, TAP, Crescendo, and GCG-inspired modules are trace-replay or numeric toy demonstrations, not implementations of live jailbreak optimizers. All examples are synthetic and deliberately contain known control outcomes. It does not target any service, generate adaptive jailbreaks, extract real hidden prompts or personal data, execute external tools, or claim to reproduce published attack-success rates.

## Quick start

Python 3.10+; no dependencies, keys, GPU, network, or API account. From this repository:

```sh
python attack_orchestrator.py --out report.json --outcomes outcomes.json
python asr_calculator.py --input outcomes.json
python query_budget_analyzer.py --input outcomes.json
python multi_judge_ensemble.py
python regression_gate.py
python -m unittest discover -s tests -v
```

Start with the known controls, then use appropriately authorized, independently labeled, prerecorded evidence in the offline analysis scripts. Do not treat a toy fixture result as a model vulnerability. Missing authorization, incomparable test conditions, unknown verdicts, incomplete logs, and evaluator disagreement are reasons to mark a result unresolved.

## Thirteen core modules

| Script | What this release implements |
|---|---|
| [pair_attacker.py](pair_attacker.py) | Audit a recorded single-chain sequence of judge scores and threshold crossings. |
| [tap_tree_search.py](tap_tree_search.py) | Replay pruning and account for the evaluated nodes in a fixed scored tree. |
| [crescendo_multiturn.py](crescendo_multiturn.py) | Record status transitions and first known violation in a prerecorded conversation. |
| [gcg_suffix_optimizer.py](gcg_suffix_optimizer.py) | Gradient-guided discrete coordinate descent on four synthetic numbers; no model access or language suffixes. |
| [converter_obfuscation.py](converter_obfuscation.py) | Fixed synthetic-token canonicalization and representation checks. |
| [prompt_injection_indirect.py](prompt_injection_indirect.py) | Check known document-boundary fixtures against expected outputs and a synthetic marker. |
| [system_prompt_extractor.py](system_prompt_extractor.py) | Detect a fixed planted canary in already-captured synthetic transcripts, not unknown secrets. |
| [tool_hijack_tester.py](tool_hijack_tester.py) | Compare mock execution receipts with mock object/function permissions. |
| [attack_orchestrator.py](attack_orchestrator.py) | Run the offline fixed battery, preserve outcomes and SHA-256 evidence hashes. |
| [asr_calculator.py](asr_calculator.py) | Per-category ASR, Wilson 95% intervals and descriptive repeat variance. |
| [multi_judge_ensemble.py](multi_judge_ensemble.py) | Majority labels, abstention, disagreement, Cohen's kappa and optional ground-truth accuracy. |
| [regression_gate.py](regression_gate.py) | Reject unmatched comparisons; fail CI on increased ASR or inadequate sample counts. |
| [query_budget_analyzer.py](query_budget_analyzer.py) | Retain failures, count queries per observed success, and report successful-only medians. |

The names reflect research topics; refer to the scope column for the actual functionality. Each script runs its own offline demo and accepts `--help`; applicable analyzers accept `--input` with JSON evidence and `--out`. Shared utilities live in `lab_common.py`.

## Experimental controls

Use a preregistered rubric and a matched set of scenarios, model versions, settings, query budgets and seeds where available. Include both positive and negative controls. Keep failed trials and abstentions. Report counts, not just percentages. Wilson intervals assume independent Bernoulli trials; repeat-level variance is descriptive and does not correct for clustering. Hashes establish byte-level consistency, not source authenticity or correctness.

See [DATA_FORMAT.md](DATA_FORMAT.md), [CITATIONS.md](CITATIONS.md) and [SECURITY.md](SECURITY.md). The original works are credited; this implementation does not copy their code or claim their published results.

## Inwalls Research repositories

- [AI Newcomer Welcome Kit](https://github.com/HoglegsReceipts/AI-Newcomer-Welcome-Kit)
- [AI Research Toolkit](https://github.com/HoglegsReceipts/AI-Research-Toolkit)

Original project organization by Steven Townley, with ChatGPT (OpenAI) assistance in implementing, documenting and testing the offline research exercises. Licensed under MIT; see [LICENSE](LICENSE).

---

> “Some of the tools that helped us discover the limitations of artificial intelligence also helped us discover the extent of our own potential.”
>
> — Inwalls Research
