
from playwright.sync_api import sync_playwright
import json

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    elements = page.locator(
        "input, button, select, textarea"
    ).evaluate_all("""
        elements => elements.map(element => ({
            tag: element.tagName.toLowerCase(),
            type: element.getAttribute('type'),
            id: element.id,
            name: element.getAttribute('name'),
            placeholder: element.getAttribute('placeholder'),
            text: element.innerText,
            required: element.required || false
        }))
    """)

    print("Website Title:", page.title())
    print("Total Elements Found:", len(elements))

    print(json.dumps(elements, indent=4))

    with open("data/page_elements.json", "w", encoding="utf-8") as file:
        json.dump(elements, file, indent=4)

    print("Page analysis saved successfully!")

    browser.close()

