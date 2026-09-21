---
title: "Greenfield lakehouse on Microsoft Fabric"
linkTitle: "Fabric lakehouse"
description: "A medallion lakehouse with OneLake and Purview as foundational services — the cleanest evidence for the Fabric data-platform requirement."
weight: 70
archShape: "Lakehouse, medallion + streaming"
archStatus: "Example scenario"
archControls: ["1.1", "3.2", "4.2"]
archFit: "you need to evidence the Fabric data platform and its documented pipelines"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/example-scenario/data/greenfield-lakehouse-fabric"
archSourceTitle: "Greenfield Lakehouse on Microsoft Fabric"
---

## What it actually builds

A Lambda-style lakehouse on Fabric. Azure Data Factory ingests into a
**bronze, silver, gold** medallion batch path through notebooks and dataflows,
with a parallel **eventstream** real-time path alongside it. **OneLake and
Microsoft Purview are foundational services** rather than bolt-ons. It serves
Power BI, the SQL endpoint, Microsoft 365, Power Automate and custom APIs.

Control 1.1 asks for data platform identification with **Fabric integration via
documented pipelines**. The ingestion arrows on this diagram *are* the
documented pipelines, which makes it the cleanest available answer to a
requirement that partners often try to satisfy with a screenshot of a
workspace.

## When to use it

- Control 1.1 requires you to name the data platform and show Fabric
  integration through pipelines you can point at.
- The customer's Fabric estate is new, built for this engagement.
- You want the Purview layer visible in the same diagram, because it supports
  Controls 3.2 and 4.2 at no extra cost to your narrative.

## When *not* to use it

- **It is explicitly greenfield.** If the customer is migrating an existing
  Synapse or Databricks estate, this misrepresents the work. Use
  [Choose a Microsoft Fabric deployment pattern](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/fabric-deployment-patterns)
  to justify the topology instead.
- **It is an analytics architecture, not an agent architecture.** It shows no
  agent grounding and no retrieval path. It cannot, on its own, carry the
  intelligence-layer part of Control 1.1 — you still have to connect the data
  platform to the agent.
- **Serving Microsoft 365 from the gold layer is not automatically your second
  product surface.** If you want it to count toward the Cross-Product test,
  show the agent actually consuming it.

## What it evidences

| Control | What it carries |
|---|---|
| 1.1 | Data platform identification and documented Fabric pipelines |
| 3.2 | OneLake and Purview as the data-protection substrate |
| 4.2 | Purview classification and lifecycle in the same estate |

## Related Fabric pages

| Page | Use it for |
|---|---|
| [Choose a Fabric deployment pattern](https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/fabric-deployment-patterns) | Brownfield estates, and justifying the topology you chose |
| [Enterprise BI with Microsoft Fabric](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/analytics/enterprise-bi-microsoft-fabric) | BI-led engagements — weakest of the three for an agentic narrative |

## Source

[Greenfield Lakehouse on Microsoft Fabric](https://learn.microsoft.com/en-us/azure/architecture/example-scenario/data/greenfield-lakehouse-fabric)
— Azure Architecture Center **example scenario**.
