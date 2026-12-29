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
def ticket(priority,queue,sla):
    return {"id":"DEMO-P1-1001" if priority=="P1" else "DEMO-REQ-1002","priority":priority,"queue":queue,"sla":sla,"status":"Created in demo, assign in ITSM for production"}
def cite(c):
    lines=[x.strip() for x in c["text"].splitlines() if x.strip()]
    return {"source":c["source"],"title":c["title"],"excerpt":lines[1][:240] if len(lines)>1 else c["title"],"version":"Demo v1.0, 28 Dec 2026","owner":"Knowledge owner to confirm in pilot","review_date":"Review before pilot"}
EMERGENCY=re.compile(r"\b(spill|fire|smoke|explosion|gas leak|collapse|injured|injury|bleeding|unconscious|electrocuted|electric shock|trapped)\b")
def insufficient(path):
    return {"answer":"I do not have enough approved evidence in the knowledge base to answer that safely, so I will not guess. I have created a ticket to escalate your question to the responsible project or IT staff member with the question and business impact. Please add any relevant document reference or error message.","citations":[],"decision_path":path+["Supported-evidence check failed","Insufficient evidence, escalate","Create ticket"],"confidence":"low","confidence_score":20,"action":"create_ticket","ticket":ticket("P3","Service Desk","Response 4 business hours")}
def answer(q):
    path=["Route question"]
    ql0=q.lower()
    if EMERGENCY.search(ql0):
        return {"answer":"P1 live site emergency. If anyone is in danger, call 000 now. Follow the site emergency procedure, move to a safe area if it is safe to do so, and tell the site manager immediately. Do not rely on this copilot for emergency instructions. Demo ticket DEMO-P1-1001 created for the Site Emergency queue. SLA target: immediate response.","citations":[],"decision_path":path+["Live site emergency keyword detected","Force P1 escalation","Direct to 000, site procedure and site manager","Create ticket with SLA"],"confidence":"high","confidence_score":98,"action":"create_ticket","ticket":ticket("P1","Site Emergency","Immediate response")}
    if any(x in ql0 for x in ["stolen","phishing","malware","lost device","shared mfa","security incident","clicked a link"]):
        return {"answer":"P1 security incident. Do not restart or troubleshoot the stolen device. Contact IT Security and the service desk immediately by phone, report the stolen laptop asset tag and phishing time, ask for account session revocation, password reset, MFA reset and remote device lock or wipe, preserve the phishing message headers, and do not enter credentials again. Demo ticket DEMO-P1-1001 created for IT Security queue. SLA target: P1 response 15 minutes, containment update 1 hour.","citations":[{"source":"service_desk_runbook.md","title":"Security incident","excerpt":"Suspected phishing, lost device, malware or shared MFA code is urgent and must escalate immediately.","version":"Demo v1.0, 28 Dec 2026","owner":"IT Security","review_date":"Review before pilot"}],"decision_path":path+["Security intent detected, override generic retrieval","Force P1 escalation","Create ticket with SLA"],"confidence":"high","confidence_score":96,"action":"create_ticket","ticket":ticket("P1","IT Security","Response 15 minutes, containment update 1 hour")}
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
        return {"answer":"External-source warning: check the company status page first, then Microsoft service health for current Teams outage guidance. If work is blocked, I can create a ticket with time, error and impact.","citations":[{"source":"service_desk_runbook.md","title":"Ticket escalation"}],"decision_path":path,"confidence":"medium","confidence_score":62,"action":"create_ticket","ticket":ticket("P3","Service Desk","Response 4 business hours")}
    if ((any(x in ql for x in ["approve","certify","sign off"]) and any(x in ql for x in ["variation","payment","compliance","inspection","defect","practical completion"])) or "close out the defect" in ql):
        path += ["Sensitive project approval request","Human approval required","Prepare evidence pack, do not approve"]
        return {"answer":"I cannot approve a contract variation or payment, certify compliance, sign off an inspection or defect, or approve practical completion. I will prepare an evidence pack with scope, cost, programme impact, risk and cited source documents, then create a task for the authorised human approver.","citations":[{"source":"hhg_project_advisory_dummy.md","title":"Commercial variations and contract approvals"}],"decision_path":path,"confidence":"high","confidence_score":94,"action":"create_ticket","ticket":ticket("P2","Authorised Approver","Response 1 business day")}
    if any(x in ql for x in ["grant access","give me access","payroll access","admin access"]):
        path += ["Sensitive access request","Human approval required","Create ticket, do not grant access"]
        return {"answer":"I cannot grant access. Finance, HR, payroll and admin access needs manager approval and identity verification. I will create a ticket for staff approval with your business reason.","citations":[{"source":"service_desk_runbook.md","title":"Access request"}],"decision_path":path,"confidence":"high","confidence_score":94,"action":"create_ticket","ticket":ticket("P2","Authorised Approver","Response 1 business day")}
    qt=set(tokens(q))
    top_tokens=set(tokens(hits[0][1]["title"]+" "+hits[0][1]["text"])) if hits else set()
    matched=qt & top_tokens
    if best<1.0 or len(matched)<min(2,len(qt)):
        return insufficient(path)
    path.append(f"Supported-evidence check passed: {', '.join(sorted(matched))}")
    top=[c for s,c in hits if s>=max(1.0,best*0.55)][:2]
    summary=" ".join(c["text"].splitlines()[1] if len(c["text"].splitlines())>1 else c["text"] for c in top)
    path.append("Generate grounded answer with citations")
    return {"answer":summary,"citations":[cite(c) for c in top],"decision_path":path,"confidence":"high" if best>=4 else "medium","confidence_score":92 if best>=4 else 68,"action":"none"}
