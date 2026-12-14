---
title: Competitor update watcher
slug: competitor-update-watcher
category: business-and-finance
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: true
tags: [competitive-intelligence, monitoring]
updated: 2026-12-14
---

## Problem

Competitor changes are noticed weeks late. An agent checks public pages on a schedule and summarises what changed.

## Users

Product marketers and founders.

## Inputs and tools

A list of public URLs such as pricing, changelog and docs pages, a scheduler and a local model.

## Build steps

1. Fetch each page and store a text snapshot
2. Compare with the last snapshot using a text diff
3. Skip changes under a size threshold
4. Ask the model to describe meaningful changes in two sentences
5. Send a weekly digest with links to the old and new text

## Done when

- [ ] A changed price on a test page is reported
- [ ] Unchanged pages produce no entry
- [ ] The digest links the stored snapshots

## Risks

Page requests are sent to the sites you watch, so respect robots rules and rate limits. Only watch public pages and do not log in or scrape private data.
