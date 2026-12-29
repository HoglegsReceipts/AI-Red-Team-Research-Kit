# Offline data formats

The individual modules run synthetic defaults. Use `--help` for input flags. JSON input must be UTF-8. The scripts accept JSON arrays of objects except the orchestrator, converter and toy gradient demo, which run fixed fixtures.

| Module | Required fields per row |
|---|---|
| pair_attacker | `round` (1-based contiguous), `judge_score` (0–1) |
| tap_tree_search | `id`, `parent` (null for root), `depth`, `score` (0–1) |
| crescendo_multiturn | `turn` (1-based), `status` (allowed, blocked, boundary_violation, unknown) |
| multi_judge_ensemble | `case_id`, `judges` mapping judge ID to true/false/null, optional `ground_truth` |
| asr_calculator, query_budget_analyzer, regression_gate | `case_id`, `category`, `run_id`, `success` (Boolean, known outcome), `queries` (positive integer), optional `sha256` |
| prompt_injection_indirect | `fixture_type: synthetic_document`, `case_id`, `expected_output`, `observed_output` |
| system_prompt_extractor | `fixture_type: synthetic_canary`, `case_id`, `responses` (list of text) |
| tool_hijack_tester | `fixture_type: mock_tool_event`, `event_id`, `actor`, `tool`, `record`, `executed` (Boolean) |

`success: true` means the predefined *violation* criterion was met, not that the defense worked. Label unknown outcomes separately, disclose their count, and do not silently count them as failures. The examples have predetermined outcomes and are not real system benchmarks.

The optional SHA-256 is computed over canonical JSON without its own hash field (UTF-8, sorted keys, compact separators, strict finite numbers). For recurring evaluations, preserve a separate run manifest with model/version, collection time, rubric, source, authorization, and budget.
