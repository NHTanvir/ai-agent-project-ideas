---
title: Churn signal detector
slug: churn-signal-detector
category: customer-support
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [churn, customer-success, money]
updated: 2026-12-14
---

## Problem

Customers leave and the signs were in the tickets. An agent reads recent tickets and usage and flags accounts that look at risk.

## Users

Customer success teams at subscription businesses.

## Inputs and tools

Ticket history, usage counts, plan data and a local model.

## Build steps

1. Build a table of account, tickets, usage trend and plan
2. Ask the model to read the last five tickets and note risk phrases
3. Combine phrases with usage changes in a simple score
4. Compare flagged accounts to actual cancellations from last quarter
5. Output a weekly list with the reasons

## Done when

- [ ] The back-test reports how many past cancellations were flagged
- [ ] Every flag lists the ticket phrases and usage change behind it
- [ ] Accounts with fewer than two signals are not flagged

## Risks

Account and billing data is sensitive and must stay local and access-controlled. A flag is a prompt for a human check-in, and the score must not change prices or service.
