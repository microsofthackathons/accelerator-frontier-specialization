---
title: "Building qualifying engagements"
linkTitle: "Engagement"
description: "How to shape, qualify and run customer engagements that produce audit evidence as a by-product rather than as an afterthought."
weight: 80
---

The audit does not assess your practice. It assesses a small number of customer
engagements, against eight controls, on one day. Almost every failure traced
back through this guide has the same root cause: the engagements were delivered
well and documented for the customer, not for the audit, and the evidence had to
be reconstructed months later from memory and screenshots.

The fix is unglamorous. Decide, before the engagement starts, which controls it
will evidence, and make the artifacts that prove them part of the delivery.

## The two numbers that shape your pipeline

| Rule | Consequence |
|---|---|
| At least **two** distinct customer engagements per control | A single flagship customer cannot carry the audit, however impressive it is |
| Sections 3 and 4 must draw on engagements **already presented** in Sections 1 and 2 | You cannot introduce a fresh customer late to patch a weak control |

That second rule is the one that quietly decides outcomes. The customers you
name early are the pool you are stuck with, so choose them for the *breadth* of
what they can evidence, not just the strength of the headline story. An
engagement that covers six controls adequately is worth more than one that
covers two brilliantly.

{{% alert type="important" title="Every engagement must be a Qualifying Frontier Project" %}}
All six criteria, not a majority. The three-month production requirement and
criterion (f) — tool invocation, orchestration or multi-step execution beyond
single-turn conversation — are the two that disqualify most candidates. See
[the glossary](/docs/glossary/) for the full definition.

There is exactly one stated exception: an additional engagement may supply
customer-side GitHub Copilot adoption evidence under Control 2.1.
{{% /alert %}}

## Work backwards from the evidence

{{< cards >}}
{{< card title="Offering one-pager" href="docs/engagement/offering-one-pager/" icon="document" >}}
Shape the offering so each control is a delivery outcome, not paperwork.
{{< /card >}}
{{< card title="Qualification questionnaire" href="docs/engagement/qualification-questionnaire/" icon="filter" >}}
Decide early whether a deal can become a Qualifying Frontier Project.
{{< /card >}}
{{< card title="Discovery workshop" href="docs/engagement/discovery-workshop/" icon="person" >}}
Produce the design artifacts while the customer is in the room.
{{< /card >}}
{{< /cards >}}

1. **Shape the offering** so that the controls are delivery outcomes, not
   paperwork. If your standard delivery already produces an identity matrix and
   a threat model, Controls 3.1 and 3.3 stop being an audit task.
2. **Qualify hard, early.** A deal that cannot become a Qualifying Frontier
   Project is still a fine deal — it is just not audit evidence, and knowing
   that on day one changes how you resource it.
3. **Run discovery** so the artifacts the audit wants are produced while the
   customer is in the room and motivated to review them.

## The three artifacts that pay for themselves twice

Three artifacts are assessed under a design control in Section 3 and again as an
implemented control in Section 4. Build each once, keep the design and the
implementation in step, and you have covered six of the eight controls.

| Artifact | Read as design | Read as implementation |
|---|---|---|
| Identity and RBAC matrix | [Control 3.1](/docs/controls/3-1-agent-identity-access-design/) | [Control 4.1](/docs/controls/4-1-identity-governance-lifecycle-registry/) |
| Data classification taxonomy | [Control 3.2](/docs/controls/3-2-data-boundary-protection-design/) | [Control 4.2](/docs/controls/4-2-data-protection-policy-implementation/) |
| AI threat model | [Control 3.3](/docs/controls/3-3-secure-build-practices-guardrails/) | [Control 4.3](/docs/controls/4-3-threat-detection-security-operations/) |

The failure mode is divergence: a design document describing what was intended
and a production system doing something else. Auditors look for exactly this,
because it is where the gap between an architecture deck and a running system
shows up.

{{% alert type="tip" title="Record the evidence while it is cheap" %}}
Screenshots, exports and access reviews are trivial to capture during delivery
and expensive to reconstruct afterwards — sometimes impossible, once staff have
moved on or a tenant has been reconfigured. Log every artifact in
[the evidence tracker](/docs/evidence-tracker/) as it is produced.
{{% /alert %}}
