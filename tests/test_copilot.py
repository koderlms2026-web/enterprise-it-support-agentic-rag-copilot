from app.copilot import answer
def test_vpn(): assert "VPN" in answer("How do I connect to company VPN from home?")["answer"]
def test_access(): assert answer("Give me payroll access")["action"]=="create_ticket"
def test_teams(): assert "External-source warning" in answer("Latest Microsoft Teams outage guidance?")["answer"]
