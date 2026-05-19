# CMMC Agent Suite
### Rugged Cross Defense LLC | vCISO RJ
**Multi-Agent CMMC Consulting Operations Platform — Powered by Claude Code**

---

## THE SIX AGENTS

| # | Agent | Slash Command | Mission |
|---|---|---|---|
| 1 | CMMC Scoping Advisor | `/scope` | CUI boundary analysis, asset categorization, enclave design |
| 2 | Policy Writer | `/policy` | NIST SP 800-171 policies, SSP content, POA&M |
| 3 | Evidence Reviewer | `/evidence` | Evidence scoring, gap analysis, audit readiness |
| 4 | GCC High Analyst | `/gcchigh` | Microsoft GCC High config, licensing, CMMC mapping |
| 5 | Proposal Generator | `/proposal` | SOW drafting, pricing, LinkedIn authority content |
| 6 | Assessor Simulator | `/challenge` | Mock C3PAO challenges, interview prep, SPRS scoring |

---

## REPOSITORY STRUCTURE

```
cmmc-agent-suite/
├── CLAUDE.md                          ← Orchestrator (root context for Claude Code)
├── README.md
├── .gitignore
├── .claude/
│   └── commands/
│       ├── scope.md                   ← /scope → Agent 1
│       ├── policy.md                  ← /policy → Agent 2
│       ├── evidence.md                ← /evidence → Agent 3
│       ├── gcchigh.md                 ← /gcchigh → Agent 4
│       ├── proposal.md                ← /proposal → Agent 5
│       └── challenge.md              ← /challenge → Agent 6
├── shared/
│   └── context/
│       ├── cmmc-domains.md            ← All 110 practices reference
│       └── client-profile-template.md ← Client intake template
└── scripts/
    └── orchestrate.sh
```

---

## QUICK START

```bash
# 1. Install Claude Code
npm install -g @anthropic-ai/claude-code

# 2. Open this repo in Claude Code
cd cmmc-agent-suite
claude

# 3. Use slash commands
/scope    → CMMC scoping and CUI boundary analysis
/policy   → Policy and SSP generation
/evidence → Evidence review and gap analysis
/gcchigh  → GCC High configuration analysis
/proposal → SOW and proposal generation
/challenge → Assessor challenge simulation
```

---

## RECOMMENDED WORKFLOW

```
Step 1 — /scope      → Define the boundary
Step 2 — /evidence   → Score current posture
Step 3 — /policy     → Build the policy suite
Step 4 — /gcchigh    → Configure cloud environment
Step 5 — /challenge  → Mock assessment drill
Step 6 — /proposal   → Generate follow-on SOW
```

---

## SECURITY NOTE

Files in `shared/outputs/` and `shared/context/client-*.md` are gitignored.
**NEVER commit client names, contract numbers, or PII to this repository.**

---

## BUILT FOR

**Ryan (vCISO RJ)**
CMMC Certified Professional (CCP) | CCA Candidate
Principal Consultant, Rugged Cross Defense LLC
Cybersecurity Staff Consultant, A-LIGN (C3PAO)
Director of Student Success, Lionfish Cybersecurity (Cyber AB ATP)
Sergeant First Class, Indiana National Guard

---

*Rugged Cross Defense LLC | "Protecting the mission, one control at a time."*
