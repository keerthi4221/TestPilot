import json
from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
EVALUATION_DIR = BASE_DIR / "evaluation"

# Load saved test results
with open(EVALUATION_DIR / "before_fix_results.json", encoding="utf-8") as file:
    before_results = json.load(file)

with open(EVALUATION_DIR / "after_fix_results.json", encoding="utf-8") as file:
    after_results = json.load(file)


# Verify matching test IDs
before_ids = Counter(test["test_id"] for test in before_results)
after_ids = Counter(test["test_id"] for test in after_results)

if before_ids != after_ids:
    raise ValueError("Before and after test IDs do not match.")


# Calculate performance metrics
def calculate_metrics(results):

    total = len(results)

    passed = sum(
        1 for test in results
        if test["status"].upper() == "PASSED"
    )

    failed = sum(
        1 for test in results
        if test["status"].upper() == "FAILED"
    )

    errors = sum(
        1 for test in results
        if test["status"].upper() == "ERROR"
    )

    pass_rate = round(
        (passed / total) * 100, 2
    ) if total else 0

    return {
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "pass_rate": pass_rate
    }


before = calculate_metrics(before_results)
after = calculate_metrics(after_results)

improvement = round(
    after["pass_rate"] - before["pass_rate"], 2
)

# Generate comparison report
report = {
    "project": "TestPilot",
    "evaluation": "Bug Fix and Regression Testing",
    "matching_test_ids": True,
    "before_fix": before,
    "after_fix": after,
    "pass_rate_improvement_percentage_points": improvement,
    "failed_tests_reduced": before["failed"] - after["failed"]
}

# Save report
report_path = EVALUATION_DIR / "performance_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

# Display results
print("\n===== TESTPILOT PERFORMANCE EVALUATION =====")

print("\nBEFORE BUG FIX")
for key, value in before.items():
    print(f"{key}: {value}")

print("\nAFTER BUG FIX")
for key, value in after.items():
    print(f"{key}: {value}")

print("\n===== IMPROVEMENT =====")
print(f"Pass rate improvement: {improvement} percentage points")
print(f"Failed tests reduced: {report['failed_tests_reduced']}")

print("\nPerformance report saved successfully!")
print(f"Report location: {report_path}")