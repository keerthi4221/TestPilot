
from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    page.fill("#username", "tomsmith")

    page.fill("#password", "SuperSecretPassword!")

    page.click("button[type='submit']")

    message = page.locator("#flash").inner_text()

    if "You logged into a secure area!" in message:
        print("TEST PASSED: Login successful")
    else:
        print("TEST FAILED: Login unsuccessful")

    page.screenshot(path="screenshots/login_result.png")

    page.wait_for_timeout(5000)

    browser.close()

