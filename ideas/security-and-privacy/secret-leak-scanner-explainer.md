---
title: Secret leak scanner explainer
slug: secret-leak-scanner-explainer
category: security-and-privacy
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [secrets, scanning]
references: [{repo: "gitleaks/gitleaks", note: "secret detection rules and scanner"}]
updated: 2026-12-14
---

## Problem

Secret scanners print many findings and developers do not know which are real. An agent explains each finding and what to do next.

## Users

Developers and security champions.

## Inputs and tools

Output from a secret scanner, the matching file context and a local model.

## Build steps

1. Run a secret scanner on the repository and collect its JSON
2. Read ten lines of context around each finding
3. Ask the model whether it looks like a real key, a test value or an example
4. Give rotation steps for the kind of key found
5. Output a ranked list with a suggested action

## Done when

- [ ] Each finding gets a likely real, test or example label
- [ ] Real-looking keys come with rotation steps
- [ ] The agent never prints a full secret to the screen

## Risks

Findings contain live secrets, so use a local model and mask all but the first four characters in output. A key labelled as a test must still be checked by a person.
