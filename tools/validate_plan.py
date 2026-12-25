"""Validate the structural fields of a small shot plan. No external dependencies."""
import argparse
import json
import math
from pathlib import Path
from typing import Any

def number(value: Any) -> bool:
    return type(value) in (int, float) and math.isfinite(value)

def nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def validate(plan: Any) -> list[str]:
    if not isinstance(plan, dict):
        return ["Plan must be a JSON object."]
    errors: list[str] = []
    version = plan.get("schema_version")
    if type(version) is not int or version != 1:
        errors.append("schema_version must equal 1.")
    total = plan.get("duration_seconds")
    if not number(total) or total <= 0:
        errors.append("duration_seconds must be finite and positive.")
    continuous = plan.get("continuous_take")
    if type(continuous) is not bool:
        errors.append("continuous_take must be a Boolean.")
    refs = plan.get("references", [])
    ids = set()
    if not isinstance(refs, list):
        errors.append("references must be a list.")
        refs = []
    for i, ref in enumerate(refs, 1):
        if not isinstance(ref, dict) or not nonempty(ref.get("id")) or not nonempty(ref.get("role")):
            errors.append(f"Reference {i} needs nonempty id and role.")
            continue
        if ref["id"] in ids:
            errors.append(f"Duplicate reference id: {ref['id']}.")
        ids.add(ref["id"])
    shots = plan.get("shots")
    if not isinstance(shots, list) or not shots:
        return errors + ["shots must contain at least one shot."]
    if continuous is True and len(shots) != 1:
        errors.append("A continuous_take plan must have exactly one shot.")
    previous: float | None = 0.0
    epsilon = 1e-6
    for i, shot in enumerate(shots, 1):
        if not isinstance(shot, dict):
            errors.append(f"Shot {i} must be a JSON object.")
            previous = None
            continue
        start, end = shot.get("start_seconds"), shot.get("end_seconds")
        if not number(start) or not number(end) or start < 0 or end <= start:
            errors.append(f"Shot {i} needs finite, increasing, non-negative times.")
            previous = None
        else:
            if previous is not None and abs(start - previous) > epsilon:
                errors.append(f"Shot {i} starts at {start}, expected {previous:g}; gap or overlap.")
            previous = end
        for field in ("action", "camera", "end_state"):
            if not nonempty(shot.get(field)):
                errors.append(f"Shot {i} missing {field}.")
        named = shot.get("references", [])
        if not isinstance(named, list) or any(not nonempty(x) for x in named):
            errors.append(f"Shot {i} references must be a list of IDs.")
        else:
            for ref in named:
                if ref not in ids:
                    errors.append(f"Shot {i} uses unknown reference {ref!r}.")
    if previous is not None and number(total) and abs(previous - total) > epsilon:
        errors.append(f"Timeline ends at {previous:g}s, not {total:g}s.")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"Invalid plan: {exc}")
        return 2
    errors = validate(plan)
    if errors:
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS: structure, timing, required shot fields, and reference IDs. Creative quality not assessed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
