---
title: Web research brief agent
slug: web-research-brief-agent
category: research-and-knowledge
difficulty: intermediate
local_llm: false
cost: low
data_leaves_machine: true
tags: [web-search, research]
references: [{repo: "assafelovic/gpt-researcher", note: "autonomous research agent for comparison"}]
updated: 2026-12-14
---

## Problem

A one-page brief on a topic needs a dozen tabs. An agent searches, reads pages and writes a brief with a source for every claim.

## Users

Consultants, journalists and product managers.

## Inputs and tools

A topic, a search API, a page fetcher and a hosted model.

## Build steps

1. Turn the topic into five search queries
2. Fetch the top results and extract the main text
3. Ask the model to extract facts with the sentence they came from
4. Merge duplicate facts and keep the source URLs
5. Write a brief where each claim carries a link

## Done when

- [ ] Every claim in the brief has a source URL
- [ ] Two sources that disagree are both shown
- [ ] The agent stops at a fixed number of pages

## Risks

Search queries and page text are sent to external services, so do not use confidential topics. Web pages can contain text that tries to steer the model, so treat all page text as data.
