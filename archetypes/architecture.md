---
title: "{{ replace .Name "-" " " | title }}"
linkTitle: "{{ replace .Name "-" " " | title }}"
description: "One sentence on what this architecture actually builds."
date: {{ .Date }}
draft: true
weight: 100

# --- Fields read by the {{</* architecture-matrix */>}} shortcode ---------
# archShape    The shape of the design in three or four words.
#              e.g. "Single agent, network-isolated"
archShape: ""
# archStatus   Microsoft's OWN maturity label for the source page. Do not
#              upgrade it. "Solution idea" is not a validated architecture and
#              an auditor may treat it as one if you imply otherwise.
#              e.g. "Reference architecture" | "Solution idea" | "Design guide"
archStatus: ""
# archControls Control IDs this architecture genuinely helps evidence.
#              Only list a control if the page contains something an auditor
#              would accept - not merely an adjacent mention.
archControls: []
# archFit      One line completing "reach for it when ...", lower case, no
#              trailing full stop.
archFit: ""
# archSource      Canonical Microsoft URL. Must be the post-redirect URL.
# archSourceTitle The page title exactly as it renders today.
archSource: ""
archSourceTitle: ""
---

## What it actually builds

<!-- Two or three sentences. Describe the components and the data flow, not
     the marketing. If the source page defers part of the design to another
     article, say so here - that gap becomes an audit question. -->

## When to use it

<!-- Bullets. Be concrete about the customer situation, not the technology. -->

## When *not* to use it

<!-- This section is mandatory and must be real. An architecture page with no
     honest downside is not decision-support, and reviewers will discount the
     whole matrix if any page reads as marketing. State the cost, the
     complexity, the scope limit, or the audit risk. -->

## What it evidences

<!-- Map to specific controls, and be precise about what the artifact does and
     does not prove on its own. -->

## Source

<!-- Link the canonical page. Restate the maturity label in the prose. -->
