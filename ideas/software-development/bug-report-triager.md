---
title: Bug report triager
slug: bug-report-triager
category: software-development
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [issues, triage]
references: [{repo: "probot/probot", note: "GitHub automation framework to compare against"}]
updated: 2026-12-14
---

## Problem

New issues arrive without labels, duplicates or a clear reproduction. An agent labels them and asks for what is missing.

## Users

Maintainers of open-source projects with a steady issue stream.

## Inputs and tools

Issue text, the list of existing labels, titles of open issues and a local model. Tools: an issue API client in read-only mode.

## Build steps

1. Fetch new issues and open issue titles through the API
2. Classify each issue as bug, feature, question or support
3. Compare against open titles to flag likely duplicates
4. Check for a reproduction, version and expected result
5. Draft a comment asking for missing items and print it for approval

## Done when

- [ ] Ten sample issues are labelled with at least eight matching a human's labels
- [ ] A known duplicate pair is flagged
- [ ] No label or comment is posted without approval

## Risks

Issue text can hold personal data and instructions meant to hijack the agent, so treat it as untrusted input and never let it call tools.
