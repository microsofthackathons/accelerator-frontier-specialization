---
title: "2.1 Foundry, Orchestration & GitHub Copilot"
linkTitle: "2.1 Foundry & GitHub Copilot"
description: "Hands-on agent development in Microsoft Foundry, a Microsoft orchestration framework, and GitHub Copilot adoption on both the partner and customer side."
weight: 21
control: "2.1"
section: "2.0 Microsoft Foundry and GitHub Copilot Capabilities"
---

{{< badge text="Section 2.0" variant="brand" >}} {{< badge text="Mandatory" variant="warning" >}}

Control 2 validates Microsoft Foundry, the Microsoft orchestration framework
in use, and GitHub Copilot adoption on both the partner side and the customer
side.

## The requirement

Partner must demonstrate hands-on agent development using Microsoft Foundry,
including documented model selection rationale aligned to customer scenarios;
use of a Microsoft orchestration framework (Foundry Agent Service **or**
Microsoft Agent Framework); use of GitHub Copilot in the agent development
workflow; and customer-side adoption of GitHub Copilot attributable to the
partner engagement.

## What you must demonstrate

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Documented Microsoft Foundry-based delivery associated with the named customer engagement | ☐ Not started |
| 2 | Integration of LLM and/or SLM models from the Microsoft Foundry catalog, with documented model role, function, and intended customer scenario for each model used | ☐ Not started |
| 3 | Orchestration framework selection - Foundry Agent Service or Microsoft Agent Framework - and its use in the delivered solution | ☐ Not started |
| 4 | GitHub Copilot usage in code generation and/or testing during partner-side agent development | ☐ Not started |
| 5 | Customer-side evidence showing GitHub Copilot procurement, implementation, or SDLC integration resulting from the partner engagement | ☐ Not started |

{{% alert type="caution" title="This control names specific products" %}}
The equivalency clause does **not** apply to Section 2. The checklist states
that this control validates Microsoft Foundry and GitHub Copilot
specifically, and that alternative platforms do not satisfy it.
{{% /alert %}}

## The two hardest items

Items 4 and 5 fail more often than the rest of this control combined, for two
distinct reasons.

### Item 4 - partner-side Copilot use

The checklist is explicit that the following demonstrate *enablement or
claimed use only* and are **not sufficient on their own**:

- License assignment
- IDE configuration
- Self-authored workflow documentation
- Pull-request descriptions
- Commit annotations

Each of these must be accompanied by **system-generated Copilot activity
evidence**. Copilot usage metrics may be evidenced through reports or exports
generated during the engagement period.

{{% alert type="warning" title="Export usage data during the engagement" %}}
Platform reporting windows are limited. The checklist advises partners to
retain periodic exports. If you wait until audit preparation to pull Copilot
usage metrics for an engagement that finished eight months ago, the data may
no longer be retrievable - and there is no substitute artifact.
{{% /alert %}}

### Item 5 - customer-side Copilot adoption

Internal partner Copilot adoption alone is not sufficient. You need evidence
that the *customer* procured, implemented, or integrated Copilot as a result
of your engagement.

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Adding more engagements | Permitted where the primary engagement satisfies Foundry, orchestration, and partner-side Copilot items but the customer did not adopt Copilot - in that case the additional engagement supplies only the customer-adoption artifact |

{{% alert type="note" title="The one exception to Qualifying Frontier Project" %}}
Every customer engagement presented under any control must be a Qualifying
Frontier Project - **except** an additional engagement introduced solely to
provide customer-side GitHub Copilot adoption evidence under this control.
That is the only stated exception in the checklist.
{{% /alert %}}

## Accepted documentation

- Foundry deployment summary or Foundry workspace screenshot showing the build platform
- Model inventory documentation identifying the role, function, and intended customer scenario for each LLM or SLM used
- Orchestration architecture or workflow documentation referencing Foundry Agent Service or Microsoft Agent Framework
- Pipeline or IDE configuration showing Copilot integration on the partner side
- Code samples, pull requests, or commit history showing Copilot-assisted code generation or testing by the relevant developers during the customer engagement
- Developer workflow or project-specific delivery records evidencing GitHub Copilot usage, such as testing records, development workflow documentation, pull requests, or commit annotations
- Customer purchase order, license procurement record, or order form for Copilot
- Customer SDLC documentation updated to reference Copilot
- Customer rollout or implementation plan referencing Copilot
- Customer approval email, meeting note, or rollout documentation confirming GitHub Copilot adoption

## Model selection rationale

Item 2 asks for more than a model list. For each model in the solution,
document three things:

| Field | What to capture |
|---|---|
| Role | Where the model sits in the solution - orchestrator, extractor, summariser, classifier, embedding |
| Function | What it actually does with its input |
| Intended customer scenario | Why this model, for this customer's use case, over the alternatives |

Recording the rationale at selection time costs minutes; reconstructing it at
audit time is guesswork that an auditor can usually detect.
