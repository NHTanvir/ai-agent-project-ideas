---
title: Expense category assistant
slug: expense-category-assistant
category: business-and-finance
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [expenses, classification, money]
updated: 2026-12-14
---

## Problem

Categorising a bank export by hand takes an evening each month. An agent suggests a category per transaction and learns from corrections.

## Users

Freelancers and household budgeters.

## Inputs and tools

A bank CSV export, a category list and a local model.

## Build steps

1. Load the CSV and keep date, description and amount
2. Apply exact rules first, such as a merchant that always maps to one category
3. Ask the model to categorise the rest with a confidence
4. Save corrections as new rules
5. Output a monthly summary by category

## Done when

- [ ] Known merchants never go through the model
- [ ] Low-confidence rows are listed for review
- [ ] A correction becomes a rule that applies next month

## Risks

Bank data is highly sensitive, so keep it local and never paste it into hosted tools. Totals come from code, not from the model.
