---
title: Data quality reporter
slug: data-quality-reporter
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [data-quality, testing]
references: [{repo: "great-expectations/great_expectations", note: "data validation checks for comparison"}]
updated: 2026-12-14
---

## Problem

Data pipelines break quietly when a column goes empty or a range shifts. An agent proposes checks, runs them and explains failures in plain language.

## Users

Data engineers and analysts who own a few important tables.

## Inputs and tools

A table or file, previous profile snapshots and a local model. Tools: a check runner for nulls, ranges, uniqueness and row counts.

## Build steps

1. Profile the table and save the profile as a baseline
2. Ask the model to propose checks from the profile in a fixed JSON format
3. Run the checks on each new load
4. Compare against the baseline and collect failures
5. Ask the model to explain each failure and likely cause in two sentences

## Done when

- [ ] A column that becomes 40 percent null triggers a failed check
- [ ] The report separates failed checks from the model's explanation
- [ ] Checks are stored as a file that a person can edit

## Risks

Proposed checks may be too tight and cause alert fatigue. Keep thresholds editable and review them after the first week.
