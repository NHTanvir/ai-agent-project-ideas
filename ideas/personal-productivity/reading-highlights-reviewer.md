---
title: Reading highlights reviewer
slug: reading-highlights-reviewer
category: personal-productivity
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [reading, spaced-repetition]
updated: 2026-12-14
---

## Problem

Highlights from books and articles are never read again. An agent resurfaces a few each day with a question to think about.

## Users

Readers who save highlights in Kindle, Readwise or text files.

## Inputs and tools

A highlights export and a local model.

## Build steps

1. Import highlights into one file with source and date
2. Pick five at random weighted by age since last shown
3. Ask the model for one reflection question per highlight
4. Record when each highlight was shown
5. Output the daily set as a text file

## Done when

- [ ] Five highlights are chosen each day
- [ ] A highlight is not repeated within 30 days
- [ ] Each has a question and its source

## Risks

Questions may misread the highlight's context. This is a low-risk personal tool, but keep the source visible.
