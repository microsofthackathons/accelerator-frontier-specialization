---
title: "3.1 Agent Identity & Access Design"
linkTitle: "3.1 Agent Identity & Access"
description: "Design identity architecture in which each agent has a distinct identity, least-privilege scope, conditional access, and non-shared authentication."
weight: 31
control: "3.1"
section: "3.0 Secure Agent Development"
path: "Maker"
---

{{< badge text="Section 3.0" variant="brand" >}} {{< badge text="Maker Path" variant="info" >}} {{< badge text="Mandatory" variant="warning" >}}

Control 3 validates the partner's ability to design and build secure AI
agents. This control is assessed against **partner-authored design
artifacts**.

## The requirement

Partner must demonstrate a design identity architecture for AI agents in
which each agent operates with a distinct identity, least-privilege scope,
conditional access, and non-shared agent-to-agent / agent-to-service
authentication.

## What you must demonstrate

| # | Must-demonstrate item | Status |
|---|---|---|
| 1 | Agent identity model distinguishing on-behalf-of user-delegated and autonomous agents, with documented identity objects, permission scope, and lifecycle governance for each agent | ☐ Not started |
| 2 | Least-privilege design with documented operational or technical justification for any elevated privileges | ☐ Not started |
| 3 | Risk-based conditional access design appropriate to the agent identity type (see the table below) | ☐ Not started |
| 4 | Agent-to-agent and agent-to-service authentication design without shared credentials or embedded secrets | ☐ Not started |
| 5 | Threat model identifying high-privilege operations and documented mitigations | ☐ Not started |
| 6 | Identity assignments traceable to specific agents, with one identity object defined per named agent in the design | ☐ Not started |

### Conditional access design by identity type

Item 3 asks for controls appropriate to the identity type. The two types
require different designs:

| Identity type | Required conditional access design |
|---|---|
| On-behalf-of agents | User Conditional Access controls, including block or step-up authentication where applicable |
| Autonomous agents | Service-principal risk or location-based blocking, access reviews for managed identities, and credential or federation controls |

{{% alert type="important" title="One identity object per named agent" %}}
Item 6 is a structural requirement, not a recommendation. A design in which
several agents share a service principal fails this control regardless of how
well the rest of the architecture is documented.
{{% /alert %}}

## Customer count and timeframe

| Parameter | Requirement |
|---|---|
| Minimum engagements | Two (2) customer engagements |
| Completed within | The last twelve (12) months |
| Live in production for | At least three (3) months |
| Customer consistency | Engagements **must** be drawn from those already presented in Section 1 and/or Section 2 |
| Adding more engagements | Only where a single engagement does not satisfy every must-demonstrate item, and the addition must still comply with customer consistency |

{{% alert type="caution" title="Customer consistency applies from here on" %}}
Customer engagements introduced solely to satisfy security controls are not
permitted. Security evidence must show how solutions you already presented in
Sections 1 and 2 were implemented with appropriate security design. See
[Scoring considerations](/docs/scoring/).
{{% /alert %}}

## Accepted documentation

- Identity architecture documentation showing agent identities and delegation patterns
- Permission / RBAC matrix listing each agent with identity object, scope, and rationale
- Conditional access policy export or design document showing controls appropriate to the identity types in scope - including, as applicable, user block or step-up conditions, service-principal risk or location-based blocking, access-review configuration for managed identities, and credential or federation controls for autonomous agents
- Authentication flow diagram covering agent-to-agent and agent-to-service paths
- Threat model excerpt identifying high-privilege operations and mitigations
- Privilege-review record or access-review export

## Notes

{{% alert type="note" title="Equivalency clause applies" %}}
Equivalent identity patterns qualify - Entra Agent ID, managed identity,
workload identity, or equivalent on approved alternative platforms with
comparable rigour. The auditor evaluates the capability outcome, not the
product name.
{{% /alert %}}

## Carries forward to 4.1

The **agent identity & RBAC matrix** you produce for item 2 of this control
is the governance baseline for
[Control 4.1](/docs/controls/4-1-identity-governance-lifecycle-registry/).
The checklist states it plainly: the design document is read twice, not
produced twice. Build the matrix so it can carry operational columns -
owner, approval ticket, last access review, decommission date - later.
