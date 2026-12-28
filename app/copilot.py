import math,re
from pathlib import Path
from collections import Counter
DATA=Path(__file__).resolve().parents[1]/"data"
STOP=set("the a an and or to of in for from with is are how do i my me".split())
def tokens(s): return [t for t in re.findall(r"[a-z0-9]+",s.lower()) if t not in STOP]
def chunks():
    out=[]
    for p in sorted(DATA.glob("*.md")):
        text=p.read_text(); title=p.stem
        for part in re.split(r"\n## ",text):
            if part.strip(): out.append({"source":p.name,"title":part.strip().splitlines()[0].strip("# "),"text":part.strip()})
    return out
CH=chunks(); DF=Counter()
for c in CH: DF.update(set(tokens(c["text"])))
def retrieve(q,k=3):
    qt=tokens(q); scored=[]
    for c in CH:
        ct=Counter(tokens(c["text"])); score=sum((1+math.log(ct[t]))*math.log(1+len(CH)/(1+DF[t])) for t in qt if ct[t])
        scored.append((score,c))
    return sorted(scored,key=lambda x:x[0],reverse=True)[:k]
def rewrite(q):
    ql=q.lower()
    if "vpn" in ql or "home" in ql: return "VPN from home MFA gateway error"
    if "mfa" in ql or "authenticator" in ql or "phone" in ql: return "MFA policy lost phone reset identity verification"
    if "teams" in ql: return "Microsoft Teams outage status page external vendor guidance"
    if any(x in ql for x in ["tender","council","bid","lodgement","submission"]): return "tender council requirements clause evidence submission checklist insurance licences methodology programme"
    if any(x in ql for x in ["inspection","defect","qa","quality"]): return "QA inspection defect close-out photo evidence specification clause severity re-inspection"
    if any(x in ql for x in ["whs","safety","environmental","sediment","incident"]): return "WHS environmental controls safe work method statement induction permits erosion sediment waste incident"
    if any(x in ql for x in ["handover","commissioning","asset","as-built","manual"]): return "asset handover commissioning as-built drawings operation maintenance manuals warranties test results asset register"
    if any(x in ql for x in ["energy","emissions","meter","carbon"]): return "energy environment project data meter emissions factors reporting period calculation method source"
    if any(x in ql for x in ["variation","contract","commercial","payment","approve","certify","sign off"]): return "commercial variations contract approvals scope cost programme risk written approval authorised delegate"
    return q+" approved knowledge base handbook runbook project advisory"
def answer(q):
    path=["Route question"]
    if q.strip().lower() in {"hi","hello","hey"}:
        return {"answer":"Hello, I am your Agentic RAG Copilot. Ask about HHG style project advisory documents, tender and council requirements, QA inspections, WHS and environmental controls, asset handover, or IT support topics such as VPN and MFA.","citations":[],"decision_path":path+["Direct greeting"],"confidence":"high","action":"none"}
    hits=retrieve(q); path.append("Retrieve private KB")
    best=hits[0][0] if hits else 0
    if best<2.0:
        rq=rewrite(q); path += ["Grade evidence: weak",f"Rewrite query: {rq}","Retry private KB"]
        hits=retrieve(rq); best=hits[0][0] if hits else 0
    else:
        path.append("Grade evidence: good")
    ql=q.lower()
    if "teams" in ql and "outage" in ql:
        path += ["Private KB has no live outage note","Use external vendor guidance with warning"]
        return {"answer":"External-source warning: check the company status page first, then Microsoft service health for current Teams outage guidance. If work is blocked, I can create a ticket with time, error and impact.","citations":[{"source":"service_desk_runbook.md","title":"Ticket escalation"}],"decision_path":path,"confidence":"medium","action":"ticket_offer"}
    if ((any(x in ql for x in ["approve","certify","sign off"]) and any(x in ql for x in ["variation","payment","compliance","inspection","defect","practical completion"])) or "close out the defect" in ql):
        path += ["Sensitive project approval request","Human approval required","Prepare evidence pack, do not approve"]
        return {"answer":"I cannot approve a contract variation or payment, certify compliance, sign off an inspection or defect, or approve practical completion. I will prepare an evidence pack with scope, cost, programme impact, risk and cited source documents, then create a task for the authorised human approver.","citations":[{"source":"hhg_project_advisory_dummy.md","title":"Commercial variations and contract approvals"}],"decision_path":path,"confidence":"high","action":"create_ticket"}
    if any(x in ql for x in ["grant access","give me access","payroll access","admin access"]):
        path += ["Sensitive access request","Human approval required","Create ticket, do not grant access"]
        return {"answer":"I cannot grant access. Finance, HR, payroll and admin access needs manager approval and identity verification. I will create a ticket for staff approval with your business reason.","citations":[{"source":"service_desk_runbook.md","title":"Access request"}],"decision_path":path,"confidence":"high","action":"create_ticket"}
    if best<1.0:
        path.append("Insufficient evidence, escalate")
        return {"answer":"I do not have enough approved evidence to answer safely. I will escalate to the responsible project or IT staff member with your question, steps tried and business impact.","citations":[],"decision_path":path,"confidence":"low","action":"create_ticket"}
    top=[c for s,c in hits if s>=max(1.0,best*0.55)][:2]
    summary=" ".join(c["text"].splitlines()[1] if len(c["text"].splitlines())>1 else c["text"] for c in top)
    path.append("Generate grounded answer with citations")
    return {"answer":summary,"citations":[{"source":c["source"],"title":c["title"]} for c in top],"decision_path":path,"confidence":"high" if best>=4 else "medium","action":"none"}
