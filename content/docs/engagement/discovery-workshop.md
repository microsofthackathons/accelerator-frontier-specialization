---
title: "Discovery workshop"
linkTitle: "Discovery workshop"
description: "A workshop agenda that produces the design artifacts the audit assesses, while the customer is in the room to agree them."
weight: 30
---

A discovery workshop that produces decisions but no documents is the reason
most evidence gets reconstructed later. This agenda is arranged so that each
session ends with an artifact that is simultaneously a customer deliverable and
audit evidence.

Run it over one or two days with the customer's architecture, security, data
and identity people present. The identity and data owners matter most — they
are the ones whose absence turns Controls 3.1 and 3.2 into guesswork.

## Agenda

| Session | Question it answers | Artifact produced | Evidences |
|---|---|---|---|
| Outcome and baseline | What will the agent change, and how will we know? | Metric definition with a pre-go-live baseline and named owner | Criterion (b) |
| Solution shape | What are we building, on what, and where does it run? | Draft solution architecture with hosting and deployment topology | 1.1 |
| Surfaces and data | Which Microsoft surfaces, which systems of record? | Surface map and data source inventory | 1.1 |
| Orchestration and models | How does the agent decide and act? | Orchestration pattern choice and model selection rationale | 1.1, 2.1 |
| Agent identity | Who is this agent, and what may it reach? | Agent identity and RBAC matrix | 3.1, 4.1 |
| Data boundaries | Which data may the agent see, and who says so? | Classification taxonomy and boundary design | 3.2, 4.2 |
| Threats and guardrails | What could go wrong, and what stops it? | AI threat model with mapped mitigations | 3.3, 4.3 |
| Operations | Who watches it, and what happens at 3am? | Monitoring, alerting and escalation design | 4.3 |
| Governance | Who owns it after we leave? | Registry entry, named owner, review cadence | 4.1 |

## Inputs to gather beforehand

- The customer's existing data classification scheme, if they have one. Do not
  invent a taxonomy that conflicts with the one their security team already
  runs — reconciling it later is far harder than adopting it now.
- Their identity model for non-human principals, and whether an agent-identity
  capability is available to them.
- Any existing threat-modelling practice. Anchoring on **STRIDE** and
  cross-checking against **MITRE ATLAS** and the **OWASP Top 10 for LLM
  Applications** is the approach Microsoft's own guidance describes; see
  [references](/docs/references/).
- Their SIEM and XDR estate, and whether agent telemetry can actually reach it.
- Cloud and region. Some AI threat-protection capability is commercial-cloud
  only, which can invalidate a control before you design it.

## Outputs, and what happens to them

Every artifact above is a design artifact. Section 3 assesses them as designs;
Section 4 assesses whether the same things are actually running. Three of them
are read twice, so keep the design and the implementation in step — divergence
between the two is what auditors probe for.

Log each artifact in [the evidence tracker](/docs/evidence-tracker/) as it is
produced, with the customer, the date and where the file lives.

{{% alert type="tip" title="Get the screenshots during the workshop" %}}
Portal views, access reviews, registry entries and dashboard exports take
minutes to capture while you are in the environment with the customer, and are
sometimes impossible to obtain a year later once tenants and staff have moved
on. Capture them as you go.
{{% /alert %}}

{{% alert type="note" title="Agree the demo early" %}}
The audit is a live, remote conversation. Decide during discovery which parts
of this solution you will be able to *show* — not describe — and make sure the
access needed to show them survives the end of the engagement.
{{% /alert %}}
