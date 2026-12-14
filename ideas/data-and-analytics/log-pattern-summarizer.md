---
title: Log pattern summarizer
slug: log-pattern-summarizer
category: data-and-analytics
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [logs, summarization]
updated: 2026-12-14
---

## Problem

Application logs are too long to read after an incident. An agent groups similar lines and explains the top patterns.

## Users

Developers and support engineers reading logs.

## Inputs and tools

A log file, a local model and a regex or template extractor that replaces numbers and ids with placeholders.

## Build steps

1. Normalise each line by replacing ids, numbers and timestamps
2. Count identical normalised lines and keep the top 30
3. Show each pattern with its count and first and last time
4. Ask the model what the most frequent error patterns mean
5. Print a summary with counts next to each explanation

## Done when

- [ ] A 100,000-line log is reduced to a one-page summary
- [ ] Each explanation sits next to a real count
- [ ] Rare lines containing the word error are still listed

## Risks

Logs may contain tokens or personal data. Run the model locally and mask emails and tokens in the normaliser.
