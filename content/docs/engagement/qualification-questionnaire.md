---
title: "Qualification questionnaire"
linkTitle: "Qualification questionnaire"
description: "Questions that establish early whether an engagement can become audit evidence — and an honest go / no-go rule."
weight: 20
---

Use this at deal-shaping time, not at audit time. Its purpose is to tell you
early whether an engagement can become a Qualifying Frontier Project, so you can
either shape it into one or stop counting on it.

A "no" here does not mean a bad deal. It means the deal is revenue rather than
evidence, and your audit pipeline needs to come from somewhere else.

## Qualifying criteria

These six map one-for-one to the definition in [the glossary](/docs/glossary/).
All six must be met.

| # | Question | Looking for |
|---|---|---|
| a | Will this be live in production, with real users, at least three months before our audit date? | A go-live date, not an intention. Count backwards from the audit. |
| b | What measurable outcome will the agent move, and who owns the baseline? | A named metric with a pre-go-live baseline and an owner who will still be there. |
| c | Will the agent have its own identity with least-privilege access? | A distinct identity. Not a shared service account, not a human's credentials. |
| d | Which governed enterprise data source is scoped to the agent? | A real system of record with an owner and an access decision. |
| e | What operational governance or monitoring artifact will be tied to the agent? | A dashboard, alert rule, review cadence or registry entry that outlives the project. |
| f | Does the agent invoke tools, orchestrate steps, or execute multi-step work? | Genuine tool or multi-step execution. A single-turn chatbot fails outright. |

## Cross-product and platform

| # | Question | Looking for |
|---|---|---|
| g | Which two or more Microsoft product surfaces does the solution span? | Two named surfaces doing real work, not one product plus a mention. |
| h | Is the orchestration Foundry Agent Service or Microsoft Agent Framework? | Control 2.1 names these specifically, and the equivalency clause does not apply to it. |
| i | Will GitHub Copilot be used in the development workflow, and can the customer evidence adoption? | Customer-side adoption evidence, which may come from a separate engagement. |

## Evidence access

The questions people forget, and then cannot answer on audit day.

| # | Question | Why it matters |
|---|---|---|
| j | Will we be permitted to show this customer's environment or artifacts to a Microsoft auditor? | Consent is easy to obtain during delivery and awkward to chase afterwards. |
| k | Can we retain redacted copies of the artifacts after the engagement closes? | Some contracts require deletion. Find out before, not after. |
| l | Who on the customer side can confirm production usage if asked? | A named person with a working email address. |
| m | Does anything here depend on a preview feature? | Preview capability is weak evidence for a workload that must be live. |

{{% alert type="warning" title="Question (j) has ended audits" %}}
An engagement you cannot show is not evidence, no matter how well it was
delivered. Raise access and retention while the relationship is warm and the
statement of work is still being drafted.
{{% /alert %}}

## Go / no-go

**Go** — all six qualifying criteria are achievable on the current plan, two
Microsoft surfaces are named, and evidence access is agreed in writing.

**Go with caveats** — the criteria are achievable but the timeline is tight, or
one control depends on work the customer has not yet committed to. Record which
control is at risk in [the evidence tracker](/docs/evidence-tracker/) and
identify the second engagement that could cover it. Do not let a caveated
engagement be the only source for any control.

**No-go as evidence** — criterion (f) fails, or go-live lands less than three
months before the audit, or evidence access is refused. Deliver the work; do
not plan the audit around it.

{{% alert type="tip" title="Two engagements per control, from the Section 1 and 2 pool" %}}
Sections 3 and 4 must use engagements already presented in Sections 1 and 2, so
qualify for breadth. When choosing between two candidates, prefer the one that
can evidence more controls adequately over the one that evidences fewer
spectacularly.
{{% /alert %}}
