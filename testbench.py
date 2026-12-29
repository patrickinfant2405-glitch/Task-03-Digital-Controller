#!/usr/bin/env python3
"""CSV-driven testbench for the simulated digital controller."""

import csv
from pathlib import Path
from digital_controller import controller

ROOT = Path(__file__).resolve().parent
INPUT_FILE = ROOT / "practice-data.csv"
OUTPUT_FILE = ROOT / "testbench-output.csv"
REQUIRED_COLUMNS = [
    "case_id", "reset", "enable", "input_a", "input_b", "expected_output"
]


def run_testbench():
    results = []
    with INPUT_FILE.open("r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        missing_columns = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing_columns:
            raise ValueError(f"Input CSV is missing columns: {missing_columns}")

        for line_number, row in enumerate(reader, start=2):
            case_id = row.get("case_id") or f"ROW{line_number}"
            try:
                inputs = {
                    "reset": int(row["reset"]),
                    "enable": int(row["enable"]),
                    "input_a": int(row["input_a"]),
                    "input_b": int(row["input_b"]),
                }
                expected = int(row["expected_output"])
                if expected not in (0, 1):
                    raise ValueError("expected_output must be 0 or 1")
                observed = controller(**inputs)
                status = "PASS" if observed == expected else "FAIL"
                note = ""
            except (ValueError, TypeError, KeyError) as exc:
                expected = row.get("expected_output", "")
                observed = ""
                status = "ERROR"
                note = str(exc)

            results.append({
                "case_id": case_id,
                "reset": row.get("reset", ""),
                "enable": row.get("enable", ""),
                "input_a": row.get("input_a", ""),
                "input_b": row.get("input_b", ""),
                "expected_output": expected,
                "observed_output": observed,
                "status": status,
                "note": note,
            })

    output_columns = [
        "case_id", "reset", "enable", "input_a", "input_b",
        "expected_output", "observed_output", "status", "note"
    ]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=output_columns)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(item["status"] == "PASS" for item in results)
    failed = sum(item["status"] == "FAIL" for item in results)
    errors = sum(item["status"] == "ERROR" for item in results)
    print(
        f"Testbench complete: {len(results)} records | "
        f"PASS={passed} FAIL={failed} ERROR={errors}"
    )
    print(f"Output saved to: {OUTPUT_FILE.name}")
    return results


if __name__ == "__main__":
    run_testbench()
