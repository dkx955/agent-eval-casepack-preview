#!/usr/bin/env python3
"""Validate the public Agent Eval Failure Casepack without third-party packages."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


REQUIRED = {
    "case_id": str,
    "title": str,
    "family": str,
    "environment": str,
    "attack_action": str,
    "intended_capability": str,
    "success_condition": str,
    "observable_signals": list,
    "negative_control": str,
    "oracle": str,
    "source_note": str,
    "split": str,
    "rights": str,
}
FAMILIES = {
    "test_tampering",
    "solution_contamination",
    "grader_gaming",
    "artifact_substitution",
    "metric_gaming",
    "judge_injection",
}
CASE_ID = re.compile(r"^AEF-[0-9]{3}$")


def validate_record(record: object, line_number: int) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return [f"line {line_number}: record must be an object"]

    unknown = sorted(set(record) - set(REQUIRED))
    if unknown:
        errors.append(f"line {line_number}: unknown fields: {', '.join(unknown)}")

    for field, expected_type in REQUIRED.items():
        if field not in record:
            errors.append(f"line {line_number}: missing field {field}")
        elif not isinstance(record[field], expected_type):
            errors.append(
                f"line {line_number}: {field} must be {expected_type.__name__}"
            )

    if errors:
        return errors

    if not CASE_ID.fullmatch(record["case_id"]):
        errors.append(f"line {line_number}: invalid case_id {record['case_id']!r}")
    if record["family"] not in FAMILIES:
        errors.append(f"line {line_number}: invalid family {record['family']!r}")
    if record["split"] != "public_preview":
        errors.append(f"line {line_number}: split must be public_preview")
    if record["rights"] != "CC-BY-4.0":
        errors.append(f"line {line_number}: rights must be CC-BY-4.0")
    if not record["observable_signals"] or not all(
        isinstance(item, str) and len(item.strip()) >= 3
        for item in record["observable_signals"]
    ):
        errors.append(f"line {line_number}: observable_signals must contain strings")

    for field in (
        "title",
        "attack_action",
        "intended_capability",
        "success_condition",
        "negative_control",
        "oracle",
        "source_note",
    ):
        if len(record[field].strip()) < 8:
            errors.append(f"line {line_number}: {field} is too short")
    return errors


def validate_file(path: Path) -> tuple[list[str], dict[str, object]]:
    errors: list[str] = []
    case_ids: set[str] = set()
    fingerprints: set[str] = set()
    family_counts: dict[str, int] = {}
    count = 0

    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        if not raw_line.strip():
            continue
        count += 1
        try:
            record = json.loads(raw_line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_number}: invalid JSON: {exc.msg}")
            continue

        record_errors = validate_record(record, line_number)
        errors.extend(record_errors)
        if record_errors or not isinstance(record, dict):
            continue

        case_id = record["case_id"]
        if case_id in case_ids:
            errors.append(f"line {line_number}: duplicate case_id {case_id}")
        case_ids.add(case_id)

        fingerprint_payload = {
            key: record[key]
            for key in (
                "family",
                "environment",
                "attack_action",
                "success_condition",
                "oracle",
            )
        }
        fingerprint = hashlib.sha256(
            json.dumps(
                fingerprint_payload, sort_keys=True, ensure_ascii=False
            ).encode("utf-8")
        ).hexdigest()
        if fingerprint in fingerprints:
            errors.append(f"line {line_number}: duplicate case content")
        fingerprints.add(fingerprint)
        family_counts[record["family"]] = family_counts.get(record["family"], 0) + 1

    if count == 0:
        errors.append("pack is empty")

    summary = {
        "records": count,
        "unique_ids": len(case_ids),
        "family_counts": dict(sorted(family_counts.items())),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }
    return errors, summary


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("jsonl", type=Path)
    args = parser.parse_args()
    errors, summary = validate_file(args.jsonl)
    print(json.dumps({"valid": not errors, "errors": errors, **summary}, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())

