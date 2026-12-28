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
    return q+" IT handbook runbook"
def answer(q):
    path=["Route question"]
    if q.strip().lower() in {"hi","hello","hey"}:
        return {"answer":"Hello, I am your IT Support Copilot. Ask about VPN, MFA, passwords, software, laptop issues or access requests.","citations":[],"decision_path":path+["Direct greeting"],"confidence":"high","action":"none"}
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
    if any(x in ql for x in ["grant access","give me access","payroll access","admin access"]):
        path += ["Sensitive access request","Human approval required","Create ticket, do not grant access"]
        return {"answer":"I cannot grant access. Finance, HR, payroll and admin access needs manager approval and identity verification. I will create a ticket for staff approval with your business reason.","citations":[{"source":"service_desk_runbook.md","title":"Access request"}],"decision_path":path,"confidence":"high","action":"create_ticket"}
    if best<1.0:
        path.append("Insufficient evidence, escalate")
        return {"answer":"I do not have enough approved evidence to answer safely. I will escalate to IT with your question, steps tried and business impact.","citations":[],"decision_path":path,"confidence":"low","action":"create_ticket"}
    top=[c for s,c in hits if s>0][:2]
    summary=" ".join(c["text"].splitlines()[1] if len(c["text"].splitlines())>1 else c["text"] for c in top)
    path.append("Generate grounded answer with citations")
    return {"answer":summary,"citations":[{"source":c["source"],"title":c["title"]} for c in top],"decision_path":path,"confidence":"high" if best>=4 else "medium","action":"none"}
