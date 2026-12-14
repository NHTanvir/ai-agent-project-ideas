---
title: Notebook reviewer
slug: notebook-reviewer
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [notebooks, code-review]
updated: 2026-12-14
---

## Problem

Data science notebooks run only in the author's order and hide errors. An agent reviews a notebook for hidden state and unclear results.

## Users

Data scientists and reviewers who share notebooks.

## Inputs and tools

A Jupyter notebook file, a local model and a script that runs it top to bottom in a clean kernel.

## Build steps

1. Parse the notebook into cells with outputs
2. Run all cells in order in a clean kernel and compare outputs
3. Detect cells that use variables defined later or never
4. Ask the model to note unclear steps and missing explanations
5. Write a review checklist as Markdown

## Done when

- [ ] A notebook that only works out of order is flagged
- [ ] The review lists cell numbers for each issue
- [ ] The original notebook is not modified

## Risks

Running a notebook runs its code, so only review notebooks you trust or run them in a sandbox.
