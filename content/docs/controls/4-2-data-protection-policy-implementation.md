---
title: "4.2 Data Protection Policy Implementation for Agents"
linkTitle: "4.2 Data Protection Policy"
description: "Implemented data protection policies covering AI agent interactions - classification, DLP, retention, and eDiscovery."
weight: 42
control: "4.2"
section: "4.0 Secure Agent Platform Administration"
path: "Platform"
---

{{< badge text="Section 4.0" variant="brand" >}} {{< badge text="Platform Path" variant="info" >}} {{< badge text="Mandatory + Advanced" variant="warning" >}}

## The requirement

Partner must demonstrate implementation of data protection policies that
cover AI agent interactions - classification, DLP, retention, and
eDiscovery.

## Mandatory - required to pass

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Sensitive data classification taxonomy covering agent access patterns | ☐ Not started |
| 2 | DLP policy implementation covering agent input and output channels, with enforcement evidence - an alert, block, or incident | ☐ Not started |
| 3 | Retention policy implementation covering agent prompts, responses, and actions | ☐ Not started |
| 4 | eDiscovery or equivalent retrieval readiness for agent interactions - case template, sample query with results, or configuration export | ☐ Not started |

{{% alert type="important" title="Enforcement evidence is the crux of item 2" %}}
A DLP policy that is configured but has never fired proves scope, not
enforcement. The checklist asks for an alert, a block, or an incident. A
**simulated test record** is explicitly accepted - so if the policy has
genuinely never triggered in production, run a controlled test against it and
retain the result.
{{% /alert %}}

### Retention covers three artifact types

| Artifact | Commonly missed because |
|---|---|
| Prompts | Often treated as transient session data rather than retained records |
| Responses | Usually covered, being the visible output |
| Actions | Tool invocations and side effects frequently fall outside the retention scope entirely |

## Advanced - recorded, not required

Carried forward from v0.1 item 5.2.4. Recorded in the audit report when
present; does not affect Pass or No Pass in V1.0.

| # | Advanced item | Status |
|---|---|---|
| A1 | Insider risk and anomalous data behaviour detection covering AI agent interactions | ☐ Not started |

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

## Accepted documentation

- Classification taxonomy document with AI-specific categories - **the same document used in Control 3.2**; cite it here without duplication
- DLP policy export (PDF or JSON) covering agent input and output channels
- Admin-console screenshot showing DLP scope covering agent channels
- Incident log entry, alert screenshot, or simulated test record demonstrating DLP enforcement
- Retention policy export with agent prompt/response scope
- eDiscovery case template configured for agent data, or a sample query and response demonstrating retrieval

## Notes

{{% alert type="note" title="Artifact reuse and equivalency" %}}
The classification design from
[Control 3.2](/docs/controls/3-2-data-boundary-protection-design/) **is** the
design baseline for 4.2's operational policy. The equivalency clause applies.
{{% /alert %}}
