---
title: "4.3 Threat Detection & Security Operations for Agents"
linkTitle: "4.3 Threat Detection & SecOps"
description: "Detection, investigation, and incident response capabilities specific to AI agent threats - extending SOC operations to agent attack surfaces."
weight: 43
control: "4.3"
section: "4.0 Secure Agent Platform Administration"
path: "Platform"
---

{{< badge text="Section 4.0" variant="brand" >}} {{< badge text="Platform Path" variant="info" >}} {{< badge text="Mandatory + Advanced" variant="warning" >}}

## The requirement

Partner must demonstrate detection, investigation, and incident response
capabilities specific to AI agent threats - extending SOC operations to
agent-specific attack surfaces.

## Mandatory - required to pass

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Detections for AI-specific threats: prompt injection, data exfiltration attempts, unauthorised tool invocation, behavioural anomalies | ☐ Not started |
| 2 | Integration of agent telemetry into the SIEM / XDR or equivalent, for correlation with broader security data | ☐ Not started |
| 3 | Each design-stage threat from the Control 3.3 threat model has a corresponding deployed detection, or a documented N/A | ☐ Not started |

{{% alert type="caution" title="A numbering inconsistency in the source checklist" %}}
Under item 3 the published checklist reads "Control 4.3 threat model", and
the accepted-documentation list refers to "the same threat model used in
Control 4.3". Both appear to be typographical errors: the threat model is
produced in **Control 3.3**, and the Notes field at the end of this control
confirms it - "the threat model from Control 3.3 is reused as the
detection-mapping baseline for 4.3". This guide follows 3.3. Confirm with
your auditor if the distinction matters to your evidence set.
{{% /alert %}}

### The detection-mapping table

Item 3 is the join between the Maker Path and the Platform Path. Take the
threat model from
[Control 3.3](/docs/controls/3-3-secure-build-practices-guardrails/) and add
one column:

| Threat (from 3.3) | Taxonomy ref | Mitigation (3.3) | Deployed detection (4.3) |
|---|---|---|---|
| Prompt injection | OWASP LLM01 | Input filtering, instruction hierarchy | *SIEM rule / analytic name* |
| Data exfiltration via tools | OWASP LLM02 | Tool allowlist, egress scoping | *SIEM rule / analytic name* |
| Jailbreak | MITRE ATLAS | System-prompt guardrails | *SIEM rule / analytic name* |
| Runaway loops | - | Iteration caps, budget limits | *SIEM rule / analytic name* |

Every row needs a populated final cell, or a documented N/A with rationale.
An empty cell is an open action item.

## Advanced - recorded, not required

Carried forward from v0.1 items 5.4.3 to 5.4.6. Recorded in the audit report
when present; does not affect Pass or No Pass in V1.0.

| # | Advanced item | Status |
|---|---|---|
| A1 | AI-aware incident response playbooks covering agent-specific incident types | ☐ Not started |
| A2 | AI security posture assessment performed on a defined cadence, with documented findings and remediation | ☐ Not started |
| A3 | AI-assisted investigation tooling integrated into SOC workflows | ☐ Not started |
| A4 | Continuous adversarial validation - ongoing red-team or simulation activity against deployed agents | ☐ Not started |

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

## Accepted documentation

- AI threat model with a detection-mapping column - the same threat model used in Control 3.3, with the detection column populated
- SIEM / XDR rule export for AI-specific scenarios
- Detection configuration covering prompt injection, exfiltration, unauthorised tool invocation, and anomalies
- SIEM dashboard screenshot showing agent telemetry alongside broader security data
- Sample correlated alert combining agent and broader signals
- Telemetry / logging architecture diagram showing what is captured per agent interaction
- Sample log excerpt demonstrating per-interaction capture

## Notes

{{% alert type="note" title="Artifact reuse and equivalency" %}}
The detection column joins Maker Path design to Platform Path operations
without a second artifact. The equivalency clause applies - an equivalent
SIEM with comparable AI-specific coverage qualifies.
{{% /alert %}}
