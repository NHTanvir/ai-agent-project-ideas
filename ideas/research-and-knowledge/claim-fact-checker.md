---
title: Claim fact checker
slug: claim-fact-checker
category: research-and-knowledge
difficulty: advanced
local_llm: false
cost: paid
data_leaves_machine: true
tags: [fact-check, web-search]
updated: 2026-12-14
---

## Problem

Articles and posts contain claims nobody verifies. An agent extracts checkable claims, finds evidence for and against and reports its confidence.

## Users

Editors, researchers and moderators.

## Inputs and tools

A text, a search API, a page fetcher and a strong hosted model.

## Build steps

1. Extract claims that can be checked and drop opinions
2. Search for each claim and fetch primary sources where possible
3. Ask the model to compare the claim to each source
4. Label each claim supported, contradicted or unclear
5. Output a table with quotes and links

## Done when

- [ ] Opinion sentences are not treated as claims
- [ ] Each label has at least one quoted source
- [ ] Unclear is used when sources conflict

## Risks

The text and claims are sent to external services. A confident label can still be wrong, so a person must read the quotes before anything is published.
