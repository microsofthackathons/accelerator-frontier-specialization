---
title: "AI agent orchestration patterns"
linkTitle: "Agent orchestration patterns"
description: "The named multi-agent patterns — sequential, concurrent, group chat, handoff, magentic — and the loop-limit guidance that doubles as Control 3.3 evidence."
weight: 30
archShape: "Pattern vocabulary, multi-agent"
archStatus: "Design guide"
archControls: ["1.1", "2.1", "3.3"]
archFit: "you need to name your orchestration patterns in the auditor's own vocabulary"
archSource: "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns"
archSourceTitle: "AI Agent Orchestration Patterns"
---

## What it actually builds

Nothing — and that is the point to be clear about. This is a **design guide**
that gives you the vocabulary: **sequential, concurrent, group chat, handoff**
and **magentic** orchestration. It opens with a complexity ladder — direct
model call, then single agent with tools, then multi-agent orchestration — and
is unusually candid that each rung adds coordination overhead, latency and new
failure modes.

It also instructs teams to **set iteration limits to guard against infinite
tool-call loops**. That single sentence is the most under-used link in this
whole section, because Control 3.3 names runaway loops as a threat you must
have modelled, and this gives you a Microsoft-published mitigation to cite
rather than an assertion of your own.

## When to use it

- You need to name your orchestration patterns in Controls 1.1 and 2.1 using
  terms the auditor already recognises.
- Your design genuinely involves more than one agent, and you want to show the
  pattern was chosen rather than arrived at.
- You are writing the **runaway loops** row of your Control 3.3 threat model
  and want the mitigation anchored to Microsoft guidance.

## When *not* to use it

- **It is not a solution architecture.** No topology, no networking, no SKUs.
  Submitting it against the Control 1.1 hosting and deployment requirement will
  not satisfy it. Pair it with
  [the baseline](/docs/architectures/baseline-foundry-chat/).
- **Do not cite it if you built a single agent with tools.** The page is candid
  that multi-agent designs cost you latency and reliability. Citing it over a
  single-agent build either invites the question "why did you over-engineer
  this?" or exposes that the multi-agent claim is aspirational. The complexity
  ladder is there precisely so that *not* going multi-agent is a defensible
  answer — use it that way.

## What it evidences

| Control | What it carries |
|---|---|
| 1.1 | Named orchestration patterns, tool routing, agent-to-agent |
| 2.1 | The orchestration framework decision and its rationale |
| 3.3 | Runaway-loop mitigation via documented iteration limits |

## Source

[AI Agent Orchestration Patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)
— Azure Architecture Center. A **design guide**, not a validated architecture.
Represent it as such.
