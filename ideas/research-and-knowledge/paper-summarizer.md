---
title: Paper summarizer
slug: paper-summarizer
category: research-and-knowledge
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [papers, summarization]
updated: 2026-12-14
---

## Problem

Reading a paper to decide if it matters takes an hour. An agent extracts the question, method, data and main result in a fixed template.

## Users

Students and engineers who track research.

## Inputs and tools

A PDF, a PDF text extractor and a local model.

## Build steps

1. Extract text from the PDF and split it into sections
2. Summarise each section in a few lines
3. Fill a template with question, method, data, result and limits
4. Add a section that quotes the sentences each claim came from
5. Save the card as Markdown

## Done when

- [ ] A sample paper yields a one-page card
- [ ] Each claim has a quoted source sentence
- [ ] A missing section is reported and not invented

## Risks

Summaries can overstate results. The quoted sentences let the reader check each claim.
