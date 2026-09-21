---
title: "Secure multitenant RAG inferencing"
linkTitle: "Secure multitenant RAG"
description: "Isolation design for several tenants or business units sharing one inference stack — the closest fit for per-agent data access boundaries."
weight: 60
archShape: "Shared inference, tenant-isolated"
archStatus: "Design guide"
archControls: ["3.1", "3.2"]
archFit: "several tenants or business units share one inference stack"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag"
archSourceTitle: "Design a Secure Multitenant RAG Inferencing Solution"
---

## What it actually builds

Isolation design for a retrieval and inference stack shared across multiple
tenants or business units: how identity flows through retrieval, how documents
stay partitioned, and where the boundary is enforced.

This is the most specific published answer to the Control 3.2 requirement for
**per-agent data access boundaries**. Where other architectures treat data
access as an implementation detail, this one treats it as the design problem.

## When to use it

- One agent platform serves several business units, subsidiaries or customers,
  and each must only reach its own data.
- Control 3.2 is the control you are least confident about, and you need a
  design you can point at rather than a policy you can assert.
- You need to show the boundary is enforced at query time under the caller's
  identity, not filtered after retrieval.

## When *not* to use it

- **If your solution is single-tenant, this is complexity you do not have.**
  Citing isolation machinery you did not build is an easy inconsistency for an
  auditor to find, and it does not map to any evidence you can produce.
- **It does not replace your access-control matrix.** The architecture explains
  the pattern; Control 3.2 asks for your own documented classification and
  boundary decisions for the specific agents you built.
- **It is a design guide, not a deployable topology.**

## What it evidences

| Control | What it carries | What you still owe |
|---|---|---|
| 3.2 | Per-agent and per-tenant data boundary pattern | Your classification taxonomy and the boundary decisions themselves |
| 3.1 | Identity flow through the retrieval path | Your per-agent identity and least-privilege scoping |

{{% alert type="tip" title="This artifact gets read twice" %}}
The classification taxonomy you build alongside this design is read under
Control 3.2 as a *design* artifact and again under Control 4.2 as an
*implemented* one. Write it once, and make sure the implemented version matches
the designed version — divergence between the two is a common finding. See
[the evidence tracker](/docs/evidence-tracker/).
{{% /alert %}}

## Source

[Design a Secure Multitenant RAG Inferencing Solution](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/secure-multitenant-rag)
— Azure Architecture Center **design guide**.
