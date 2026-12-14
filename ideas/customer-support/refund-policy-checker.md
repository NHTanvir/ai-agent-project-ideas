---
title: Refund policy checker
slug: refund-policy-checker
category: customer-support
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [policy, money]
updated: 2026-12-14
---

## Problem

Agents misread refund rules and give inconsistent answers. An agent checks a refund request against the written policy and says which clause applies.

## Users

Support agents and team leads at online shops.

## Inputs and tools

The policy text, an order record (date, item, amount) and a local model.

## Build steps

1. Split the policy into numbered clauses
2. Pass the request and order facts as structured fields
3. Ask the model which clauses apply and what outcome follows
4. Compute dates and amounts in code, not in the model
5. Output the decision with the clause numbers and the computed values

## Done when

- [ ] A request 40 days after purchase is rejected under a 30-day clause
- [ ] The answer cites clause numbers
- [ ] Date and amount arithmetic comes from code

## Risks

A wrong decision costs money or damages trust, so the agent only recommends and a person approves. Policy edge cases must be handed to a human.
