---
title: Dashboard anomaly narrator
slug: dashboard-anomaly-narrator
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [metrics, monitoring]
updated: 2026-12-14
---

## Problem

A metric moves and people argue about why. An agent finds the segments that explain the change and writes a short note.

## Users

Growth, operations and finance teams who watch weekly metrics.

## Inputs and tools

A table of a metric by date and dimensions, a local model and a pandas script. Tools: a contribution calculator that splits a change by segment.

## Build steps

1. Pick two periods and compute the metric change
2. Split the change by each dimension and rank contributions
3. Keep the top three segments that explain most of the move
4. Give those numbers to the model and ask for a short narrative
5. Require every number in the text to come from the calculator output

## Done when

- [ ] The note names the segment with the largest contribution
- [ ] Every figure in the text matches the calculator output
- [ ] A flat period produces a note that says nothing changed

## Risks

Correlation is not cause, so the note must say "coincides with" and not "caused by". The model must not invent numbers.
