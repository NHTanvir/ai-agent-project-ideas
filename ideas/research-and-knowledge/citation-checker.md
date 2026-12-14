---
title: Citation checker
slug: citation-checker
category: research-and-knowledge
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: true
tags: [citations, references]
updated: 2026-12-14
---

## Problem

Reference lists have typos, wrong years and sources that do not exist. An agent checks each reference against a public index.

## Users

Authors, editors and students preparing a manuscript.

## Inputs and tools

A bibliography file, the Crossref public API and a local model for messy references.

## Build steps

1. Parse the bibliography into title, authors, year and DOI
2. Look up each DOI or title in the Crossref API
3. Compare the returned record to the given fields
4. Flag missing matches, year mismatches and retracted works
5. Write a report with a suggested fix per reference

## Done when

- [ ] A planted fake reference is flagged as not found
- [ ] A wrong year is reported with the correct one
- [ ] Every flag links the record it was checked against

## Risks

Titles and author names from the manuscript are sent to the Crossref API, so unpublished work leaks its reference list. A not-found result can also mean the index is incomplete.
