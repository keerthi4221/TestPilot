# TestPilot

### AI-Powered Autonomous Software Testing Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33)
![Gemini AI](https://img.shields.io/badge/Gemini_AI-4285F4)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B)
![Flask](https://img.shields.io/badge/Flask-000000)

## Overview

TestPilot is an AI-powered software testing platform that combines
Generative AI, Agentic AI, and browser automation to automate
test case generation, test execution, bug detection, and
root cause analysis.

The platform demonstrates an intelligent testing workflow
using a controlled web application with intentional defects,
followed by bug fixing and regression testing.

## Key Features

- Automated web page analysis
- AI-generated test cases using Gemini
- Browser automation using Playwright
- Automated test execution and validation
- Bug detection and screenshot evidence
- AI-powered root cause analysis
- Severity classification and recommended fixes
- Autonomous testing agent
- Integrated testing pipeline
- Interactive Streamlit dashboard
- Regression testing and performance evaluation
- Downloadable JSON reports

## System Architecture

```mermaid
flowchart TD
    A[Target Web Application] --> B[Web Page Analyzer]
    B --> C[Gemini AI Test Generator]
    C --> D[Autonomous Testing Agent]
    D --> E[Playwright Test Execution]
    E --> F[Bug Detection]
    F --> G[AI Root Cause Analysis]
    G --> H[Recommended Fixes]
    H --> I[Developer Bug Fixing]
    I --> J[Regression Testing]
    J --> K[Performance Evaluation]
    K --> L[Streamlit Dashboard]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Playwright | Browser automation |
| Gemini AI | Test generation and root cause analysis |
| Agentic AI | Testing workflow decisions |
| Flask | Demo web application |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pandas | Test result analysis |
| JSON | Data and report storage |

## Project Structure

```text
TestPilot/
├── dashboard/       # Interactive dashboard
├── data/            # Generated test cases and page data
├── demo/            # Demo web application
├── evaluation/      # Performance evaluation reports
├── reports/         # Test and root cause reports
├── screenshots/     # Test execution evidence
├── src/             # Core testing modules
├── tests/           # Browser and integration tests
├── .env.example     # Environment configuration template
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/keerthi4221/TestPilot.git
cd TestPilot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

### 4. Configure the Gemini API key

Create a `.env` file using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

### 5. Start the demo application

```bash
python demo/app.py
```

Keep this terminal running.

### 6. Launch the dashboard

Open another terminal, activate the virtual environment,
and execute:

```bash
python -m streamlit run dashboard/app.py
```

## Dashboard Modules

- Overview
- Test Results
- Root Cause Analysis
- AI Agent Activity
- Screenshot Evidence
- Performance Evaluation
- Reports

## Performance Evaluation

The following results were recorded during the demo
application's before-and-after bug-fixing evaluation.

| Metric | Before Fix | After Fix |
|---|---:|---:|
| Total Tests | 10 | 10 |
| Passed Tests | 4 | 10 |
| Failed Tests | 6 | 0 |
| Execution Errors | 0 | 0 |
| Pass Rate | 40% | 100% |

### Key Results

- Test pass rate improved by 60 percentage points.
- Failed test cases decreased from 6 to 0.
- All 10 tests passed in the final regression testing run.

These results apply to the evaluated demo application
and do not guarantee defect-free software.

## Limitations

- Currently demonstrated using a controlled login application.
- AI-generated findings require developer verification.
- Test generation depends on Gemini API availability.
- Recommended bug fixes require developer intervention.

## Future Enhancements

- Support for multiple web applications
- API testing automation
- Cross-browser testing
- CI/CD integration
- Automated bug-fix suggestions with code context
- Historical test result tracking

## Developer

**Keerthi Nagamani Gudavalli**

M.Tech in Data Science

[GitHub](https://github.com/keerthi4221) |
[LinkedIn](https://www.linkedin.com/in/keerthigudavalli/)
