---
title: "Offering one-pager"
linkTitle: "Offering one-pager"
description: "A template for shaping an agentic offering so that audit evidence is a delivery outcome rather than an afterthought."
weight: 10
---

This is a template to adapt, not a form to fill in. The value is in the
constraint it imposes: if a control does not appear as a named deliverable, it
will not exist as evidence.

## The shaping question

> If we deliver this offering exactly as scoped, which of the eight controls
> can we evidence on the day of the audit without asking the customer for
> anything extra?

Anything you cannot answer confidently is either a deliverable you need to add
or a control you must cover from a different engagement.

## Template

### Offering name and one-line promise

State the customer outcome, not the technology. *"Put a governed agent into
production against your service-desk data in eight weeks"* is an offering;
*"agentic AI enablement"* is a brochure.

### The business problem

The measurable outcome the agent is meant to move. This is not marketing copy —
criterion (b) of the Qualifying Frontier Project definition requires a
**measurable business or operational outcome attributable to the agent**, so
whatever you write here has to be something you can still measure three months
after go-live.

Agree the baseline measurement *before* go-live. Attribution after the fact is
the single most common reason criterion (b) fails.

### Scope — the Microsoft surfaces in play

Control 1.1 requires at least two Microsoft product surfaces. Name them here
and name what each one does.

| Surface | What it contributes | Evidences |
|---|---|---|
| e.g. Microsoft Foundry | Agent runtime, orchestration, model | 1.1, 2.1 |
| e.g. Microsoft Fabric | Governed data and documented pipelines | 1.1, 3.2 |
| e.g. Microsoft 365 Copilot | The surface the user actually meets | 1.1 |
| e.g. GitHub Copilot | The development workflow | 2.1 |

An Azure-only design will not satisfy the Cross-Product test, however good it
is. Decide the second surface at scoping time, when it is still a design
choice rather than a retrofit.

### Deliverables that double as evidence

Write the deliverable in the language the customer bought, and record the
control alongside it.

| Deliverable | Customer value | Evidences |
|---|---|---|
| Solution architecture with hosting and deployment topology | They know what was built and can run it | 1.1 |
| Model selection rationale with cost, latency and quality results | They understand why this model, and when to revisit | 2.1 |
| Agent identity and RBAC matrix | They can answer "what can this agent reach?" | 3.1, 4.1 |
| Data classification and boundary design | They know which data the agent may see | 3.2, 4.2 |
| AI threat model with mitigations | They can brief their own security function | 3.3, 4.3 |
| Monitoring, alerting and SIEM integration | The agent is operable, not just live | 4.3 |
| Agent registry entry with named owner | Someone is accountable after you leave | 4.1 |

Every row is a genuine consulting deliverable. That is the test of a
well-shaped offering: nothing on the list exists only for the audit.

### Duration and team

Be honest about the elapsed time. The three-month production-usage requirement
means an engagement that ends at go-live cannot be audit evidence until a full
quarter later. Build that into the commercial conversation — a short support or
optimisation tail both serves the customer and gets you the operational
evidence Section 4 needs.

### Architecture anchor

Name the published architecture the design follows, and be accurate about its
maturity label. See [reference architectures](/docs/architectures/) — and note
that citing a *solution idea* as a production blueprint asserts something
Microsoft's own page declines to assert.

{{% alert type="caution" title="Do not promise preview capabilities in a fixed-scope offering" %}}
Several of the most attractive capabilities in this space are preview. Preview
features change, and they are weak audit evidence for a workload that must have
been live for three months. Scope on what is generally available in the
customer's cloud and region, and treat preview as upside.
{{% /alert %}}
