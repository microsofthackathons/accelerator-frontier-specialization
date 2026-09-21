---
title: "Standards and product references"
linkTitle: "References"
description: "Verified Microsoft and industry references mapped to the eight controls, with the naming changes and product gaps that affect your evidence."
weight: 70
---

Every link on this page was fetched and confirmed live while this guide was
written. Where a URL has moved, the current one is given and the redirect is
noted — a stale link in an evidence pack is a small thing that invites a larger
question about how current your build is.

{{% alert type="warning" title="Three naming findings that affect your evidence" %}}
**Azure AI Foundry is now Microsoft Foundry.** The documentation root moved
from `/azure/ai-foundry/` to `/azure/foundry/`, and a separate
`/azure/foundry-classic/` tree exists for the legacy portal. Check which tree a
partner's citation came from.

**The intelligence layer has four pillars, not three.** Foundry IQ, Fabric IQ
and Work IQ are all real and documented, under an umbrella brand called
**Microsoft IQ** — which also includes **Web IQ**.

**"Secure Future Initiative for AI (S4AI)" could not be verified.** The Secure
Future Initiative exists as a Microsoft security programme, but S4AI does not
appear to be a documented Microsoft framework. Anchor your control taxonomy on
**MCSB v2 AI-1 to AI-7** instead, which is real, current, and maps to these
controls almost line for line.
{{% /alert %}}

## MCSB v2 AI security — the anchor to use

The checklist's reference to MCSB AI-1 to AI-7 is accurate. The live page is
**MCSB v2**, organised into three pillars — AI platform security, AI
application security, and monitor and respond — and it cites MITRE ATLAS and
the OWASP Top 10 for LLMs as highly relevant, with per-control technique IDs.
That chain is what makes it defensible as the taxonomy behind Control 3.3.

| MCSB v2 | Control name | Maps to |
|---|---|---|
| AI-1 | Ensure use of approved models | 2.1, 4.1 |
| AI-2 | Implement multi-layered content filtering | 3.3 |
| AI-3 | Adopt safety meta-prompts | 3.3 |
| AI-4 | Apply least privilege for agent functions | 3.1 |
| AI-5 | Ensure human-in-the-loop | 3.3 |
| AI-6 | Establish monitoring and detection | 4.3 |
| AI-7 | Perform continuous AI red teaming | 3.3, 4.3 |

[Microsoft cloud security benchmark v2 — Artificial Intelligence Security](https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-artificial-intelligence-security)

{{% alert type="note" title="Version numbering matters" %}}
These IDs are **v2**. If partner evidence cites MCSB v1 numbering the controls
will not line up, and the mismatch looks like a gap when it is only a version
difference. State the version in your evidence.
{{% /alert %}}

## Standards and taxonomies

| Resource | Link | Use it for |
|---|---|---|
| OWASP Top 10 for LLM Applications 2025 | [genai.owasp.org](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) | 3.3 threat taxonomy |
| OWASP GenAI risk index | [genai.owasp.org/llm-top-10](https://genai.owasp.org/llm-top-10/) | Per-risk detail |
| MITRE ATLAS | [atlas.mitre.org](https://atlas.mitre.org/) | Adversarial technique IDs |
| Microsoft cloud security benchmark | [Learn](https://learn.microsoft.com/en-us/security/benchmark/azure/) | Benchmark hub |
| Azure security baseline for Microsoft Foundry | [Learn](https://learn.microsoft.com/en-us/security/benchmark/azure/baselines/azure-ai-foundry-security-baseline) | Service-level hardening |
| Secure Future Initiative | [Trust Center](https://www.microsoft.com/en-us/trust-center/security/secure-future-initiative) | Programme context |
| Responsible AI principles | [microsoft.com](https://www.microsoft.com/en-us/ai/principles-and-approach) | 4.2 governance framing |

OWASP's canonical home is now `genai.owasp.org`; the old `owasp.org` project
URL is a permanent redirect. Cite the current one.

## By control

### 3.1 and 4.1 — agent identity, access and governance

| Resource | Link |
|---|---|
| Plan your agent identity architecture | [Learn](https://learn.microsoft.com/en-us/entra/agent-id/how-to-plan-agent-identity-architecture) |
| What is Microsoft Entra Agent ID | [Learn](https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id) |
| Best practices for Entra Agent ID | [Learn](https://learn.microsoft.com/en-us/entra/agent-id/best-practices-agent-id) |
| Governing agent identities | [Learn](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview) |
| Conditional Access for agents | [Learn](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id) |
| Microsoft Entra security for AI | [Learn](https://learn.microsoft.com/en-us/entra/agent-id/security-for-ai-overview) |

{{% alert type="important" title="Current Microsoft guidance is stricter than the checklist" %}}
The checklist accepts Entra Agent ID, managed identity or workload identity as
equivalent ways to give an agent a distinct identity. Microsoft's own
agent-identity planning guidance now says **service principals and regular user
accounts are not recommended for AI agents**, because agent identity adds
enforced sponsorship, distinct sign-in and audit entries, platform-level limits
on high-privilege authorisations, blueprint-managed credential rotation and
ephemeral runtime identities.

Evidence built on plain managed identity therefore satisfies the letter of
Control 3.1 while sitting off Microsoft's current recommendation. That is worth
raising with your audit sponsor rather than discovering during the audit.

The counterweight: much of Agent ID is new. A workload that went live months
ago may predate it, and retro-claiming it is worse than explaining the timeline.
{{% /alert %}}

### 4.1 — the centralised registry the checklist does not name

Control 4.1 requires a centralised agent registry including detection of
shadow or unregistered agents, but the checklist never says which product
provides it. **Microsoft Agent 365** is built on observe, govern and secure
pillars and provides exactly that: all agents in a single centralised registry,
plus an agent map.

| Resource | Link |
|---|---|
| Microsoft Agent 365 overview | [Learn](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) |
| Agent Registry in the Microsoft 365 admin center | [Learn](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-registry) |

### 3.2 and 4.2 — data protection and classification

| Resource | Link |
|---|---|
| Purview for Microsoft Agent 365 | [Learn](https://learn.microsoft.com/en-us/purview/ai-agent-365) |
| Purview for Copilot and generative AI apps | [Learn](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview) |
| DSPM for AI | [Learn](https://learn.microsoft.com/en-us/purview/dspm-for-ai) |
| DSPM for AI — deployment considerations | [Learn](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations) |
| Data loss prevention | [Learn](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp) |
| eDiscovery | [Learn](https://learn.microsoft.com/en-us/purview/edisc) |

The Purview for Agent 365 page carries a capability matrix confirming DLP,
eDiscovery, classification, sensitivity labels, lifecycle management, auditing
and Insider Risk Management for agent interactions — with one explicit
exclusion, **encryption without sensitivity labels**. Agent prompts and
responses land in the unified audit log and surface in Activity Explorer's AI
activities view, carrying the sensitivity labels of files accessed. That is
close to line-by-line evidence for Control 4.2.

{{% alert type="note" title="Two documentation traps" %}}
DSPM for AI is now labelled **(classic)**, which implies a successor is rolling
out — check which one the customer runs. And `/purview/ediscovery` is the
**legacy** eDiscovery page; the current one is `/purview/edisc`.
{{% /alert %}}

### 3.3 — guardrails, content filtering and red teaming

| Resource | Link |
|---|---|
| Prompt Shields | [Learn](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection) |
| Azure AI Content Safety | [Learn](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/overview) |
| AI Red Teaming Agent | [Learn](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent) |
| Risk and safety evaluations transparency note | [Learn](https://learn.microsoft.com/en-us/azure/foundry/concepts/safety-evaluations-transparency-note) |
| CAF — Secure AI | [Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/secure) |

CAF Secure AI is the clearest statement of the taxonomy approach Control 3.3
expects: start from **STRIDE**, then cross-check against **MITRE ATLAS** and
**OWASP generative AI risks** — explicitly as a supplement, not a replacement.

{{% alert type="caution" title="A documented gap" %}}
Control 3.3 names tool and plugin governance with allowlisting. There appears to
be **no dedicated Microsoft page** on agent tool governance and allowlisting.
The nearest published coverage is MCSB **AI-4**, least privilege for agent
functions. Expect to evidence this with your own design documentation rather
than a Microsoft reference, and budget time for writing it.
{{% /alert %}}

### 4.3 — detection and security operations

| Resource | Link |
|---|---|
| AI threat protection in Defender for Cloud | [Learn](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection) |
| AI security posture management | [Learn](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-security-posture) |
| AI agent runtime protection (Preview) | [Learn](https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection) |
| Microsoft Sentinel | [Learn](https://learn.microsoft.com/en-us/azure/sentinel/overview) |
| Microsoft Defender XDR | [Learn](https://learn.microsoft.com/en-us/defender-xdr/microsoft-365-defender) |

AI threat protection is generally available, uses Prompt Shields and Microsoft
threat intelligence, and alerts on data leakage, data poisoning, jailbreak and
credential theft. It integrates with Defender XDR, which is precisely the
telemetry-into-SIEM-and-XDR correlation Control 4.3 asks for.

{{% alert type="caution" title="Hard limits you must design around" %}}
The product documentation states three constraints that can invalidate an
evidence claim outright:

- **Text tokens only.** Image and audio tokens are not scanned. If your agent is
  multimodal, part of its surface is uncovered.
- **Commercial clouds only.** Not available in Azure Government or 21Vianet, and
  not for connected AWS accounts. That is a genuine blocker for a sovereignty
  or residency claim under Control 3.2, and for multicloud engagements.
- **AI agent runtime protection is Preview.** Do not present a preview feature
  as a production control for a workload that must already be live.
{{% /alert %}}

### 1.1 and 2.1 — platform, orchestration and the intelligence layer

| Resource | Link |
|---|---|
| What is Microsoft Foundry | [Learn](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry) |
| Microsoft Foundry Models overview | [Learn](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview) |
| Foundry Agent Service | [Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) |
| Hosted agents | [Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) |
| Microsoft Agent Framework | [Learn](https://learn.microsoft.com/en-us/agent-framework/overview/) |
| Choose the right AI model for your workload | [Learn](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/choose-ai-model) |
| About GitHub Copilot | [GitHub Docs](https://docs.github.com/en/copilot/get-started/about-github-copilot) |
| Microsoft 365 Copilot overview | [Learn](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview) |

Foundry Agent Service distinguishes **prompt agents** from **hosted agents** —
useful precision when describing your build under Control 2.1. The model-choice
guide is the methodology to cite behind your model-selection rationale, but it
is not a substitute for it: auditors want your decision and your cost, latency
and quality results, not the framework you used to reach them.

#### Microsoft IQ — the intelligence layer

| Resource | Link |
|---|---|
| Microsoft IQ | [Learn](https://learn.microsoft.com/en-us/microsoft-iq/) |
| Foundry IQ | [Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) |
| Fabric IQ | [Learn](https://learn.microsoft.com/en-us/fabric/iq/overview) |
| Fabric IQ ontology | [Learn](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) |
| Work IQ | [Learn](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/) |

Why each one matters for Control 1.1:

- **Foundry IQ** is a managed knowledge layer with multi-source knowledge bases,
  agentic retrieval, and keyword, vector and hybrid queries. It synchronises
  ACLs, honours Purview sensitivity labels and enforces permissions at query
  time under the caller's Entra identity — so it evidences secure data
  connectivity for 1.1 and data boundaries for 3.2 in one place.
- **Fabric IQ** delivers unified data through OneLake, BI through Power BI
  semantic models, and operational intelligence. Its **ontology** item is the
  direct answer to the 1.1 requirement for a data model or ontology aligned to
  a recognised standard.
- **Work IQ** exposes **A2A, MCP and REST** endpoints. The A2A support is named,
  published evidence for the agent-to-agent orchestration pattern in 1.1, and
  it is billed independently of Microsoft 365 Copilot licensing.

{{% alert type="warning" title="Check GA status before you lean on these" %}}
Foundry IQ states that some features are GA while others remain in preview, and
that the portals give preview-only access to all agentic retrieval features.
Fabric IQ **ontology is explicitly preview**. A Qualifying Frontier Project must
have been live in production for a meaningful period, so preview components are
a real audit risk. Verify GA status per feature, per region, at the time of your
audit — not at the time you wrote the slide.
{{% /alert %}}

### Programme-level frameworks

| Resource | Link |
|---|---|
| CAF — AI strategy | [Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/strategy) |
| CAF — AI Ready | [Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/ready) |
| CAF — Govern AI | [Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/govern) |
| CAF — Secure AI | [Learn](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/secure) |
| WAF — AI workloads | [Learn](https://learn.microsoft.com/en-us/azure/well-architected/ai/get-started) |
| WAF — Application design for AI | [Learn](https://learn.microsoft.com/en-us/azure/well-architected/ai/application-design) |
| WAF — Responsible AI | [Learn](https://learn.microsoft.com/en-us/azure/well-architected/ai/responsible-ai) |

CAF Govern AI follows the **NIST AI RMF** and maps six Responsible AI principles
to risk-assessment questions, which is useful framing for Controls 4.1 and 4.2.

{{% alert type="caution" title="Two limits on the frameworks" %}}
**CAF and WAF are process guidance, not workload architecture.** An auditor
asking for a solution architecture will not accept a CAF page. They describe a
target state; citing them without the actual reviews and actual policies is
exactly the gap Section 4 probes for.

**WAF for AI puts low-code and no-code offerings such as Copilot Studio out of
scope.** If your Qualifying Frontier Project is built on Copilot Studio, WAF for
AI does not apply to it — a real trap, given that Control 1.1 encourages
Microsoft 365 Copilot surfaces.
{{% /alert %}}

{{< cards >}}
{{< card title="Reference architectures" href="docs/architectures/" icon="grid" >}}
Published Microsoft architectures, with honest guidance on when to avoid each.
{{< /card >}}
{{< card title="The eight controls" href="docs/controls/" icon="list" >}}
What each control asks for and what evidence satisfies it.
{{< /card >}}
{{< /cards >}}
