from agents import *
import os
import streamlit as st

os.makedirs("outputs", exist_ok=True)

st.set_page_config(page_title="SDLC Genie Multi-Agent", layout="wide")

st.title("SDLC Genie Multi-Agent")
st.write("A multi-agent SDLC assistant that converts business requirements into delivery-ready artifacts.")

st.subheader("Step 1: Enter Requirement")

problem = st.text_area(
    "Business Requirement",
    "Need email and SMS notifications whenever customer profile changes."
)

st.subheader("Step 2: Human Approval Gate")

approved = st.checkbox("I approve this requirement for AI-agent processing")


def save_file(filename, content):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)


def supervisor_agent(problem):
    return f"""
# Supervisor Agent Plan

## Requirement Received
{problem}

## Task Decomposition
The Supervisor Agent has delegated work to:

1. Requirement Agent
2. BRD Agent
3. Architecture Agent
4. Code Agent
5. Testing Agent
6. Security Agent
7. Documentation Agent
8. Evaluation Agent
9. MCP Tool Agent

## Governance
Human approval is required before using generated artifacts for implementation.
"""


if st.button("Generate SDLC Artifacts"):
    if not approved:
        st.error("Human approval required before agents can run.")
    else:
        supervisor = supervisor_agent(problem)
        requirement = requirement_agent(problem)
        brd = brd_agent(problem)
        architecture = architecture_agent()
        code = code_agent()
        tests = test_agent()
        security = security_agent()
        docs = documentation_agent()
        evaluation = evaluation_agent()
        mcp = mcp_tool_agent()

        save_file("outputs/SupervisorPlan.md", supervisor)
        save_file("outputs/Requirement.md", requirement)
        save_file("outputs/BRD.md", brd)
        save_file("outputs/Architecture.md", architecture)
        save_file("outputs/CodeSkeleton.md", code)
        save_file("outputs/TestCases.md", tests)
        save_file("outputs/SecurityReview.md", security)
        save_file("outputs/Documentation.md", docs)
        save_file("outputs/Evaluation.md", evaluation)
        save_file("outputs/MCPToolAgent.md", mcp)

        st.success("Multi-agent SDLC artifacts generated successfully!")

        tabs = st.tabs([
            "Supervisor",
            "Requirement",
            "BRD",
            "Architecture",
            "Code",
            "Tests",
            "Security",
            "Documentation",
            "Evaluation",
            "MCP Tool Agent"
        ])

        with tabs[0]:
            st.markdown(supervisor)
        with tabs[1]:
            st.markdown(requirement)
        with tabs[2]:
            st.markdown(brd)
        with tabs[3]:
            st.markdown(architecture)
        with tabs[4]:
            st.markdown(code)
        with tabs[5]:
            st.markdown(tests)
        with tabs[6]:
            st.markdown(security)
        with tabs[7]:
            st.markdown(docs)
        with tabs[8]:
            st.markdown(evaluation)
        with tabs[9]:
            st.markdown(mcp)

        st.subheader("Download Generated Artifacts")

        files = [
            "SupervisorPlan.md",
            "Requirement.md",
            "BRD.md",
            "Architecture.md",
            "CodeSkeleton.md",
            "TestCases.md",
            "SecurityReview.md",
            "Documentation.md",
            "Evaluation.md",
            "MCPToolAgent.md"
        ]

        for file in files:
            path = f"outputs/{file}"
            with open(path, "r", encoding="utf-8") as f:
                st.download_button(
                    label=f"Download {file}",
                    data=f.read(),
                    file_name=file,
                    mime="text/markdown"
                )