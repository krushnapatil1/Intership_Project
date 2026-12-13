"""Generate the truth table, processed output, and validation results.

Run from the project root:
    python python/specify_logic.py
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT_DIR = ROOT / "input"
OUTPUT_DIR = ROOT / "output"

SIGNAL_FIELDS = ["reset", "enable", "input_a", "input_b"]


def calculate_output(reset, enable, input_a, input_b):
    """Return the combinational output for valid binary inputs."""
    values = [reset, enable, input_a, input_b]
    if any(value not in ("0", "1") for value in values):
        raise ValueError("reset, enable, input_a and input_b must be 0 or 1")
    return str((1 - int(reset)) & int(enable) & int(input_a) & int(input_b))


def read_practice_data():
    path = INPUT_DIR / "practice-data.csv"
    with path.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def generate_truth_table():
    rows = []
    for reset in (0, 1):
        for enable in (0, 1):
            for input_a in (0, 1):
                for input_b in (0, 1):
                    output = calculate_output(str(reset), str(enable), str(input_a), str(input_b))
                    rows.append({
                        "reset": reset,
                        "enable": enable,
                        "input_a": input_a,
                        "input_b": input_b,
                        "output_y": output,
                    })
    write_csv(OUTPUT_DIR / "truth-table.csv",
              ["reset", "enable", "input_a", "input_b", "output_y"], rows)


def process_practice_data(records):
    rows = []
    for record in records:
        calculated = calculate_output(*(record[field] for field in SIGNAL_FIELDS))
        rows.append({
            "case_id": record["case_id"],
            "reset": record["reset"],
            "enable": record["enable"],
            "input_a": record["input_a"],
            "input_b": record["input_b"],
            "expected_output": record["expected_output"],
            "observed_output": calculated,
            "match": "PASS" if calculated == record["expected_output"] else "FAIL",
        })
    write_csv(OUTPUT_DIR / "working-output.csv", list(rows[0].keys()), rows)
    return rows


def run_validation():
    # T01 uses a valid normal input. T02 and T03 are additional synthetic
    # negative tests because the supplied template asks for missing/invalid cases.
    tests = [
        {"test_id": "T01", "test_case": "Normal input", "inputs": {"reset": "0", "enable": "1", "input_a": "1", "input_b": "1"}, "expected": "1"},
        {"test_id": "T02", "test_case": "Missing input_a", "inputs": {"reset": "0", "enable": "1", "input_a": "", "input_b": "1"}, "expected": "REJECT"},
        {"test_id": "T03", "test_case": "Constraint violation: input_a=2", "inputs": {"reset": "0", "enable": "1", "input_a": "2", "input_b": "1"}, "expected": "REJECT"},
    ]
    results = []
    for test in tests:
        try:
            observed = calculate_output(*(test["inputs"][field] for field in SIGNAL_FIELDS))
        except ValueError:
            observed = "REJECT"
        status = "PASS" if observed == test["expected"] else "FAIL"
        results.append({
            "test_id": test["test_id"],
            "test_case": test["test_case"],
            "expected": test["expected"],
            "observed": observed,
            "pass_fail": status,
            "evidence": "See console output and output/validation-results.csv",
        })
    write_csv(OUTPUT_DIR / "validation-results.csv", list(results[0].keys()), results)
    return results


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    records = read_practice_data()
    print(f"Read {len(records)} practice records.")
    generate_truth_table()
    processed = process_practice_data(records)
    validation = run_validation()
    print(f"Generated truth table with 16 combinations.")
    print(f"Practice-data matches: {sum(row['match'] == 'PASS' for row in processed)}/{len(processed)}")
    print("Validation results:")
    for result in validation:
        print(f"  {result['test_id']}: expected={result['expected']}, observed={result['observed']} -> {result['pass_fail']}")
    print("Files saved in the output/ folder.")


if __name__ == "__main__":
    main()
