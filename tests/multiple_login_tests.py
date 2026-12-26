
from playwright.sync_api import sync_playwright

test_cases = [
    ("TC001", "tomsmith", "SuperSecretPassword!", "success"),
    ("TC002", "wronguser", "SuperSecretPassword!", "failure"),
    ("TC003", "tomsmith", "wrongpassword", "failure"),
    ("TC004", "", "SuperSecretPassword!", "failure"),
    ("TC005", "tomsmith", "", "failure")
]

passed = 0
failed = 0

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    for test_id, username, password, expected in test_cases:

        page.goto("https://the-internet.herokuapp.com/login")

        page.fill("#username", username)
        page.fill("#password", password)
        page.click("button[type='submit']")

        page.locator("#flash").wait_for()
        message = page.locator("#flash").inner_text()

        if "You logged into a secure area!" in message:
            actual = "success"
        elif "Your username is invalid!" in message or "Your password is invalid!" in message:
            actual = "failure"
        else:
            actual = "unexpected"

        if actual == expected:
            print(f"{test_id}: PASSED")
            passed += 1
        else:
            print(f"{test_id}: FAILED")
            failed += 1

        page.screenshot(path=f"screenshots/{test_id}_result.png")

    browser.close()

print("\n----- TEST SUMMARY -----")
print("Total Tests:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
print("Pass Percentage:", passed / len(test_cases) * 100)

