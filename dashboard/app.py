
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
EVALUATION = BASE_DIR / "evaluation"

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


def load_json(filename, directory=REPORTS):

    path = directory / filename

    if path.exists():
        try:
            with open(path, encoding="utf-8-sig") as file:
                return json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            st.error(f"Unable to read {filename}: {error}")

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
            "Performance Evaluation",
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

performance = load_json(
    "performance_report.json",
    EVALUATION
) or {}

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

colors = {
    "Passed": "#22c55e",
    "Failed": "#ef4444",
    "Errors": "#f59e0b"
}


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

    st.caption(
        "This report reflects the most recent root cause analysis, "
        "which may precede the regression test run."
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


# Performance Evaluation
elif page == "Performance Evaluation":

    st.header("Performance Evaluation")

    st.caption(
        "Bug Fix Validation and Regression Testing"
    )

    if performance:

        before = performance["before_fix"]
        after = performance["after_fix"]

        improvement = performance[
            "pass_rate_improvement_percentage_points"
        ]

        reduced = performance["failed_tests_reduced"]

        st.subheader("Performance Summary")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Before Fix",
            f"{before['pass_rate']:.1f}%"
        )

        c2.metric(
            "After Fix",
            f"{after['pass_rate']:.1f}%"
        )

        c3.metric(
            "Pass Rate Improvement",
            f"{improvement:+.1f} pp"
        )

        c4.metric(
            "Failed Test Reduction",
            reduced
        )

        st.divider()

        st.subheader("Before vs After Comparison")

        comparison = pd.DataFrame({
            "Metric": [
                "Total Tests",
                "Passed",
                "Failed",
                "Errors",
                "Pass Rate (%)"
            ],
            "Before Fix": [
                before["total_tests"],
                before["passed"],
                before["failed"],
                before["errors"],
                before["pass_rate"]
            ],
            "After Fix": [
                after["total_tests"],
                after["passed"],
                after["failed"],
                after["errors"],
                after["pass_rate"]
            ]
        })

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        left, right = st.columns(2)

        comparison_chart = pd.DataFrame({
            "Stage": [
                "Before Fix",
                "Before Fix",
                "Before Fix",
                "After Fix",
                "After Fix",
                "After Fix"
            ],
            "Status": [
                "Passed",
                "Failed",
                "Errors",
                "Passed",
                "Failed",
                "Errors"
            ],
            "Count": [
                before["passed"],
                before["failed"],
                before["errors"],
                after["passed"],
                after["failed"],
                after["errors"]
            ]
        })

        with left:

            fig = px.bar(
                comparison_chart,
                x="Stage",
                y="Count",
                color="Status",
                barmode="group",
                text="Count",
                color_discrete_map=colors,
                title="Regression Testing Comparison"
            )

            fig.update_layout(
                template="plotly_dark",
                yaxis_title="Number of Tests"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            rate_data = pd.DataFrame({
                "Stage": ["Before Fix", "After Fix"],
                "Pass Rate": [
                    before["pass_rate"],
                    after["pass_rate"]
                ]
            })

            fig = px.bar(
                rate_data,
                x="Stage",
                y="Pass Rate",
                color="Stage",
                text="Pass Rate",
                color_discrete_map={
                    "Before Fix": "#ef4444",
                    "After Fix": "#22c55e"
                },
                title="Pass Rate Improvement"
            )

            fig.update_traces(
                texttemplate="%{y:.1f}%",
                textposition="outside"
            )

            fig.update_layout(
                template="plotly_dark",
                yaxis_range=[0, 115],
                yaxis_title="Pass Rate (%)",
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        st.subheader("Regression Testing Results")

        if (
            after["total_tests"] > 0
            and after["passed"] == after["total_tests"]
            and after["failed"] == 0
            and after["errors"] == 0
        ):

            st.success(
                "Regression testing completed successfully. "
                "All recorded test cases passed after bug fixing."
            )

        else:

            st.warning(
                "Some regression tests require further investigation."
            )

        st.markdown(f"""
        - **Total regression tests:** {after['total_tests']}
        - **Passed tests:** {after['passed']}
        - **Failed tests:** {after['failed']}
        - **Execution errors:** {after['errors']}
        - **Pass rate improvement:** {improvement:.1f} percentage points
        - **Reduction in failed tests:** {reduced}
        """)

        if performance.get("matching_test_ids"):

            st.info(
                "Before-fix and after-fix test IDs match. "
                "Identical inputs and expected outcomes "
                "require separate verification."
            )

        st.caption(
            "These results describe the controlled local demo "
            "and do not establish accuracy across all websites."
        )

        st.divider()

        st.subheader("Download Evaluation Reports")

        for filename in [
            "performance_report.json",
            "before_fix_results.json",
            "after_fix_results.json",
            "evaluation_test_cases.json",
            "before_fix_root_causes.json"
        ]:

            file_path = EVALUATION / filename

            if file_path.exists():

                st.download_button(
                    label=f"Download {filename}",
                    data=file_path.read_bytes(),
                    file_name=filename,
                    mime="application/json",
                    key=f"evaluation_{filename}"
                )

    else:

        st.info(
            "No performance evaluation report available. "
            "Run src/performance_evaluator.py first."
        )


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
                mime="application/json",
                key=f"report_{report.name}"
            )

    else:
        st.info("No reports available.")

    st.divider()

    st.subheader("Performance Evaluation Reports")

    evaluation_files = sorted(
        EVALUATION.glob("*.json")
    )

    if evaluation_files:

        for report in evaluation_files:

            st.download_button(
                label=f"Download {report.name}",
                data=report.read_bytes(),
                file_name=report.name,
                mime="application/json",
                key=f"eval_report_{report.name}"
            )

    else:
        st.info("No evaluation reports available.")


st.divider()

st.caption(
    "TestPilot | Generative AI + Agentic AI + "
    "Software Test Automation"
)
