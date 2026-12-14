---
title: Privacy policy diff reader
slug: privacy-policy-diff-reader
category: security-and-privacy
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: true
tags: [privacy, policy]
updated: 2026-12-14
---

## Problem

Services change privacy policies and nobody reads the update. An agent compares versions and explains what changed for the user.

## Users

Privacy officers and users who track services they rely on.

## Inputs and tools

Two versions of a policy as text, a page fetcher and a local model.

## Build steps

1. Fetch the current policy and keep dated snapshots
2. Diff it against the last snapshot by paragraph
3. Ask the model to classify each change as data collected, sharing, retention or rights
4. Rate whether it is more or less protective with a reason
5. Output a short change summary with the exact new text

## Done when

- [ ] Each reported change quotes the old and new text
- [ ] Changes are grouped by category
- [ ] Unchanged policies produce no report

## Risks

Fetching the page sends a request to the service. The summary is not legal advice, and wording changes can matter more than the model notices, so read quoted changes.
