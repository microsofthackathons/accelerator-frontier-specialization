---
title: "3.2 Data Boundary & Protection Design"
linkTitle: "3.2 Data Boundary & Protection"
description: "Explicit design of data protection controls - what data the agent may reach, and what it may emit."
weight: 32
control: "3.2"
section: "3.0 Secure Agent Development"
path: "Maker"
---

{{< badge text="Section 3.0" variant="brand" >}} {{< badge text="Maker Path" variant="info" >}} {{< badge text="Mandatory" variant="warning" >}}

## The requirement

Partner must demonstrate explicit design of data protection controls in their
agents - defining what data the agent may reach and what it may emit.

## What you must demonstrate

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Explicit data access boundaries per agent workload, including approved sources, read/write/execute scope, and defined workload isolation | ☐ Not started |
| 2 | DLP-aware agent design incorporating classification labels and sensitivity context in prompts, responses, and tool invocations | ☐ Not started |
| 3 | Data residency and sovereignty design covering runtime, data sources, and output storage locations | ☐ Not started |

{{% alert type="important" title="Reach and emit are two separate questions" %}}
Item 1 governs what the agent can *reach*. Item 2 governs what it can
*emit*. A design that scopes data sources tightly but says nothing about
sensitivity context flowing into responses and tool calls answers only half
of this control.
{{% /alert %}}

### Residency covers three locations

Item 3 is frequently under-scoped to the data source alone. The checklist
names three:

| Location | What to document |
|---|---|
| Runtime | Where the agent and its models actually execute |
| Data sources | Where the data the agent reads is stored |
| Output storage | Where responses, logs, and generated artifacts land |

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

## Accepted documentation

- Per-agent approved-source allowlist with read/write/execute scope
- Classification taxonomy document covering agent access patterns
- Design excerpt showing label propagation through prompts, responses, and tool calls
- Residency map or region inventory covering runtime, data sources, and output storage
- Architecture diagram with data flow paths, sensitivity tags, and residency zones annotated
- Data-source registry scoped to the agent

## Notes

{{% alert type="note" title="Equivalency clause applies" %}}
Equivalent classification and DLP-aware design on approved alternative
platforms qualifies.
{{% /alert %}}

## Carries forward to 4.2

The **classification taxonomy** from this control is the design baseline for
[Control 4.2](/docs/controls/4-2-data-protection-policy-implementation/)'s
operational policy. Control 3.2 asks whether you designed the taxonomy;
Control 4.2 asks whether it is enforced and whether you can show an alert, a
block, or an incident proving it.
