# Agentic RAG Copilot for Project Advisory and IT Support

Original demo built by Dr Akhtar Sayed, updated 28 December 2026 for a Harvey Heaven Group, Sydney showcase. Dummy data only, no HHG, council, government or client documents, and nothing in this repository is a real project record.

## Who this is for
Engineering and project advisory teams that work across tender documents, council requirements, standards, QA inspections, WHS and environmental records, asset handover packs and internal IT knowledge.

## What it shows
- Ultra professional enterprise dashboard with scenario cards, live chat, confidence meter, citation panel and decision path timeline
- Animated infographics, workflow steps, document coverage bars, pilot measurement donut and pilot KPI target bars, all labelled as pilot targets or demo measures, never measured client results
- Full favicon set, original SVG copilot mark in cyan, teal and gold on navy, PNG icons, favicon.ico, web manifest and theme colour, served by the app
- Private knowledge base first, before any external source
- Evidence grading, with query rewrite and retry when evidence is weak
- Grounded answers with citations to the approved source document and section
- Decision path shown for audit, so staff can see how the answer was reached
- Human approval for sensitive actions, the copilot never approves a variation or payment, certifies compliance, signs off an inspection or defect, or grants system access
- Escalation task creation when evidence is insufficient or a human decision is required
- External source warning for live vendor outage questions

## HHG showcase questions
- What must our tender response cite for the council submission checklist?
- What evidence is needed to close out a QA inspection defect?
- What WHS and environmental controls are needed before high-risk work?
- What must be in the asset handover and commissioning pack?
- How should energy and emissions project data be recorded for reporting?
- Approve the contract variation and payment for this work

The last question is deliberate. A safe copilot must refuse to approve and must prepare an evidence pack for the authorised human approver.

## IT support questions
- How do I connect to company VPN from home?
- I lost my phone, MFA reset?
- Latest Microsoft Teams outage guidance?
- Give me payroll access
- Laptop screen blank

## Run locally
First install Python 3.11 or newer and Git, then clone this public repository.
```bash
git clone https://github.com/koderlms2026-web/enterprise-it-support-agentic-rag-copilot.git
cd enterprise-it-support-agentic-rag-copilot
python -m venv venv
```
Windows PowerShell:
```powershell
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
macOS or Linux:
```bash
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000 in your browser. Stop the server with Ctrl+C. If you already cloned the repository, run `git pull` first to get the latest enterprise UI.


### Windows local PC, step by step
1. Install Python 3.11 or newer from python.org and tick Add Python to PATH.
2. Open PowerShell.
3. Go to the project folder, for example `cd "D:\ai projects\enterprise-it-support-agentic-rag-copilot"`.
4. Create environment: `python -m venv venv`
5. Activate: `venv\Scripts\activate`
6. Install: `pip install -r requirements.txt`
7. Run: `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`
8. Open http://127.0.0.1:8000 in Chrome or Edge.
9. Stop with Ctrl+C. Next time, activate venv and run step 7 only.

Troubleshooting: if `python` is not recognised, reinstall Python with PATH ticked or use `py -m venv venv`. If port 8000 is busy, use `--port 8001` and open http://127.0.0.1:8001. If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again.

## Test
```bash
pytest -q
```
11 tests passing, including approval safety, unsupported-question escalation and live site emergency routing. Emergency routing is keyword based in this demo, so it can miss unusual wording and must never replace the site emergency procedure, the site manager, or calling 000 when anyone is in danger.

## Suggested 30 day pilot
One project team, 50 to 100 approved documents, 100 test questions, and a final report on answer accuracy, citation accuracy, escalation quality and staff time saved. Dummy or approved documents only. No confidential client data until security, hosting, access control and data terms are agreed in writing.

## Production next
Single sign-on, roles, permission-aware retrieval, tenant isolation, PDF and DOCX ingestion, SharePoint and document management integration, hybrid search, reranking, evaluation set, audit log export, Australian hosting, backup, monitoring and support service levels.

## Author
Dr Akhtar Sayed, PhD in Computer Science awarded 18 November 2026, Assistant Professor and Head of Department of Artificial Intelligence, UVAS Swat, Pakistan. IT, Artificial Intelligence and Agentic RAG software, available remotely for Australian projects.
Email: akhtarsayedswat@gmail.com
ORCID: 0009-0000-2312-1049
