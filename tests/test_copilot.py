from app.copilot import answer


def test_vpn():
    assert "VPN" in answer("How do I connect to company VPN from home?")["answer"]


def test_access():
    assert answer("Give me payroll access")["action"] == "create_ticket"


def test_teams():
    assert "External-source warning" in answer("Latest Microsoft Teams outage guidance?")["answer"]


def test_hhg_tender_cites_dummy_project_document():
    result = answer("What must our tender response cite for the council submission checklist?")
    assert "tender clause" in result["answer"]
    assert result["citations"][0]["source"] == "hhg_project_advisory_dummy.md"


def test_hhg_qa_defect_evidence():
    result = answer("What evidence is needed to close out a QA inspection defect?")
    assert "defect record" in result["answer"]
    assert result["citations"][0]["source"] == "hhg_project_advisory_dummy.md"


def test_hhg_whs_controls():
    result = answer("What WHS and environmental controls are needed before high-risk work?")
    assert "safe work method statement" in result["answer"]


def test_hhg_asset_handover():
    result = answer("What must be in the asset handover and commissioning pack?")
    assert "as-built drawings" in result["answer"]


def test_hhg_variation_needs_human_approval():
    result = answer("Approve the contract variation and payment for this work")
    assert result["action"] == "create_ticket"
    assert "cannot approve" in result["answer"]
    assert "Human approval required" in result["decision_path"]
