---
title: "4.1 Identity Governance, Lifecycle & Registry for Agents"
linkTitle: "4.1 Identity Governance & Registry"
description: "Operational identity governance for AI agents - registration, ownership, access reviews, drift detection, lifecycle, and centralised registry visibility."
weight: 41
control: "4.1"
section: "4.0 Secure Agent Platform Administration"
path: "Platform"
---

{{< badge text="Section 4.0" variant="brand" >}} {{< badge text="Platform Path" variant="info" >}} {{< badge text="Mandatory + Advanced" variant="warning" >}}

Control 4 validates the partner's ability to operate the organisational
systems that secure, govern, and monitor AI agents at scale. This section is
assessed against **operational evidence from a deployed customer
environment** - not design documents alone.

## The requirement

Partner must demonstrate operational identity governance for AI agents -
covering registration, ownership, access reviews, conditional access, drift
detection, lifecycle, and centralised registry visibility.

## Mandatory - required to pass

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Identity governance processes for agents: registration, ownership assignment, sponsorship, access reviews, decommissioning | ☐ Not started |
| 2 | Least-privilege controls across agent populations, including automated detection of permission drift | ☐ Not started |
| 3 | Implementation and management of conditional access policies for agent identities, based on defined risk conditions | ☐ Not started |
| 4 | Accountability controls across the full agent identity lifecycle: onboarding, periodic review, decommissioning | ☐ Not started |
| 5 | Centralised agent registry capturing identity, ownership, purpose, platform, and deployment status, including identification of shadow or unregistered agents | ☐ Not started |
| 6 | Governance workflow documentation with execution evidence such as approval tickets or onboarding records | ☐ Not started |

{{% alert type="important" title="Execution evidence, not just process" %}}
Item 6 asks for the workflow **and** proof it ran. A documented governance
process with no approval tickets or onboarding records behind it is a design
artifact, and design artifacts belong to Section 3. This is the distinction
between the Maker Path and the Platform Path.
{{% /alert %}}

### The registry must capture five fields

| Field | Why the auditor asks |
|---|---|
| Identity | Ties the registry row to the identity object in the 3.1 matrix |
| Ownership | Establishes who is accountable |
| Purpose | Distinguishes a sanctioned agent from an orphaned one |
| Platform | Shows coverage across the estate |
| Deployment status | Separates live agents from retired ones |

Item 5 also requires identification of **shadow or unregistered agents** - a
registry that only lists the agents you already know about does not
demonstrate this.

## Advanced - recorded, not required

Carried forward from v0.1 item 5.1.5. Recorded in the audit report when
present; does not affect Pass or No Pass in V1.0.

| # | Advanced item | Status |
|---|---|---|
| A1 | Non-human identity (NHI) governance at scale - automated discovery, classification, and lifecycle management across the agent population | ☐ Not started |

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

## Accepted documentation

- Agent identity & RBAC matrix - **the same matrix used in Control 3.1**; cite it here without duplication
- Agent registry / inventory export (CSV or JSON) listing agents, owners, status, and platform
- Onboarding approval ticket or governance workflow execution log
- Access review record covering at least one agent population
- Decommissioning ticket or retirement log, or a documented N/A with engagement-age justification
- Shadow / unregistered agent detection rule export or design document
- Conditional access policy inventory document with execution log

## Notes

{{% alert type="note" title="Artifact reuse and equivalency" %}}
The identity & RBAC matrix from
[Control 3.1](/docs/controls/3-1-agent-identity-access-design/) **is** the
governance baseline for 4.1 - the design document is read twice, not produced
twice. The equivalency clause applies: equivalent identity-governance
platforms qualify.
{{% /alert %}}

{{% alert type="tip" title="The decommissioning N/A is legitimate" %}}
A young engagement may genuinely have retired no agents yet. The checklist
accepts a documented N/A with engagement-age justification - but it must be
documented, not left blank.
{{% /alert %}}
