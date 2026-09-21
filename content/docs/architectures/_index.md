---
title: "Reference architectures"
linkTitle: "Architectures"
description: "Microsoft reference architectures mapped to the Frontier controls, with explicit guidance on when each one is the wrong choice."
weight: 60
---

The audit does not ask you to invent an architecture. It asks you to show a
solution architecture that covers hosting, execution and deployment topology,
and to name the orchestration patterns you used. Anchoring your design on a
published Microsoft architecture makes that conversation shorter, because the
auditor can read the pattern independently of your slides.

This section is a decision aid, not a catalogue. Each page states what the
architecture actually builds, and — more usefully — **when it is the wrong
choice**. An architecture cited in the wrong situation is worse than no
citation at all: it invites the auditor to ask why your build does not match
the pattern you claim to have followed.

{{% alert type="important" title="Cite the architecture you built, not the one you admire" %}}
Every page below ends up in an evidence pack only if your engagement genuinely
looks like it. Auditors compare the reference you cite against the topology you
demonstrate. A mismatch is a finding, and it is an avoidable one.
{{% /alert %}}

## Choose by the question you are answering

| Your question | Start here |
|---|---|
| What does a production-grade agent deployment look like? | [Baseline Foundry chat](/docs/architectures/baseline-foundry-chat/) |
| The customer already has a platform team and a landing zone | [Foundry chat in a landing zone](/docs/architectures/foundry-chat-landing-zone/) |
| How do I name my orchestration patterns for Control 2.1? | [Agent orchestration patterns](/docs/architectures/agent-orchestration-patterns/) |
| We built on Microsoft Agent Framework, not Foundry Agent Service | [Multi-agent workflow automation](/docs/architectures/agent-framework-workflow-automation/) |
| How do I evidence retrieval, grounding and vector search? | [Agentic RAG](/docs/architectures/agentic-rag/) |
| Several tenants or business units share one inference stack | [Secure multitenant RAG](/docs/architectures/secure-multitenant-rag/) |
| Where does the Fabric data platform requirement get satisfied? | [Fabric lakehouse](/docs/architectures/fabric-lakehouse/) |
| We provision agents dynamically, at volume | [Dynamic agents at scale](/docs/architectures/dynamic-agents-at-scale/) |
| We only have the non-isolated build | [Basic Foundry chat](/docs/architectures/basic-foundry-chat/) — read the warning |

## The matrix

The table below is generated from each page's front matter, so it cannot drift
out of step with the pages themselves.

{{< architecture-matrix >}}

## Read the maturity label before you cite anything

Microsoft publishes three quite different kinds of page in the Architecture
Center, and they carry very different weight in an audit.

| Label | What it means | Audit weight |
|---|---|---|
| Reference architecture | A validated, well-architected design with topology, networking and SKUs | Strong. Cite as your solution architecture. |
| Solution idea | Microsoft's own disclaimer: a starting point to visualise major components | Weak. Not hardened, no identity or network design. Never present it as a production blueprint. |
| Design guide | Conceptual guidance and pattern vocabulary, no resource topology | Useful for naming patterns. Not a solution architecture. |

{{% alert type="warning" title="Two traps that cost real audit points" %}}
**A design guide is not an architecture.** The orchestration-patterns page is
the best source for naming your patterns, but it has no topology. Submitting it
as your solution architecture will not satisfy Control 1.1.

**A solution idea is not validated.** Microsoft labels these explicitly. If you
cite one as a production reference, you are asserting something Microsoft's own
page declines to assert.
{{% /alert %}}

## Two cross-cutting cautions

**The Cross-Product test is not satisfied by an Azure-only diagram.** Control
1.1 requires the solution to span at least two Microsoft product surfaces. Most
of the architectures here are Azure-only. They evidence the *depth* of your
build; they do not by themselves evidence its *breadth*. Pair them with the
Microsoft 365, Fabric or GitHub surface your engagement actually used.

**Preview components are an audit risk for a workload that must be live.** A
Qualifying Frontier Project has to have been in production for a meaningful
period. Several of the most attractive capabilities in this space — parts of
the agentic retrieval stack, the Fabric ontology item, agent runtime protection
— are preview at the time of writing. Verify the GA status of every component
you lean on, and do not retro-claim a capability that post-dates the build.

## Adding another architecture

This section is designed to grow. The matrix, the cross-links and the control
mapping all derive from front matter, so adding a page is the only step.

1. Scaffold the page:

   ```bash
   hugo new content docs/architectures/my-architecture.md --kind architecture
   ```

2. Fill in the `arch*` front-matter fields. `archStatus` must be **Microsoft's
   own label** for the source page — do not upgrade a solution idea into a
   reference architecture.
3. Write the **When *not* to use it** section first. If you cannot articulate a
   real reason to avoid it, you do not yet understand the architecture well
   enough to recommend it, and the page will read as marketing.
4. Set `weight` to position it in the matrix, and remove `draft: true`.
5. Build and run the checks. The matrix picks the page up automatically.

{{% alert type="note" title="House rule on links" %}}
In Markdown links, start internal paths with a slash (`/docs/controls/`). In
shortcode `href` parameters, omit it (`docs/controls/`) — Hugo's `relURL` drops
the project sub-path from shortcode hrefs that begin with a slash, and the link
check will fail the build for it.
{{% /alert %}}

{{< cards >}}
{{< card title="Back to the controls" href="docs/controls/" icon="list" >}}
The eight controls these architectures help you evidence.
{{< /card >}}
{{< card title="Standards and product references" href="docs/references/" icon="book" >}}
Verified MCSB, OWASP, ATLAS and product documentation, mapped by control.
{{< /card >}}
{{< /cards >}}
