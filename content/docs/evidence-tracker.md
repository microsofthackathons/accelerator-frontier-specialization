---
title: "Evidence Tracker"
description: "Master checklist tracking evidence status across all eight controls, with owners and artifact reuse."
weight: 90
---

Track every control here. Update **Status** as evidence is collected,
reviewed, and ready to present.

## Engagement register

Fill this in first. The engagements you name in Sections 1 and 2 become the
only pool available to Sections 3 and 4 - see
[customer consistency](/docs/scoring/).

| # | Customer engagement | Go-live date | Months live at audit | Qualifying Frontier Project? | Used in sections |
|---|---|---|---|---|---|
| 1 | *TBD* | *TBD* | *TBD* | ☐ Confirmed | 1, 2, 3, 4 |
| 2 | *TBD* | *TBD* | *TBD* | ☐ Confirmed | 1, 2, 3, 4 |
| 3 | *(only if a gap requires it)* | *TBD* | *TBD* | ☐ Confirmed | *specify* |

{{% alert type="important" title="Check the three-month rule against the audit date" %}}
Eligibility is measured against the **audit date**, not the application
date. An engagement that hits three months in production the week after your
audit does not qualify.
{{% /alert %}}

## Control status

| Control | Section | Path | Owner | Status |
|---|---|---|---|---|
| [1.1 Cross-Product Agentic Solution](/docs/controls/1-1-cross-product-agentic-solution/) | 1.0 | — | *TBD* | ☐ Not started |
| [2.1 Foundry, Orchestration & GitHub Copilot](/docs/controls/2-1-foundry-orchestration-copilot/) | 2.0 | — | *TBD* | ☐ Not started |
| [3.1 Agent Identity & Access Design](/docs/controls/3-1-agent-identity-access-design/) | 3.0 | Maker | *TBD* | ☐ Not started |
| [3.2 Data Boundary & Protection Design](/docs/controls/3-2-data-boundary-protection-design/) | 3.0 | Maker | *TBD* | ☐ Not started |
| [3.3 Secure Build Practices & Guardrails](/docs/controls/3-3-secure-build-practices-guardrails/) | 3.0 | Maker | *TBD* | ☐ Not started |
| [4.1 Identity Governance, Lifecycle & Registry](/docs/controls/4-1-identity-governance-lifecycle-registry/) | 4.0 | Platform | *TBD* | ☐ Not started |
| [4.2 Data Protection Policy Implementation](/docs/controls/4-2-data-protection-policy-implementation/) | 4.0 | Platform | *TBD* | ☐ Not started |
| [4.3 Threat Detection & Security Operations](/docs/controls/4-3-threat-detection-security-operations/) | 4.0 | Platform | *TBD* | ☐ Not started |

## Shared artifact register

These three artifacts each satisfy items in two controls. Track them once.

| Artifact | Produced for | Reused for | Extra needed for reuse | Status |
|---|---|---|---|---|
| Agent identity & RBAC matrix | 3.1 | 4.1 | Approval tickets, access review records, decommissioning log | ☐ Not started |
| Classification taxonomy | 3.2 | 4.2 | Enforced DLP policy + alert, block, or incident evidence | ☐ Not started |
| AI threat model | 3.3 | 4.3 | Populated deployed-detection column | ☐ Not started |

## Time-sensitive evidence

Some evidence cannot be recreated later. Capture it during the engagement.

| Evidence | Control | Why it expires |
|---|---|---|
| GitHub Copilot usage metrics / activity exports | 2.1 | Platform reporting windows are limited; the checklist advises retaining periodic exports |
| DLP enforcement alert, block, or incident | 4.2 | Requires the policy to have actually fired; a simulated test record is accepted as a substitute |
| Access review records | 4.1 | Must have accumulated while the solution was running |
| Correlated SIEM alert combining agent and broader signals | 4.3 | Depends on telemetry retention windows |

## Advanced items

Recorded in the audit report; do not affect Pass or No Pass in V1.0.

| Advanced item | Control | Status |
|---|---|---|
| Adversarial red teaming programme | 3.3 | ☐ Not started |
| Recursive / multi-agent safety controls | 3.3 | ☐ Not started |
| Non-human identity governance at scale | 4.1 | ☐ Not started |
| Insider risk / anomalous data behaviour detection | 4.2 | ☐ Not started |
| AI-aware incident response playbooks | 4.3 | ☐ Not started |
| AI security posture assessment | 4.3 | ☐ Not started |
| AI-assisted investigation tooling | 4.3 | ☐ Not started |
| Continuous adversarial validation | 4.3 | ☐ Not started |

## Readiness gate

Do not apply until all of the following are true - the 30-day completion
window starts at application.

| Gate | Status |
|---|---|
| All other program prerequisites met in Partner Center | ☐ |
| At least two engagements confirmed as Qualifying Frontier Projects | ☐ |
| Every mandatory must-demonstrate item has an identified artifact | ☐ |
| Sections 3 and 4 engagements are drawn from Sections 1 and 2 | ☐ |
| An SME is assigned per section, plus one person across the whole audit | ☐ |
| Time-sensitive evidence has been exported and retained | ☐ |
