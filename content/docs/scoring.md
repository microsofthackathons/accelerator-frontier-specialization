---
title: "Scoring Considerations"
description: "How the audit is scored - mandatory versus advanced items, the equivalency clause, customer consistency, and the customer count."
weight: 45
---

Four scoring rules shape which engagements you present and how much evidence
you need. Getting these wrong is a common cause of avoidable open action
items.

## Mandatory versus Advanced

| Item type | Effect on outcome |
|---|---|
| **Mandatory** | Core capabilities every Frontier partner must demonstrate. Failure on any mandatory item generates an Open Action Item and, if unresolved at Gap Review, a **No Pass** result. |
| **Advanced** | Differentiators for partners operating in scaled, autonomous, or multi-platform agent environments. Recorded in the audit report; **do not** contribute to Pass / No Pass in V1.0. |

All must-demonstrate items in the checklist are **mandatory unless explicitly
marked Advanced**.

The advanced criteria carried forward from v0.1 are noted in the relevant
control's Notes field rather than as separate must-demonstrate items:

| Advanced criterion | Appears under |
|---|---|
| Adversarial red teaming | [3.3](/docs/controls/3-3-secure-build-practices-guardrails/) |
| Recursive / multi-agent safety | [3.3](/docs/controls/3-3-secure-build-practices-guardrails/) |
| Non-human identity at scale | [4.1](/docs/controls/4-1-identity-governance-lifecycle-registry/) |
| Insider risk anomaly detection | [4.2](/docs/controls/4-2-data-protection-policy-implementation/) |
| AI-aware IR playbooks | [4.3](/docs/controls/4-3-threat-detection-security-operations/) |
| AI security posture assessment | [4.3](/docs/controls/4-3-threat-detection-security-operations/) |
| AI-assisted investigation | [4.3](/docs/controls/4-3-threat-detection-security-operations/) |
| Continuous adversarial validation | [4.3](/docs/controls/4-3-threat-detection-security-operations/) |

{{% alert type="note" title="Advanced status may not be permanent" %}}
The checklist states the working group may revisit whether advanced items
contribute to the outcome in a future revision. Since you are audited against
the version live on your audit date, treat advanced capability as worth
building rather than worth skipping.
{{% /alert %}}

## Equivalency clause

**Applies to Sections 3 and 4 only.**

Capability outcome over product name. Each control names current Microsoft
technology examples to anchor the auditor, but the auditor evaluates the
partner's capability outcome, not the specific product.

{{% alert type="caution" title="Sections 1 and 2 are not covered" %}}
The equivalency clause does not extend to Sections 1 and 2.
[Control 2.1](/docs/controls/2-1-foundry-orchestration-copilot/) in
particular validates Microsoft Foundry and GitHub Copilot specifically -
alternative platforms do not satisfy it.
{{% /alert %}}

## Customer consistency across controls

Customer engagements may vary across controls, so that partners can
demonstrate capability breadth across solution areas. For **Sections 3 and
4**, however, three rules apply:

1. Customer engagements used to satisfy security controls must be selected
   from the set already presented in non-security sections (Section 1 and/or
   Section 2).
2. Customer engagements introduced **solely** to satisfy security controls
   are not permitted.
3. Security evidence must demonstrate how previously presented customer
   solutions were implemented with appropriate security design, controls, and
   operational safeguards.

This ensures security validation is performed against real, end-to-end
customer implementations rather than isolated or standalone evidence.

{{% alert type="important" title="Plan engagement selection before you apply" %}}
This rule works backwards through your evidence set. The engagements you
choose for Sections 1 and 2 become the *only* pool available for Sections 3
and 4. An engagement with an excellent security story is unusable in Section
3 unless it also appears in Section 1 or 2.
{{% /alert %}}

## Customer count under this revision

| Rule | Detail |
|---|---|
| Customer floor | Two (2) engagements per control |
| When the count expands | Only when the named engagement cannot satisfy every must-demonstrate item |
| What the extra engagement covers | Only the specific gap - the auditor does **not** re-walk the entire control against the additional engagement |
| Constraint for Sections 3 and 4 | Additional engagements must also comply with customer consistency |
| Qualifying bar | Each engagement must be a [Qualifying Frontier Project](/docs/glossary/) |

The one exception to the Qualifying Frontier Project bar is an additional
engagement introduced solely to provide customer-side GitHub Copilot adoption
evidence under [Control 2.1](/docs/controls/2-1-foundry-orchestration-copilot/).

## Practical consequence

The efficient evidence set is a small number of strong engagements that
appear in Sections 1 and 2 and then carry through Sections 3 and 4 - not a
large catalogue of engagements each covering one control. Two engagements
that satisfy every item across all eight controls is a complete submission.
