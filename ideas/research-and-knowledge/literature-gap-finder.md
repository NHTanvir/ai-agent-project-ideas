---
title: Literature gap finder
slug: literature-gap-finder
category: research-and-knowledge
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [papers, rag]
updated: 2026-12-14
---

## Problem

Finding what a field has not studied needs a lot of reading. An agent maps a set of papers by topic and method and points at empty cells.

## Users

Graduate students and researchers planning a study.

## Inputs and tools

A folder of 50 to 200 papers as PDFs, local embeddings and a local chat model.

## Build steps

1. Extract title, abstract, method and dataset for each paper
2. Embed abstracts and cluster them into topics
3. Build a matrix of topics against methods
4. List empty or thin cells and show the closest papers
5. Ask the model to suggest a research question for each gap and say why it may be empty

## Done when

- [ ] The matrix shows counts per topic and method
- [ ] Each gap links the closest papers
- [ ] The report says which suggestions need a human literature check

## Risks

An empty cell can mean the topic is hard or already covered elsewhere. Treat the output as leads to check, and the paper set limits what it can see.
