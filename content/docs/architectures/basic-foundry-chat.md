---
title: "Basic Microsoft Foundry chat"
linkTitle: "Basic Foundry chat"
description: "The non-isolated learning sibling of the baseline — included as a deliberate warning, not a recommendation."
weight: 90
archShape: "Single agent, not isolated"
archStatus: "Reference architecture (pre-production)"
archControls: []
archFit: "you are explaining the starting point of a hardening story — never as evidence"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/basic-microsoft-foundry-chat"
archSourceTitle: "Basic Microsoft Foundry Chat Reference Architecture"
---

{{% alert type="caution" title="Do not submit this as audit evidence" %}}
This page is in the matrix so that nobody cites it by accident. It is the
stripped-down, non-network-isolated sibling of
[the baseline](/docs/architectures/baseline-foundry-chat/), and Microsoft
publishes it for learning and pre-production experimentation.
{{% /alert %}}

## What it actually builds

The same conceptual chat workload as the baseline, with the network isolation
and zone redundancy removed. It exists to let people understand the moving
parts before the security and reliability machinery is added.

## When to use it

- Only as the **first frame of a maturity narrative**: "we started here, then
  hardened to the baseline before go-live." Told that way it is genuinely
  useful, because it shows the hardening was a deliberate decision rather than
  a default.

## When *not* to use it

- **As your target architecture.** It lacks network isolation and zone
  redundancy. Citing it actively undermines a claim that the workload is
  production-grade and has been live for months, and it is a likely finding.
- **Anywhere in an evidence pack without the word "previously" next to it.**
  The audit assesses what is running now.

## What it evidences

Nothing directly. It is contextual only, and `archControls` is deliberately
empty — an architecture that evidences no control should say so rather than
claim a weak association.

## Source

[Basic Microsoft Foundry Chat Reference Architecture](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/basic-microsoft-foundry-chat)
— Azure Architecture Center.
