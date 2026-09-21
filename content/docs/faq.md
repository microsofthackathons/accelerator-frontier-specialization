---
title: "FAQ"
description: "Frequently asked questions about the Frontier Partner Specialization audit."
weight: 100
---

## How long does the audit take?

The audit is **8 hours**, conducted remotely by an independent third-party
audit company. If you move into a Gap Review, the Gap Review Meeting may last
no longer than **1 hour**.

## What does it cost?

**$4,000 USD** for the audit, with the Gap Review Meeting included. Pricing
is for planning purposes only - final pricing, taxes, and any additional fees
are confirmed during scheduling. Payment must be settled in full before the
audit begins, or the audit is cancelled.

## How many customer engagements do we need?

The floor is **two (2) per control**. The count expands only when a named
engagement cannot satisfy every must-demonstrate item, in which case an
additional engagement supplies only the missing capability - the auditor does
not re-walk the whole control against it.

See [Scoring considerations](/docs/scoring/).

## Can we use different customers for different controls?

For Sections 1 and 2, yes - engagements may vary to show capability breadth.

For **Sections 3 and 4, no**. Security controls must use engagements already
presented in Section 1 and/or Section 2. Engagements introduced solely to
satisfy security controls are not permitted.

## What makes an engagement qualify?

It must be a [Qualifying Frontier Project](/docs/glossary/): live in
production at least three months at the time of audit with active
operational usage, a measurable outcome attributable to the agent, a uniquely
assigned agent identity with least-privilege access, a governed enterprise
data source scoped to the agent, an operational governance or monitoring
artifact, and tool invocation or multi-step execution beyond single-turn
conversation.

## Does a chatbot count?

Not on its own. Criterion (f) requires tool invocation, orchestration, or
multi-step agent execution **beyond single-turn conversational interaction**.

## Do we have to expose production systems to the auditor?

No. Partners are not expected to expose production environments, proprietary
detection logic, or customer-identifiable data. Evidence may be redacted, and
capability can be demonstrated using sanitised, non-production, or controlled
environments.

## What happens if we fail a control?

Failure on any **mandatory** item generates an Open Action Item. You receive
a Gap Report within 5 business days, acknowledge it within 2 business days,
and hold a Gap Review Meeting within 15 calendar days to present evidence
addressing all open items.

If all items are resolved, a Final Report is issued. If not, you are deemed
to have failed and must begin the application process again.

See [Audit process](/docs/audit-process/).

## Do the Advanced items affect whether we pass?

No. Advanced items are recorded in the audit report but do not contribute to
Pass / No Pass in V1.0. The checklist notes the working group may revisit
this in a future revision.

## Can we use a non-Microsoft platform?

For Sections 3 and 4, the [equivalency clause](/docs/scoring/) applies - the
auditor evaluates the capability outcome, and equivalent platforms with
comparable rigour qualify.

For **Section 2, no**. Control 2.1 validates Microsoft Foundry and GitHub
Copilot specifically, and the checklist states alternative platforms do not
satisfy it.

## Is internal GitHub Copilot adoption enough?

No. Control 2.1 requires **customer-side** evidence of Copilot procurement,
implementation, or SDLC integration resulting from your engagement. It also
requires system-generated activity evidence on the partner side - license
assignment, IDE configuration, and self-authored documentation demonstrate
enablement or claimed use only.

## Which checklist version will we be audited against?

The version live on your **audit date**, not your application date. The
checklist is updated periodically, for example in July and January.

## How long does the specialization last?

The published checklist is inconsistent on this point - one section states
one (1) calendar year for the specialization status, another states a Pass
satisfies the audit requirement for two (2) years. See
[Prerequisites & applying](/docs/requirements/) and confirm with your Partner
Development Manager.

## Can our subsidiaries use the badge?

Only the organisation determined by the Partner Center PGA ID that passed,
and associated locations determined by PLA ID that meet all requirements.
Subsidiaries or affiliates with a **separate** PGA ID may not advertise the
status or display the label.

## Can we get an NDA with the audit company?

All third-party auditors are already under NDA with Microsoft. If you want an
NDA directly between the audit company and your organisation, provide it
during scheduling and the audit company countersigns and returns it.

## Where do we track outstanding evidence?

Use the [Evidence tracker](/docs/evidence-tracker/) as the single source of
truth for control status, shared artifacts, and time-sensitive evidence.
