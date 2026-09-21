---
title: "Multi-agent workflow automation with Microsoft Agent Framework"
linkTitle: "Agent Framework workflow automation"
description: "Specialized agents coordinated by a central orchestrator on Container Apps — the best fit when your build used Microsoft Agent Framework."
weight: 40
archShape: "Multi-agent, orchestrator-coordinated"
archStatus: "Solution idea"
archControls: ["1.1", "2.1", "3.3"]
archFit: "your build used Microsoft Agent Framework rather than Foundry Agent Service"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/idea/multiple-agent-workflow-automation"
archSourceTitle: "Build a Multiple-Agent Workflow Automation Solution by using Microsoft Agent Framework"
---

## What it actually builds

Multiple specialised agents coordinated through a central API orchestrator,
built on **Microsoft Agent Framework**, deployed to **Azure Container Apps**,
using Foundry Tools, with **Azure Cosmos DB** persisting tasks and plans. The
delivery path runs from a GitHub repository through automated Docker builds
into Azure Container Registry.

That build chain is the part most people overlook. It gives you a concrete
GitHub-to-runtime story that supports both the Control 2.1 developer-workflow
requirement and the Control 3.3 secure-build-practices requirement, in an area
where partners often have nothing but a screenshot.

## When to use it

- Your engagement used **Microsoft Agent Framework** — the second of the two
  orchestration frameworks the checklist names — rather than Foundry Agent
  Service.
- You need to evidence a real CI/CD path from source control to a running
  agent, not just a deployment assertion.
- The design is genuinely several specialised agents rather than one agent with
  several tools.

## When *not* to use it

- **Microsoft labels it a solution idea**, and its own disclaimer describes it
  as a starting point for visualising major components — explicitly not a
  validated, well-architected design. Presenting it as a production reference
  asserts something the source refuses to assert.
- **It has no security hardening, no identity design and no network
  isolation.** On its own it is close to the opposite of what Controls 3.1 and
  3.2 ask for. Pair it with
  [the baseline](/docs/architectures/baseline-foundry-chat/) or
  [the landing zone](/docs/architectures/foundry-chat-landing-zone/) to carry
  the hardening half of the story.
- **Do not use it to justify a framework you did not use.** Control 2.1 is
  assessed against what you built.

## What it evidences

| Control | What it carries | Caveat |
|---|---|---|
| 1.1 | Multi-agent component layout | Unhardened; not a topology of record |
| 2.1 | Microsoft Agent Framework plus a GitHub build chain | Only if that is genuinely your stack |
| 3.3 | Automated build and registry promotion path | Does not cover guardrails or content filtering |

## Source

[Build a Multiple-Agent Workflow Automation Solution by using Microsoft Agent Framework](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/idea/multiple-agent-workflow-automation)
— Azure Architecture Center, published under **Solution ideas**.
