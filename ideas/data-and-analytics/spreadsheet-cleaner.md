---
title: Spreadsheet cleaner
slug: spreadsheet-cleaner
category: data-and-analytics
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [data-cleaning, spreadsheets]
updated: 2026-12-14
---

## Problem

Messy spreadsheets have mixed date formats, stray spaces and inconsistent names. An agent proposes cleaning rules and applies them after approval.

## Users

Office workers and analysts who prepare data by hand.

## Inputs and tools

A spreadsheet or CSV and a local model. Tools: a pandas runner limited to a list of safe operations (trim, case, parse date, replace).

## Build steps

1. Profile each column for formats and odd values
2. Ask the model for cleaning rules as JSON from the allowed operations
3. Show a before and after preview of ten changed cells
4. Apply the rules to a copy of the file after approval
5. Write a change log with counts per rule

## Done when

- [ ] Mixed date formats in a sample file are normalised
- [ ] The original file is never modified
- [ ] The log lists how many cells each rule changed

## Risks

A rule can merge values that should stay distinct. The preview and the log let a person catch that before use.
