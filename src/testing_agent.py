
import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

# Available agent tools
TOOLS = {
    "execute_tests": "src/bug_detector.py",
    "analyze_bugs": "src/root_cause_analyzer.py"
}

goal = """
Test the local demo login application,
identify failed test cases, analyze possible
root causes and produce a final testing summary.
"""

history = []

state = {
    "tests_executed": False,
    "bugs_analyzed": False,
    "test_summary": None
}

def run_tool(action):

    script = BASE_DIR / TOOLS[action]

    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=BASE_DIR,
        capture_output=True,
        text=True,
        timeout=180
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr[-2000:]
        )

    return result.stdout

def read_report(filename):

    path = BASE_DIR / "reports" / filename

    with open(path, "r", encoding="utf-8-sig") as file:
        return json.load(file)

print("=" * 50)
print("TESTPILOT - AGENTIC AI")
print("=" * 50)

final_summary = ""
completed = False

# Limit agent actions to avoid infinite loops
for step in range(1, 7):

    print(f"\n--- Agent Step {step} ---")

    allowed_actions = []

    if not state["tests_executed"]:
        allowed_actions.append("execute_tests")

    else:
        summary = state["test_summary"]

        if summary["failed"] > 0 and not state["bugs_analyzed"]:
            allowed_actions.append("analyze_bugs")

        allowed_actions.append("finish")

    prompt = f"""
You are TestPilot, an autonomous software
testing agent.

Goal:
{goal}

Current state:
{json.dumps(state, indent=2)}

Previous actions:
{json.dumps(history, indent=2)}

Allowed actions:
{json.dumps(allowed_actions)}

Rules:
- Execute tests before analyzing bugs.
- Analyze bugs when failed tests exist.
- Execution errors are not confirmed bugs.
- Do not repeat completed actions.
- Finish when the goal is completed.
- If execution errors exist, mention them.
- Do not invent results.

Return valid JSON with:
action, reason, summary.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    decision = json.loads(response.text)

    action = decision.get("action")
    reason = decision.get("reason", "")

    print("Agent decision:", action)
    print("Reason:", reason)

    if action not in allowed_actions:
        print("Invalid agent action. Stopping.")
        break

    history.append({
        "step": step,
        "action": action,
        "reason": reason
    })

    if action == "finish":

        final_summary = decision.get("summary", "")

        completed = (
            state["tests_executed"]
            and state["test_summary"]["errors"] == 0
            and (
                state["test_summary"]["failed"] == 0
                or state["bugs_analyzed"]
            )
        )

        print("\nFinal summary:")
        print(final_summary)
        break

    try:

        output = run_tool(action)
        print(output)

        if action == "execute_tests":

            results = read_report(
                "bug_test_results.json"
            )

            state["test_summary"] = {
                "total": len(results),
                "passed": sum(
                    t.get("status") == "PASSED"
                    for t in results
                ),
                "failed": sum(
                    t.get("status") == "FAILED"
                    for t in results
                ),
                "errors": sum(
                    t.get("status") == "ERROR"
                    for t in results
                )
            }

            state["tests_executed"] = True

        elif action == "analyze_bugs":

            analysis = read_report(
                "root_cause_report.json"
            )

            state["bugs_analyzed"] = True
            state["root_cause_analysis"] = analysis

    except Exception as error:

        print("Tool execution error:", error)

        history[-1]["error"] = str(error)
        break

# Generate final agent report
agent_report = {
    "timestamp": datetime.now().isoformat(),
    "goal": goal.strip(),
    "completed": completed,
    "state": state,
    "agent_history": history,
    "final_summary": final_summary
}

report_path = (
    BASE_DIR / "reports" / "agent_report.json"
)

with open(report_path, "w", encoding="utf-8") as file:
    json.dump(agent_report, file, indent=4)

print("\n" + "=" * 50)
print("AGENT EXECUTION FINISHED")
print("Goal completed:", completed)
print("Agent report saved:", report_path)
print("=" * 50)