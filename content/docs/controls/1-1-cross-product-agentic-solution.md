---
title: "1.1 Cross-Product Agentic Solution"
linkTitle: "1.1 Cross-Product Agentic Solution"
description: "End-to-end evidence of an agentic AI experience delivered for a defined customer business use case."
weight: 11
control: "1.1"
section: "1.0 Cross-Product Agentic Capability"
---

{{< badge text="Section 1.0" variant="brand" >}} {{< badge text="Mandatory" variant="warning" >}}

Control 1 validates the partner's end-to-end agentic delivery, including the
customer experience, solution architecture, intelligence layer, and data
outcomes.

## The requirement

Partner must show end-to-end evidence of an agentic AI experience delivered
for a defined customer business use case including the agent's role, the
interface (where applicable), the workflow from input to outcome, the
underlying intelligence layer, the data platform, and the data-driven outcome
observed in the customer's business.

## What you must demonstrate

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Documented delivery of an agentic workflow for a defined customer business use case | ☐ Not started |
| 2 | End-to-end workflow documentation or visualisation showing input or trigger, reasoning process, tool or data invocation, and resulting outcome | ☐ Not started |
| 3 | User interface evidence where applicable - not required for middleware-only agents, which must be documented as not applicable in the audit record | ☐ Not started |
| 4 | Solution architecture documentation covering hosting and execution components, service interactions and dependencies, deployment topology, and applicable security, governance, and monitoring components | ☐ Not started |
| 5 | Documented intelligence-layer architecture using approved technologies or generally available successors, including secure data connectivity and named reasoning orchestration patterns | ☐ Not started |
| 6 | Data platform identification; where data services are in scope, integration with Microsoft Fabric via documented pipelines | ☐ Not started |
| 7 | Data model, ontology, or domain architecture for at least one agent, aligned to a recognised data standard or best practice | ☐ Not started |
| 8 | Customer-approved business or operational outcome documentation supported by workflow outputs, KPI reporting, decision artifacts, or deployment reporting evidence | ☐ Not started |

{{% alert type="important" title="Chain-of-thought is not required" %}}
Item 2 asks you to show the reasoning *stage* of the workflow. The checklist
states explicitly that disclosure of private model chain-of-thought is not
needed. Document that reasoning occurs and what it consumes and produces -
you do not need to expose model internals.
{{% /alert %}}

### The four workflow stages

Item 2 is assessed against four named stages. A workflow diagram that omits
one of them does not satisfy the item.

| Stage | What the diagram must show |
|---|---|
| Input / trigger | What starts the workflow - user utterance, event, schedule, or upstream system |
| Reasoning | Where the agent decides what to do, and on what basis |
| Tool / data invocation | Which tools, APIs, or data sources the agent calls, and with what scope |
| Outcome | The action taken or artifact produced, and where it lands in the business |

### Intelligence layer and orchestration patterns

The checklist names **Foundry IQ / Fabric IQ / Work IQ** as the approved
intelligence-layer technologies, and allows generally available successors.
Your architecture must name the reasoning orchestration patterns it uses -
for example RAG, vector search, tool routing, or agent-to-agent (A2A).

### Cross-product scope

A **Cross-Product Solution** spans two or more Microsoft product surfaces -
for example Microsoft Foundry plus Microsoft 365 Copilot, or Azure plus
Fabric. A single-surface solution does not meet the intent of this section.

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) Frontier-qualified customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Adding more engagements | Permitted only where a single engagement does not satisfy every must-demonstrate item; the additional engagement supplies only the missing capability |

Every engagement presented must meet the
[Qualifying Frontier Project](/docs/glossary/) definition.

## Accepted documentation

Any combination of the following that satisfies every must-demonstrate item.
Where one artifact covers several items, cite it under each without
duplicating it - auditors do not require duplicate artifacts that re-prove
the same fact.

- Customer scenario summary identifying the business or operational outcome
- Master solution architecture diagram (logical and physical) with hosting, service interactions, and deployment topology annotated
- Agentic workflow or sequence diagram showing all four stages
- UI screenshots or recorded demonstration of the agent in the customer's production environment
- Intelligence-layer architecture diagram with data connectivity and orchestration patterns labelled
- Fabric pipeline, lakehouse, or semantic model documentation, where data services are in scope
- Data model, industry-specific ontology (FHIR, CDM, HL7, and similar), or domain-driven architecture documentation with at least one deployed agent workflow
- Documented standards reference, design validation record, or architecture review documentation identifying the applicable industry, platform, or organisational standards used in the design
- Signed customer business outcome statement with a measurable KPI delta or decision artifact
- Sample insight, dashboard, or Power BI / Fabric report tied to the agent's output

## Designing an engagement that produces this evidence

The master architecture diagram, the workflow diagram, and the signed outcome
statement are the three artifacts most often reconstructed after the fact -
and reconstruction is visible to an auditor. Produce them as delivery
artifacts instead.

See [Reference architectures](/docs/architectures/) for architecture baselines
that already carry the hosting, topology, and intelligence-layer detail item 4
and item 5 ask for, along with guidance on when each baseline is and is not an
appropriate starting point.
