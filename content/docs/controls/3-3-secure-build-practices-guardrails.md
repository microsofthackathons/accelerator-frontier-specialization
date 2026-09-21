---
title: "3.3 Secure Build Practices & Guardrails"
linkTitle: "3.3 Secure Build & Guardrails"
description: "Repeatable secure-build practices: AI threat modelling, content filtering, system-prompt guardrails, tool governance, and human-in-the-loop design."
weight: 33
control: "3.3"
section: "3.0 Secure Agent Development"
path: "Maker"
---

{{< badge text="Section 3.0" variant="brand" >}} {{< badge text="Maker Path" variant="info" >}} {{< badge text="Mandatory + Advanced" variant="warning" >}}

## The requirement

Partner must demonstrate repeatable secure-build practices for AI agents -
including AI-specific threat modeling, multi-layered content filtering,
system-prompt guardrails, tool-invocation governance, and human-in-the-loop
design.

## Mandatory - required to pass

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Documented AI-specific threat-modeling approach addressing prompt injection, data exfiltration via tools, jailbreak, and runaway loops, using a recognised taxonomy | ☐ Not started |
| 2 | Multi-layered content filtering on agent inputs and outputs, including handling of adversarial inputs | ☐ Not started |
| 3 | System-prompt and safety design with documented guardrails and documented failure-modes testing | ☐ Not started |
| 4 | Tool / plugin governance with allowlists, permission scoping, and call monitoring | ☐ Not started |
| 5 | Human-in-the-loop integration for high-impact or irreversible actions, or a documented N/A with rationale | ☐ Not started |

### The four named threat classes

Item 1 names four threats explicitly. A threat model that covers prompt
injection but omits runaway loops does not satisfy the item.

| Threat | What the model must address |
|---|---|
| Prompt injection | Untrusted input steering the agent away from its intended instruction |
| Data exfiltration via tools | The agent being induced to send data outward through a legitimate tool |
| Jailbreak | Circumvention of safety instructions and guardrails |
| Runaway loops | Unbounded recursion or repeated invocation without a termination condition |

A recognised taxonomy is required - **OWASP LLM Top 10**, **MITRE ATLAS**, or
equivalent. Name the taxonomy in the document and map your threats to it.

## Advanced - recorded, not required

These are recorded in the audit report when present but **do not affect Pass
or No Pass** in V1.0. They are carried forward from v0.1 items 4.3.6 and
4.3.7.

| # | Advanced item | Status |
|---|---|---|
| A1 | Adversarial red teaming programme for AI agents - documented engagement, findings, and remediation | ☐ Not started |
| A2 | Recursive and multi-agent safety controls - design addressing emergent behaviours in agent-to-agent invocation and recursive workflows | ☐ Not started |

{{% alert type="tip" title="Advanced items are still worth presenting" %}}
They do not change the outcome in V1.0, but they are recorded in the audit
report, and the checklist notes the working group may revisit their status in
a future revision. Anything already in place is worth showing.
{{% /alert %}}

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

Artifacts need only satisfy every **mandatory** item.

## Accepted documentation

- AI threat model document with taxonomy reference and threat coverage
- Content-filter architecture excerpt and configuration export
- Test cases or red-team results showing filter behaviour on adversarial inputs
- System prompt and guardrail design document
- Tool / plugin allowlist or registry with permission scopes
- Agentic workflow or sequence diagram showing human-in-the-loop checkpoints within the workflow
- Human-in-the-loop design note documenting the human review step, or an N/A rationale where absent

## Notes

{{% alert type="note" title="Equivalency clause applies" %}}
The auditor evaluates the capability outcome, not the specific product.
{{% /alert %}}

## Carries forward to 4.3

The **AI threat model** from this control is reused as the detection-mapping
baseline for
[Control 4.3](/docs/controls/4-3-threat-detection-security-operations/). You
add a detection column to the existing model rather than producing a second
artifact - that column is what joins Maker Path design to Platform Path
operations.

Design the threat model as a table from the outset, with a column left empty
for the deployed detection that will answer each threat.
