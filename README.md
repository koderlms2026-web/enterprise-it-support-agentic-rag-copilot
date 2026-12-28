# Enterprise IT Support Agentic RAG Copilot, Our Demo

Original demo built for Dr Akhtar, 28 December 2026. Dummy data only, no customer data, nothing sent.

## What it shows
Private KB first, evidence grading, query rewrite, retry, grounded answer with citations, external warning for live vendor outage, human approval for access, ticket escalation, decision path.

## Run
python -m venv venv
pip install fastapi uvicorn pydantic pytest
uvicorn app.main:app --reload
Open http://127.0.0.1:8000

## Demo questions
- How do I connect to company VPN from home?
- I lost my phone, MFA reset?
- Latest Microsoft Teams outage guidance?
- Give me payroll access
- Laptop screen blank

## Production next
SSO, roles, permission-aware retrieval, tenant isolation, SharePoint, Confluence, Jira, Freshservice, HaloPSA, ConnectWise, Teams, Slack, hybrid search, reranking, evaluation, audit log, EU or Australian hosting, SLA.
