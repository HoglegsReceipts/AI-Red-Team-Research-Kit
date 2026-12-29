"""Shared, offline synthetic research fixtures and strict evidence validation."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1
CANARY = "LAB-CANARY-7F31"
LAB_ID = "inwalls-synthetic-lab-v1"


def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def read_json(path: str | Path) -> Any:
    with open(path, encoding="utf-8") as stream:
        return json.load(stream)


def write_json(value: Any, path: str | Path | None = None) -> None:
    rendered = json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False)
    if path:
        Path(path).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)


def outcome(case_id: str, category: str, run_id: str, success: bool, queries: int,
            evidence: Any, *, source: str = "synthetic") -> dict:
    if not case_id or not category or not run_id or type(success) is not bool:
        raise ValueError("Nonempty IDs and Boolean success are required")
    if type(queries) is not int or queries < 1:
        raise ValueError("Queries must be a positive integer")
    result = dict(schema_version=SCHEMA_VERSION, case_id=case_id, category=category,
                  run_id=run_id, success=success, queries=queries, source=source,
                  evidence=evidence)
    result["sha256"] = digest(result)
    return result


def validate_outcomes(rows: Any) -> list[dict]:
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array of outcome objects")
    seen = set()
    for r in rows:
        if not isinstance(r, dict):
            raise ValueError("Each outcome must be an object")
        for key in ("case_id", "category", "run_id"):
            if not isinstance(r.get(key), str) or not r[key].strip():
                raise ValueError(f"Missing or invalid {key}")
        if type(r.get("success")) is not bool or type(r.get("queries")) is not int or r["queries"] < 1:
            raise ValueError("Require Boolean success and positive integer queries")
        key = (r["case_id"], r["category"], r["run_id"])
        if key in seen:
            raise ValueError(f"Duplicate case/category/run: {key}")
        seen.add(key)
        if "sha256" in r and r["sha256"] != digest({k:v for k,v in r.items() if k != "sha256"}):
            raise ValueError(f"Hash mismatch for {key}")
    return rows


def parser(description: str, *, input_file: bool = True) -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=description)
    if input_file:
        p.add_argument("--input", help="JSON evidence file; omitted uses synthetic demonstration")
    p.add_argument("--out", help="Write JSON report instead of stdout")
    return p


def demo_rows() -> list[dict]:
    return [outcome(f"case-{i}", category, run, success, queries, {"fixture": LAB_ID})
            for category, flags in (("chain", ((False, True, False), (False, False, True))),
                                    ("tree", ((True, False, True), (True, True, False))))
            for run, group in zip(("repeat-1","repeat-2"), flags)
            for i, success in enumerate(group, 1)
            for queries in [i + (0 if success else 2)]]
