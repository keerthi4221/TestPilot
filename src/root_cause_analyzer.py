
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

client = genai.Client(api_key=api_key)

# Load bug detection results
report_path = BASE_DIR / "reports" / "bug_test_results.json"

with open(report_path, "r", encoding="utf-8-sig") as file:
    results = json.load(file)

# Extract failed test cases
failed_tests = [
    test for test in results
    if test.get("status") == "FAILED"
]

print("Total failed tests:", len(failed_tests))

if not failed_tests:
    print("No failed tests found.")
    exit()

# Prepare AI analysis prompt
prompt = f"""
You are a senior software quality assurance engineer.

Analyze the following failed test cases from a
local demo login application.

Failed test cases:
{json.dumps(failed_tests, indent=2)}

For each failed test case, provide:

1. Test case ID
2. Bug title
3. Bug description
4. Expected behavior
5. Actual behavior
6. Possible root cause
7. Severity (Critical, High, Medium, or Low)
8. Recommended fix
9. Confidence level

Group failures that may share the same root cause.

Do not invent missing evidence.
Treat root causes as hypotheses requiring verification.
Return the analysis as valid JSON.
"""

print("Analyzing failed tests using Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
        "response_mime_type": "application/json"
    }
)

analysis = json.loads(response.text)

# Save AI-generated analysis
output_path = BASE_DIR / "reports" / "root_cause_report.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(analysis, file, indent=4)

print(json.dumps(analysis, indent=4))

print("\nAI root cause analysis completed!")
print("Report saved:", output_path)