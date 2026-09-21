---
title: "Foundry chat in an Azure landing zone"
linkTitle: "Foundry chat in a landing zone"
description: "The baseline chat architecture deployed into an application landing zone, where a platform team owns networking, IAM and policy."
weight: 20
archShape: "Single agent, platform-governed"
archStatus: "Reference architecture"
archControls: ["1.1", "3.1", "3.2", "4.1"]
archFit: "the customer already runs a platform team and an established landing zone"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-landing-zone"
archSourceTitle: "Baseline Microsoft Foundry Chat Reference Architecture in an Azure Landing Zone"
---

## What it actually builds

The same baseline chat workload, but deployed into an Azure **application
landing zone** where a central platform team owns networking, identity and
policy, and the workload team owns the application. The interesting content is
the separation of duties: which decisions belong to the platform, which stay
with the workload, and where the seam sits.

It also contains a rare thing in a Microsoft architecture page — an explicit
recommendation *against* a common design. Using a central Foundry resource at
business-group level with a project per workload is **not recommended**,
because of resource-organisation and cost-allocation limits. The guidance is
that the workload should own its Foundry resource.

That negative recommendation is genuinely useful in a customer conversation,
because the centralised model is what many platform teams will propose first.

## When to use it

- The customer has an existing landing zone and a real platform-team split, and
  you need to evidence governance, policy inheritance and separation of duties.
- You are working at enterprise scale and Control 4.1 governance questions will
  be answered partly by platform controls the workload inherits.
- You need to explain why the workload owns its Foundry resource rather than
  consuming a central one.

## When *not* to use it

- **The customer has no landing zone.** Citing this introduces an operating
  model they do not have, and you will spend the audit explaining an org chart
  instead of an architecture. Use the
  [baseline](/docs/architectures/baseline-foundry-chat/) instead.
- **It is not a Foundry multi-tenancy guide.** It deliberately declines to
  document the centralised-Foundry topology. Do not cite it to justify that
  design — it argues the opposite.
- **Inherited controls still need evidence.** "The platform team handles it" is
  not an answer under Control 4.1. If a control is inherited, you must still
  show the policy and the review that enforces it.

## What it evidences

| Control | What it carries |
|---|---|
| 1.1 | Deployment topology within a governed platform |
| 3.1 | Centralised identity and access boundary |
| 3.2 | Residency and segmentation via platform-managed networking |
| 4.1 | Governance boundary and policy inheritance |

## Source

[Baseline Microsoft Foundry Chat Reference Architecture in an Azure Landing Zone](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-landing-zone)
— Azure Architecture Center. A validated **reference architecture**.

{{% alert type="note" title="The URL moved" %}}
Previously published as `azure-openai-baseline-landing-zone`. The old URL
redirects. Cite the current one.
{{% /alert %}}
