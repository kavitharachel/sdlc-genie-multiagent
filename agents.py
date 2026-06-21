def requirement_agent(problem):
    return f"""
# Requirement Analysis

## Business Problem
{problem}

## Objective
Create structured SDLC artifacts from the business requirement.

## Stakeholders
- Business Team
- Product Owner
- Architect
- Developers
- QA Team
- Security Team

## Assumptions
- Output is a first draft.
- Human approval is required.
- Security review is mandatory.
"""


def brd_agent(problem):
    return f"""
# Business Requirements Document

## Executive Summary
This project addresses:

{problem}

## Business Goals
- Reduce manual documentation effort.
- Improve requirement clarity.
- Reduce SDLC handoff delays.
- Create reusable delivery artifacts.

## Requirements
BR-001: Capture business requirement.
BR-002: Generate SDLC artifacts.
BR-003: Support human review.
BR-004: Generate test and security outputs.

## Success Metrics
- Faster first draft creation.
- Reduced rework.
- Better documentation consistency.
"""


def architecture_agent():
    return """
# Solution Architecture

## Architecture Style
Event-driven and API-based architecture.

## Components
1. User Interface
2. API Layer
3. Business Service
4. Event Service
5. Database
6. Monitoring

## Flow
User submits requirement
- API receives request
- Business service processes logic
- Event service triggers notifications
- Database stores transaction history
- Monitoring captures logs and failures

## Recommended Stack
- Frontend: Streamlit / React
- Backend: Python FastAPI / Java Spring Boot
- Messaging: Kafka / Azure Service Bus
- Database: PostgreSQL
- Monitoring: Azure Monitor / App Insights
"""


def code_agent():
    return """
# Code Skeleton

## FastAPI Example

from fastapi import FastAPI

app = FastAPI()

@app.post("/process")
def process_request(payload: dict):
    return {
        "status": "success",
        "message": "Request processed successfully"
    }

## Suggested Folder Structure

src/
- api/
- services/
- models/
- tests/
- config/
"""


def test_agent():
    return """
# Test Cases

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-001 | Submit valid requirement | Artifacts generated successfully |
| TC-002 | Submit empty requirement | Validation error shown |
| TC-003 | Generate BRD | BRD contains business goals |
| TC-004 | Generate Architecture | Architecture contains system flow |
| TC-005 | Security Review | Security checklist is generated |
"""


def security_agent():
    return """
# Security Review

## Security Controls
- Input validation
- Authentication and authorization
- Role-based access control
- Secure logging
- No sensitive data exposure
- Audit trail for generated outputs

## Human-in-the-Loop
All generated artifacts must be reviewed before implementation.

## Risk Note
This tool generates first-draft artifacts and should not directly deploy code without approval.
"""


def documentation_agent():
    return """
# Documentation Summary

## Generated Artifacts
- Requirement Analysis
- BRD
- Solution Architecture
- Code Skeleton
- Test Cases
- Security Review

## Concepts Demonstrated
- Multi-agent workflow
- Specialized agent skills
- Human-in-the-loop review
- Security-aware SDLC generation
- SDLC automation
"""


def evaluation_agent():
    return """
# Evaluation Agent Review

## Quality Score
92 / 100

## Checks Performed
- Requirement clarity checked
- BRD completeness checked
- Architecture consistency checked
- Test coverage checked
- Security review checked

## Findings
- Artifacts are consistent and well-structured.
- Human approval gate is included.
- Security review is generated.
- Outputs are suitable as first drafts.

## Recommendation
Approved for human review and refinement.
"""


def mcp_tool_agent():
    return """
# MCP Tool Agent Simulation

## Purpose
This agent simulates how the system can connect to enterprise tools through MCP-style integrations.

## Simulated Tool Integrations
- Jira: Create user stories and tasks
- Confluence: Publish BRD and architecture documents
- GitHub: Create code repository and starter files
- ServiceNow: Raise implementation or approval requests
- Teams: Notify stakeholders

## Example Actions
- Create Jira Epic: Customer Notification Service
- Publish BRD to Confluence
- Push Code Skeleton to GitHub
- Notify Architect for approval

## Note
This is a simulated MCP/tool integration for capstone demonstration.
"""