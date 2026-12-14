---
title: Press release fact checker
slug: press-release-fact-checker
category: writing-and-content
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [fact-check, editing]
updated: 2026-12-14
---

## Problem

Press releases contain numbers and names that drift between drafts. An agent compares a draft to a fact sheet and flags every mismatch.

## Users

Communications teams and editors.

## Inputs and tools

A press release draft, a fact sheet with approved figures and a local model.

## Build steps

1. Turn the fact sheet into a list of keyed facts
2. Extract numbers, dates, names and titles from the draft with regex and the model
3. Match each extracted item to a fact
4. Flag items that differ or have no source in the fact sheet
5. Output a table of item, status and fact sheet line

## Done when

- [ ] A changed number is flagged with the fact sheet value
- [ ] Unsourced claims are listed separately
- [ ] All numbers are compared in code and not by the model

## Risks

The checker only knows what is in the fact sheet, so an error in the fact sheet passes. A person approves the release.
