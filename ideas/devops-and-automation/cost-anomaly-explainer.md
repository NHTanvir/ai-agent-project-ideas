---
title: Cost anomaly explainer
slug: cost-anomaly-explainer
category: devops-and-automation
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [cloud-cost, finops, money]
updated: 2026-12-14
---

## Problem

The cloud bill jumps and nobody knows why. An agent traces the increase to services, accounts and recent changes.

## Users

Platform teams and finance partners who own cloud spend.

## Inputs and tools

A cost export by service, account and day, a deploy history and a local model.

## Build steps

1. Load daily cost by service and tag
2. Find days where cost rises above a rolling baseline
3. Split the increase by service, account and tag in code
4. Match start dates to deploys and config changes
5. Ask the model to write a short explanation using only those numbers

## Done when

- [ ] The explanation names the service with the largest increase
- [ ] Every figure comes from the export
- [ ] Increases with no matching change are marked unexplained

## Risks

Billing data is sensitive and the model might name a cause that is only a coincidence. Show correlations as such and check them with the owning team.
