---
title: Budget variance explainer
slug: budget-variance-explainer
category: business-and-finance
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [finance, reporting, money]
updated: 2026-12-14
---

## Problem

Monthly variance reports show numbers but not why they moved. An agent explains each large variance using ledger detail.

## Users

Finance analysts and department heads.

## Inputs and tools

Budget and actuals by account and month, ledger lines and a local model.

## Build steps

1. Compute variance by account and month in code
2. Select accounts above a threshold in amount and percent
3. Pull the ledger lines that drive each variance
4. Ask the model to describe the main drivers using only those lines
5. Output a table of variance, drivers and a note on confidence

## Done when

- [ ] Every number in the explanation comes from code or ledger lines
- [ ] Only variances above the threshold are explained
- [ ] Each driver cites ledger line ids

## Risks

Financial data is sensitive and the model may invent reasons. Keep drivers tied to ledger lines and let finance review before it goes to management.
