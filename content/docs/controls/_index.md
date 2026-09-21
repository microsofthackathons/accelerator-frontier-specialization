---
title: "Audit Controls"
linkTitle: "Controls"
description: "All four capability domains and the eight controls the Frontier Partner Specialization audit assesses."
weight: 50
---

The audit is organised into **four capability domains** spanning agentic
delivery (Sections 1 and 2) and secure agent practice (Sections 3 and 4).
There are **eight controls** in total.

The security section is deliberately split in two: **Secure Agent
Development** validates your ability to build agents that are secure by
design, while **Secure Agent Platform Administration** validates your ability
to implement the systems that secure, govern, and monitor agents at scale.

## The eight controls

| Control | Domain | Validates | Path |
|---|---|---|---|
| [1.1 Cross-Product Agentic Solution](/docs/controls/1-1-cross-product-agentic-solution/) | 1.0 Cross-Product Agentic Capability | End-to-end agentic delivery: experience, architecture, intelligence layer, data outcome | — |
| [2.1 Foundry, Orchestration & GitHub Copilot](/docs/controls/2-1-foundry-orchestration-copilot/) | 2.0 Microsoft Foundry and GitHub Copilot | Hands-on Foundry build, orchestration framework, Copilot on both partner and customer side | — |
| [3.1 Agent Identity & Access Design](/docs/controls/3-1-agent-identity-access-design/) | 3.0 Secure Agent Development | Distinct agent identity, least privilege, conditional access, non-shared auth | Maker |
| [3.2 Data Boundary & Protection Design](/docs/controls/3-2-data-boundary-protection-design/) | 3.0 Secure Agent Development | What data the agent may reach and what it may emit | Maker |
| [3.3 Secure Build Practices & Guardrails](/docs/controls/3-3-secure-build-practices-guardrails/) | 3.0 Secure Agent Development | AI threat modelling, content filtering, guardrails, tool governance, human-in-the-loop | Maker |
| [4.1 Identity Governance, Lifecycle & Registry](/docs/controls/4-1-identity-governance-lifecycle-registry/) | 4.0 Secure Agent Platform Administration | Operational agent identity governance and centralised registry | Platform |
| [4.2 Data Protection Policy Implementation](/docs/controls/4-2-data-protection-policy-implementation/) | 4.0 Secure Agent Platform Administration | Classification, DLP, retention, and eDiscovery covering agent interactions | Platform |
| [4.3 Threat Detection & Security Operations](/docs/controls/4-3-threat-detection-security-operations/) | 4.0 Secure Agent Platform Administration | AI-specific detections and agent telemetry in the SIEM/XDR | Platform |

## Maker Path and Platform Path

Sections 3 and 4 assess two different competencies against the same customer
engagements, and they are evidenced differently.

| | Maker Path (Section 3) | Platform Path (Section 4) |
|---|---|---|
| **Validates** | Partner as a competent *builder* of agents that are secure by design | Partner as a competent *administrator* of the platform agents run on |
| **Evaluated against** | Partner-authored design artifacts | Operational evidence from a deployed customer environment |
| **Typical artifact** | Threat model, identity architecture, classification taxonomy | SIEM rule export, access review record, DLP enforcement log |

## Artifact reuse between the paths

Three design artifacts are read twice - once as Section 3 design evidence and
again as the Section 4 operational baseline. The auditor explicitly does not
require a second copy.

| Design artifact (Section 3) | Reused as (Section 4) | What must be added |
|---|---|---|
| Agent identity & RBAC matrix (3.1) | Governance baseline for 4.1 | Operational records: approvals, access reviews, decommissioning |
| Classification taxonomy (3.2) | Design baseline for 4.2 | Enforced DLP policy plus evidence of an alert, block, or incident |
| AI threat model (3.3) | Detection-mapping baseline for 4.3 | A populated detection column joining each threat to a deployed detection |

{{% alert type="tip" title="Design once, evidence twice" %}}
Plan these three artifacts at the start of the engagement, not at audit
preparation time. Each one satisfies items in two separate controls, and the
Section 4 version is only credible if the operational records accumulated
while the solution was actually running.
{{% /alert %}}

## Before you work through the controls

- Confirm each engagement you intend to present meets the
  [Qualifying Frontier Project](/docs/glossary/) definition - it is strict,
  and it gates every control.
- Read [Scoring considerations](/docs/scoring/) for the customer floor, the
  equivalency clause, and the customer consistency rule that constrains which
  engagements Sections 3 and 4 may use.
- Use the [Reference architectures](/docs/architectures/) to shape engagements
  that generate this evidence as a by-product of delivery.
- Track status for every control in the [Evidence tracker](/docs/evidence-tracker/).
