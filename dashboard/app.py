
import streamlit as st
import plotly.express as px
import pandas as pd
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS = BASE_DIR / "reports"
SCREENSHOTS = BASE_DIR / "screenshots"

st.set_page_config(
    page_title="TestPilot",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0f172a;
    color: #f8fafc;
}
[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)


def load_json(filename):

    path = REPORTS / filename

    if path.exists():
        with open(path, encoding="utf-8-sig") as file:
            return json.load(file)

    return None


# Sidebar
with st.sidebar:

    st.title("🛡️ TestPilot")

    st.caption("Intelligent Software Testing Platform")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Test Results",
            "Root Cause Analysis",
            "AI Agent Activity",
            "Screenshot Evidence",
            "Reports"
        ]
    )

    st.divider()

    st.subheader("Technology Stack")

    st.markdown("""
    - Python
    - Playwright
    - Gemini AI
    - Agentic AI
    - Flask
    - Streamlit
    - Plotly
    """)

    st.divider()

    st.caption("Developed by Keerthi Gudavalli")


st.title("🛡️ TestPilot")

st.markdown(
    "### AI-Powered Autonomous Software Testing"
)

st.caption(
    "Automated test generation, execution, "
    "bug detection and intelligent root cause analysis."
)

st.divider()

results = load_json("bug_test_results.json") or []
agent = load_json("agent_report.json") or {}
pipeline = load_json("pipeline_report.json") or {}
root_causes = load_json("root_cause_report.json") or []

total = len(results)

passed = sum(
    t.get("status") == "PASSED" for t in results
)

failed = sum(
    t.get("status") == "FAILED" for t in results
)

errors = sum(
    t.get("status") == "ERROR" for t in results
)

pass_rate = (passed / total * 100) if total else 0


# Overview
if page == "Overview":

    st.subheader("Testing Control Center")

    st.text_input(
        "Target Application",
        value="http://127.0.0.1:5000/login",
        disabled=True
    )

    if st.button(
        "🚀 Run Intelligent Testing",
        type="primary"
    ):

        with st.spinner(
            "TestPilot is analyzing and testing the application..."
        ):

            try:

                process = subprocess.run(
                    [
                        sys.executable,
                        str(BASE_DIR / "src" / "pipeline.py")
                    ],
                    cwd=BASE_DIR,
                    capture_output=True,
                    text=True,
                    timeout=2000
                )

                st.session_state["execution_log"] = (
                    process.stdout + "\n" + process.stderr
                )

                if process.returncode == 0:
                    st.session_state["run_status"] = "success"
                else:
                    st.session_state["run_status"] = "failed"

                st.rerun()

            except Exception as error:
                st.error(str(error))

    if st.session_state.get("run_status") == "success":
        st.success("Intelligent testing completed successfully!")

    elif st.session_state.get("run_status") == "failed":
        st.error("Pipeline execution failed. Check the logs.")

    st.divider()

    st.subheader("Execution Summary")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Total Tests", total)
    c2.metric("Passed", passed)
    c3.metric("Failed", failed)
    c4.metric("Errors", errors)
    c5.metric("Pass Rate", f"{pass_rate:.1f}%")

    st.divider()

    left, right = st.columns(2)

    if total:

        chart_data = pd.DataFrame({
            "Status": ["Passed", "Failed", "Errors"],
            "Count": [passed, failed, errors]
        })

        colors = {
            "Passed": "#22c55e",
            "Failed": "#ef4444",
            "Errors": "#f59e0b"
        }

        with left:

            fig = px.pie(
                chart_data,
                names="Status",
                values="Count",
                hole=0.55,
                color="Status",
                color_discrete_map=colors,
                title="Test Result Distribution"
            )

            fig.update_layout(template="plotly_dark")

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            fig = px.bar(
                chart_data,
                x="Status",
                y="Count",
                color="Status",
                color_discrete_map=colors,
                text="Count",
                title="Test Execution Statistics"
            )

            fig.update_layout(template="plotly_dark")

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:
        st.info("Run intelligent testing to generate results.")

    st.subheader("Pipeline Performance")

    if pipeline:

        a, b = st.columns(2)

        a.metric(
            "Execution Time",
            f"{pipeline.get('total_duration_seconds', 0)} sec"
        )

        b.metric(
            "Pipeline Status",
            "Completed"
            if pipeline.get("completed")
            else "Incomplete"
        )

        st.dataframe(
            pd.DataFrame(pipeline.get("steps", [])),
            use_container_width=True,
            hide_index=True
        )

    if "execution_log" in st.session_state:

        with st.expander("View Execution Logs"):
            st.code(st.session_state["execution_log"])


# Test Results
elif page == "Test Results":

    st.header("Detailed Test Results")

    if results:

        selected = st.selectbox(
            "Filter by Status",
            ["ALL", "PASSED", "FAILED", "ERROR"]
        )

        filtered = [
            test for test in results
            if selected == "ALL"
            or test.get("status") == selected
        ]

        st.dataframe(
            pd.DataFrame(filtered),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No test results available.")


# Root Cause Analysis
elif page == "Root Cause Analysis":

    st.header("AI Root Cause Analysis")

    st.caption(
        "AI-generated findings require developer verification."
    )

    if root_causes:

        st.warning(
            "Review the following potential defects "
            "and recommended fixes."
        )

        st.json(root_causes)

    else:
        st.info("No root cause report available.")


# Agent Activity
elif page == "AI Agent Activity":

    st.header("Autonomous AI Agent Activity")

    if agent:

        st.subheader("Agent Goal")
        st.write(agent.get("goal", ""))

        st.subheader("Agent Decision History")

        for item in agent.get("agent_history", []):

            with st.expander(
                f"Step {item.get('step')} - "
                f"{item.get('action')}",
                expanded=True
            ):

                st.write(
                    "**Reason:**",
                    item.get("reason", "")
                )

                if item.get("error"):
                    st.error(item["error"])

        st.subheader("AI Final Summary")

        st.write(agent.get("final_summary", ""))

        if agent.get("completed"):
            st.success("Agent goal completed.")
        else:
            st.warning("Agent goal incomplete.")

    else:
        st.info("No agent report available.")


# Screenshots
elif page == "Screenshot Evidence":

    st.header("Test Screenshot Evidence")

    images = sorted(
        SCREENSHOTS.rglob("*.png")
    )

    if images:

        st.write(f"Available screenshots: {len(images)}")

        columns = st.columns(3)

        for index, image in enumerate(images):

            with columns[index % 3]:

                st.image(
                    str(image),
                    caption=str(
                        image.relative_to(SCREENSHOTS)
                    ),
                    use_container_width=True
                )

    else:
        st.info("No screenshots available.")


# Reports
elif page == "Reports":

    st.header("Download Testing Reports")

    report_files = sorted(
        REPORTS.glob("*.json")
    )

    if report_files:

        for report in report_files:

            st.download_button(
                label=f"Download {report.name}",
                data=report.read_bytes(),
                file_name=report.name,
                mime="application/json"
            )

    else:
        st.info("No reports available.")


st.divider()

st.caption(
    "TestPilot | Generative AI + Agentic AI + "
    "Software Test Automation"
)
