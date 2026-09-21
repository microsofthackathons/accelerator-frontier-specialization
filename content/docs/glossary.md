---
title: "Glossary"
description: "Definitions used for audit purposes in the Frontier Partner Specialization checklist."
weight: 25
---

These definitions apply throughout the audit checklist. They are used for
audit purposes and align to how compliance is assessed during the
specialization audit - several of them are narrower than the everyday
industry usage of the same word, so read them carefully before selecting the
engagements you will present.

## Qualifying Frontier Project

This is the single most important definition in the checklist. Every customer
engagement presented under any control must meet it - with one exception,
noted below.

A Qualifying Frontier Project is a customer engagement that satisfies **all
six** of the following:

| # | Criterion |
|---|---|
| a | Has been live in production for at least three (3) months at the time of audit, with evidence of active operational usage |
| b | Demonstrates a measurable business or operational outcome attributable to the agent |
| c | Includes at least one uniquely assigned agent identity with least-privilege access controls |
| d | Includes at least one governed enterprise data source scoped to the agent |
| e | Includes at least one operational governance or monitoring artifact tied to the agent |
| f | Demonstrates tool invocation, orchestration, or multi-step agent execution beyond single-turn conversational interaction |

{{% alert type="caution" title="Criterion (f) excludes a lot of AI work" %}}
A single-turn conversational assistant - however sophisticated its retrieval
or prompt engineering - does not qualify. The engagement must show tool
invocation, orchestration, or multi-step execution.
{{% /alert %}}

{{% alert type="note" title="The one exception" %}}
The only stated exception is an additional engagement introduced solely to
provide customer-side GitHub Copilot adoption evidence under
[Control 2.1](/docs/controls/2-1-foundry-orchestration-copilot/).
{{% /alert %}}

## Engagement and evidence terms

| Term | Definition |
|---|---|
| **Project / Completed Project** | A customer engagement deployed to production and formally completed. Design-only, in-progress, or internal efforts do not qualify. Customer sign-off documented where required. |
| **Go-Live** | The date on which the customer solution becomes operational in a production environment. Test, lab, or pilot environments do not qualify unless formally transitioned to production. |
| **Customer Sign-Off** | Documented confirmation that the delivered solution met agreed requirements. Verbal confirmation or undocumented approval is insufficient. |
| **Timeframe** | Eligibility is measured against the **audit date**, not the application date. |
| **Evidence** | Must be verifiable, customer-specific, and reproducible. Summaries or excerpts must be traceable to source artifacts. |

## Solution and architecture terms

| Term | Definition |
|---|---|
| **Agent** | An AI-driven software component that can reason, take action, invoke tools, or interact with data on behalf of a user or autonomously, operating under a distinct identity and explicit scope of permissions. |
| **Product Surfaces** | The customer-facing Microsoft platforms, applications, or solution experiences through which Microsoft technologies are delivered, consumed, and integrated - for example Microsoft Foundry plus Microsoft 365 Copilot, or Azure plus Fabric. |
| **Cross-Product Solution** | An agentic solution that spans two (2) or more Microsoft product surfaces. |
| **Agentic Workflow** | The end-to-end path from user or trigger input through agent reasoning, tool or data invocation, action, and outcome. Workflow documentation must show all four stages without requiring disclosure of private model chain-of-thought. |
| **Intelligence Layer** | The architectural layer that enables agents to securely connect to, reason over, and act on customer data. |

## Audit path terms

| Term | Definition |
|---|---|
| **Maker Path** (Section 3) | Controls validating the partner as a competent builder of agents that are secure by design. Evaluated against partner-authored design artifacts. |
| **Platform Path** (Section 4) | Controls validating the partner as a competent administrator of the platform agents run on. Evaluated against operational evidence from a deployed customer environment. |

## Why the distinction matters

The Maker/Platform split is the reason Sections 3 and 4 can look superficially
similar while failing for different reasons. Section 3 asks *did you design
this correctly*; Section 4 asks *is it running, governed, and producing
records*. The same customer solution supplies both, but a design document
alone will not satisfy Section 4, and an operational export alone will not
satisfy Section 3.

See [Audit controls](/docs/controls/) for how the three shared artifacts are
read twice across the two paths.
