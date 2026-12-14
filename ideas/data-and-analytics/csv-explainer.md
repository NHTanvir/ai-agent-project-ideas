---
title: CSV explainer
slug: csv-explainer
category: data-and-analytics
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [data, csv]
updated: 2026-12-14
---

## Problem

People receive an unfamiliar CSV and do not know what the columns mean. An agent profiles the file and writes a plain-language description.

## Users

Analysts, students and anyone handed a data export.

## Inputs and tools

A CSV file, a local model and a profiling script. Tools: a function that returns column types, null counts, unique counts and sample values.

## Build steps

1. Load the file and compute a profile per column
2. Send only the profile and five sample rows to the model
3. Ask for a one-line meaning per column and a guess at the row grain
4. Flag columns whose meaning the model is unsure about
5. Print a Markdown data dictionary

## Done when

- [ ] A 20-column file gets a description for every column
- [ ] Unsure columns are marked as such
- [ ] The full file is never sent to the model

## Risks

Sample rows can contain personal data. Keep the model local and let users hide columns from the sample.
