---
title: Survey response themer
slug: survey-response-themer
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [surveys, text-analysis, pii]
updated: 2026-12-14
---

## Problem

Open-ended survey answers are read by hand and the themes depend on who reads them. An agent proposes themes, tags answers and shows quotes for each theme.

## Users

Researchers, product teams and HR teams who run surveys.

## Inputs and tools

A CSV of free-text answers, a local embedding model, a local chat model and a clustering library.

## Build steps

1. Strip names and emails from the answers
2. Embed the answers and cluster them
3. Ask the model to name each cluster from a sample of answers
4. Tag every answer with its best theme and a confidence
5. Output a report with counts and three quotes per theme

## Done when

- [ ] Each theme lists a count and three real quotes
- [ ] Answers with low confidence go to an Unclear group
- [ ] A person can rename or merge themes and re-run the tagging

## Risks

Answers can identify people even without names. Report themes with at least five answers and keep raw text off shared dashboards. The model must run locally so responses stay on the machine.
