
import sys
import json
import subprocess
import time
from pathlib import Path
from datetime import datetime
from urllib.request import urlopen

BASE_DIR = Path(__file__).resolve().parent.parent

TARGET_URL = "http://127.0.0.1:5000/login"

STEPS = [
    ("Webpage Analysis", "src/page_analyzer.py"),
    ("AI Test Generation", "src/test_generator.py"),
    ("Agentic AI Testing", "src/testing_agent.py")
]

pipeline_results = []

start_time = time.time()

def check_website():

    try:
        with urlopen(TARGET_URL, timeout=5) as response:
            return response.status == 200

    except Exception:
        return False

def run_step(name, script):

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    step_start = time.time()

    try:

        result = subprocess.run(
            [sys.executable, str(BASE_DIR / script)],
            cwd=BASE_DIR,
            timeout=600
        )

        success = result.returncode == 0

        if success and script == "src/testing_agent.py":

            report_path = (
                BASE_DIR / "reports" / "agent_report.json"
            )

            with open(report_path, encoding="utf-8-sig") as file:
                agent_report = json.load(file)

            success = agent_report.get("completed") is True

        status = "COMPLETED" if success else "FAILED"

    except Exception as error:

        print("Execution error:", error)
        status = "FAILED"

    duration = round(time.time() - step_start, 2)

    pipeline_results.append({
        "step": name,
        "status": status,
        "duration_seconds": duration
    })

    print(f"\nStatus: {status}")
    print(f"Duration: {duration} seconds")

    return status == "COMPLETED"

print("=" * 50)
print("TESTPILOT - INTELLIGENT TESTING PIPELINE")
print("=" * 50)

print("Checking target website...")

if not check_website():

    print("ERROR: Local Flask server is not reachable.")
    print("Start the server using: python demo/app.py")
    sys.exit(1)

print("Target website is reachable.")

completed = True

for name, script in STEPS:

    if not run_step(name, script):

        completed = False
        print("Pipeline stopped due to an error.")
        break

total_duration = round(time.time() - start_time, 2)

pipeline_report = {
    "timestamp": datetime.now().isoformat(),
    "target_url": TARGET_URL,
    "completed": completed,
    "total_duration_seconds": total_duration,
    "steps": pipeline_results
}

report_path = BASE_DIR / "reports" / "pipeline_report.json"

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(pipeline_report, file, indent=4)

print("\n" + "=" * 50)
print("PIPELINE EXECUTION SUMMARY")
print("=" * 50)

for step in pipeline_results:

    print(
        step["step"],
        ":",
        step["status"]
    )

print("\nPipeline completed:", completed)
print("Total execution time:", total_duration, "seconds")
print("Report saved:", report_path)

sys.exit(0 if completed else 1)