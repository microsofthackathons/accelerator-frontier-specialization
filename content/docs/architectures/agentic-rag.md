---
title: "Agentic RAG on Azure"
linkTitle: "Agentic RAG"
description: "Retrieval where the agent plans and reformulates its own queries, plus the underlying RAG design and evaluation guide."
weight: 50
archShape: "Retrieval, agent-planned"
archStatus: "Design guide"
archControls: ["1.1"]
archFit: "the agent reasons about what to retrieve instead of running a fixed retrieve-then-generate chain"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-agentic"
archSourceTitle: "Develop an Agentic RAG Solution on Azure"
---

## What it actually builds

Two related guides. **Agentic RAG** covers the case where the agent itself
plans, decomposes and reformulates queries rather than executing a fixed
retrieve-then-generate chain. The broader
[RAG solution design and evaluation guide](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
sits underneath it and covers the request flow and the data-pipeline flow,
chunking, enrichment, embedding-model choice, index configuration, and
**vector, full-text and hybrid** search. It names Microsoft Agent Framework,
Semantic Kernel, Azure AI Agent service and LangChain as orchestrator options.

Together they are the natural home for the Control 1.1 requirement to name your
retrieval approach and vector search, and — more importantly — to show that the
retrieval design was *evaluated* rather than guessed.

## When to use it

- Control 1.1 asks you to identify RAG and vector search, and you want to show
  a rigorous design rather than a default configuration.
- Your agent genuinely plans its own retrieval — multi-hop questions, query
  decomposition, iterative refinement.
- You have evaluation results. The design guide's real value is the evaluation
  chapter, and evaluation results are the kind of evidence auditors rarely see.

## When *not* to use it

- **Agentic RAG costs latency and money per query.** If your production
  workload runs classic single-shot RAG, citing the agentic guide misrepresents
  the build, and the demo will not match.
- **The design guide is an entry point to a series.** On its own it is thin —
  roughly a page. Cite the specific article that matches your decision.
- **It is Azure AI Search–centric.** If your intelligence layer is Foundry IQ
  or Fabric IQ, this describes a lower-level do-it-yourself alternative and may
  actively contradict your stated design. See
  [references](/docs/references/) for the IQ documentation.
- **It is not a hosting or topology artifact.** It will not satisfy the
  deployment half of Control 1.1.

## What it evidences

| Control | What it carries |
|---|---|
| 1.1 | Retrieval approach, vector or hybrid search, grounding design |

## Source

- [Develop an Agentic RAG Solution on Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-agentic)
- [Design and Develop a RAG Solution on Azure](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)

Both are **design guides** in the Azure Architecture Center.
