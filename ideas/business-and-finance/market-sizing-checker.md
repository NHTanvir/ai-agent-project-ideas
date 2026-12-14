---
title: Market sizing checker
slug: market-sizing-checker
category: business-and-finance
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [strategy, estimation]
updated: 2026-12-14
---

## Problem

Market size slides rely on assumptions nobody checks. An agent rebuilds the estimate from stated assumptions and tests how sensitive it is.

## Users

Founders, analysts and investors reviewing a plan.

## Inputs and tools

A market sizing document, a spreadsheet model and a local model.

## Build steps

1. Extract the assumptions and their stated values from the document
2. Rebuild the calculation in code from those assumptions
3. Compare the result to the stated size
4. Vary each assumption by plus and minus 30 percent and rank their impact
5. Ask the model to write the three weakest assumptions with the numbers

## Done when

- [ ] The rebuilt number matches the stated one or the gap is reported
- [ ] The sensitivity table ranks assumptions by impact
- [ ] Every figure in the summary comes from the code

## Risks

The agent checks internal consistency, not whether the underlying data is true. Do not treat a consistent model as a validated one.
