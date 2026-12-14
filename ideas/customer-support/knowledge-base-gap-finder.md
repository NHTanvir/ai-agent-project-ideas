---
title: Knowledge base gap finder
slug: knowledge-base-gap-finder
category: customer-support
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [knowledge-base, analytics]
updated: 2026-12-14
---

## Problem

Tickets keep asking things the help centre never answers. An agent clusters tickets and shows which topics have no matching article.

## Users

Support managers and documentation writers.

## Inputs and tools

A month of tickets, the help articles, embeddings and a local model.

## Build steps

1. Embed tickets and articles
2. Match each ticket to its nearest article and record the score
3. Cluster tickets with low match scores
4. Ask the model to name each cluster and propose an article title
5. Rank clusters by ticket count

## Done when

- [ ] The top gap list shows ticket counts per cluster
- [ ] Each cluster links five example tickets
- [ ] Writing an article for a cluster lowers its low-match count on re-run

## Risks

Example tickets may include personal data, so show anonymised snippets in shared reports.
