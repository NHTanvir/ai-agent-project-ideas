---
title: SEO brief builder
slug: seo-brief-builder
category: writing-and-content
difficulty: intermediate
local_llm: false
cost: low
data_leaves_machine: true
tags: [seo, research]
updated: 2026-12-14
---

## Problem

Writers do not know what a ranking page for a keyword covers. An agent reads the top results and lists the topics, questions and gaps.

## Users

Content writers and SEO specialists.

## Inputs and tools

A keyword, a search API, a page fetcher and a hosted model.

## Build steps

1. Fetch the top ten results for a keyword
2. Extract headings and the questions each page answers
3. Count how many pages cover each topic
4. Ask the model to list common topics and topics few pages cover
5. Write a brief with a suggested outline and a list of sources

## Done when

- [ ] The brief lists topics with the number of pages that cover them
- [ ] The gap list contains topics covered by at most two pages
- [ ] The brief links every page it used

## Risks

The keyword is sent to a search API and page text is sent to a hosted model. Copying the structure of competitors leads to bland content, so use the brief for coverage and add original material.
