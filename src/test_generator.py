
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)

with open("data/page_elements.json", "r", encoding="utf-8") as file:
    elements = json.load(file)

prompt = f"""
You are an experienced software QA engineer.

Analyze the following webpage elements:

{json.dumps(elements, indent=4)}

This is an authorized demo login website.

Public demo credentials:
Username: tomsmith
Password: SuperSecretPassword!

Generate exactly 10 functional login test cases.

Include positive, negative, empty input,
case sensitivity and whitespace scenarios.

Return a JSON array containing:
- test_id
- description
- username
- password
- expected_result

Use only "success" or "failure" for expected_result.

Return only valid JSON.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        temperature=0.2
    )
)

test_cases = json.loads(response.text)

if not isinstance(test_cases, list):
    raise ValueError("Expected a JSON array of test cases")

with open("data/generated_test_cases.json", "w",
          encoding="utf-8") as file:
    json.dump(test_cases, file, indent=4)

print("AI Test Case Generation Successful!")
print("Total Test Cases:", len(test_cases))

for test in test_cases:
    print(json.dumps(test, indent=4))

print("\nTest cases saved successfully!")

