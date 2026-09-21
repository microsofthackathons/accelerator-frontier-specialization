---
title: "Baseline Microsoft Foundry chat"
linkTitle: "Baseline Foundry chat"
description: "The network-isolated, zone-redundant production chat architecture — the strongest single artifact for the Control 1.1 topology requirement."
weight: 10
archShape: "Single agent, network-isolated"
archStatus: "Reference architecture"
archControls: ["1.1", "2.1", "3.1"]
archFit: "you need a production topology with private networking and zone redundancy"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat"
archSourceTitle: "Baseline Microsoft Foundry Chat Reference Architecture"
---

## What it actually builds

A network-secured, zone-redundant enterprise chat workload on Microsoft
Foundry, Foundry Agent Service and Azure App Service. The agent is a **prompt
agent** persisted in Foundry Agent Service — defined declaratively by its
instructions, model selection and connected tools — and the architecture also
accommodates **hosted agents**. App Service reaches the agent over a **private
endpoint**, so neither the Foundry portal nor the agents themselves are
reachable from the public internet.

That private-endpoint decision is the part worth demonstrating live. It is
concrete, it is visible in the portal, and it answers the hosting and execution
half of Control 1.1 without a slide.

## When to use it

- Your Qualifying Frontier Project is a production chat or agent workload that
  needs private networking, zone redundancy and a documented topology.
- You want a single artifact that carries the Control 1.1 **"solution
  architecture including hosting, execution and deployment topology"**
  requirement. This is the strongest one available.
- The customer is Azure-centric and the agent is the product, not a feature
  bolted onto an existing app.

## When *not* to use it

- **It is not a complete end-to-end blueprint.** It explicitly defers the web
  tier to the separate baseline App Service architecture. If you present it as
  your whole design, the missing tier is the first thing an auditor will probe.
- **It is single-agent-centric.** Do not cite it as evidence of multi-agent or
  agent-to-agent orchestration. If your build is genuinely multi-agent, pair it
  with [agent orchestration patterns](/docs/architectures/agent-orchestration-patterns/).
- **It is Azure-only.** It does nothing for the Cross-Product two-surface test
  in Control 1.1. You still have to name the second Microsoft surface.
- **It is overkill for a pilot.** The networking and redundancy carry real cost
  and complexity. A non-production demo built this way is hard to justify to
  the customer and does not become more convincing to the auditor.

## What it evidences

| Control | What it carries | What it does not carry |
|---|---|---|
| 1.1 | Hosting, execution and deployment topology | Cross-product breadth; multi-agent orchestration |
| 2.1 | Foundry Agent Service as the named orchestration framework | Your model-selection rationale — that is your own document |
| 3.1 | Private endpoint and identity boundary design | Per-agent identity scoping; that is your RBAC matrix |

## Source

[Baseline Microsoft Foundry Chat Reference Architecture](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat)
— Azure Architecture Center. A validated **reference architecture**, the
strongest maturity label in the Architecture Center.

{{% alert type="note" title="The URL moved" %}}
This page was previously published as `baseline-azure-ai-foundry-chat`. The old
URL still resolves but is a redirect, because **Azure AI Foundry is now
Microsoft Foundry**. Cite the current URL — a stale link in an evidence pack is
a small thing that invites a larger question about how current the build is.
{{% /alert %}}
