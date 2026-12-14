---
title: Contract clause flagger
slug: contract-clause-flagger
category: business-and-finance
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [contracts, legal-review, pii]
updated: 2026-12-14
---

## Problem

Reading every contract fully is slow, and unusual clauses slip through. An agent marks clauses that differ from a standard playbook.

## Users

Operations and procurement teams who review routine contracts before legal review.

## Inputs and tools

A contract as text, a playbook with standard and fallback positions and a local model.

## Build steps

1. Split the contract into numbered clauses
2. Map each clause to a playbook topic such as liability, term and payment
3. Ask the model to compare it to the standard and fallback positions with a quote
4. Rank deviations by risk level from the playbook
5. Output a table for a lawyer to review

## Done when

- [ ] Each flag quotes the clause and the playbook line it differs from
- [ ] Clauses with no matching topic are listed separately
- [ ] The report states it is not legal advice

## Risks

Contracts are confidential and carry personal and commercial details, so process locally. The agent can miss a risky clause or misread one, so a lawyer must review anything that matters.
