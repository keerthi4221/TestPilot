
import json
import os
from playwright.sync_api import sync_playwright

# Load AI-generated test cases
with open("data/generated_test_cases.json", "r",
          encoding="utf-8") as file:
    test_cases = json.load(file)

# Validate AI-generated test cases
if not isinstance(test_cases, list) or len(test_cases) != 10:
    raise ValueError("Expected exactly 10 test cases")

for test in test_cases:
    for field in ["test_id", "description", "username",
                  "password", "expected_result"]:
        if not isinstance(test.get(field), str):
            raise ValueError(f"Invalid field: {field}")

    if test["expected_result"] not in ["success", "failure"]:
        raise ValueError("Invalid expected result")

# Create screenshot folder
os.makedirs("screenshots/ai_screenshots", exist_ok=True)

results = []
passed = 0
failed = 0
errors = 0

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    for index, test in enumerate(test_cases, start=1):

        context = browser.new_context()
        page = context.new_page()

        screenshot = f"screenshots/ai_screenshots/test_{index}.png"
        actual = "unknown"

        try:
            page.goto(
                "https://the-internet.herokuapp.com/login"
            )

            page.fill("#username", test["username"])
            page.fill("#password", test["password"])

            page.click("button[type='submit']")

            page.locator("#flash").wait_for()
            message = page.locator("#flash").inner_text()

            if "You logged into a secure area!" in message:
                actual = "success"

            elif ("Your username is invalid!" in message
                  or "Your password is invalid!" in message):
                actual = "failure"

            if actual == "unknown":
                status = "ERROR"
                errors += 1

            elif actual == test["expected_result"]:
                status = "PASSED"
                passed += 1

            else:
                status = "FAILED"
                failed += 1

        except Exception as error:
            message = str(error)
            status = "ERROR"
            errors += 1

        # Capture screenshot
        try:
            page.screenshot(path=screenshot)
        except Exception:
            screenshot = None

        # Store test results
        results.append({
            "test_id": test["test_id"],
            "description": test["description"],
            "expected": test["expected_result"],
            "actual": actual,
            "status": status,
            "message": message,
            "screenshot": screenshot
        })

        print(f"{test['test_id']}: {status}")

        context.close()

    browser.close()

# Save testing report
with open("reports/ai_test_results.json", "w",
          encoding="utf-8") as file:
    json.dump(results, file, indent=4)

# Display final summary
print("\n===== AI TEST EXECUTION SUMMARY =====")
print("Total Tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
print("Errors:", errors)
print("Pass Percentage:", passed / len(test_cases) * 100)

print("\nTest report saved successfully!")

