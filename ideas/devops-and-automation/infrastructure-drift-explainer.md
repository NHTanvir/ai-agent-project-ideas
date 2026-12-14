---
title: Infrastructure drift explainer
slug: infrastructure-drift-explainer
category: devops-and-automation
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [infrastructure, terraform]
updated: 2026-12-14
---

## Problem

Infrastructure code and real resources drift apart. An agent reads a plan or drift report and explains each difference and its likely cause.

## Users

Platform engineers who manage cloud resources with code.

## Inputs and tools

A Terraform plan or drift output, recent change history and a local model.

## Build steps

1. Parse the plan JSON into resource changes
2. Group changes by resource type and by whether they are creates, updates or deletes
3. Match each to recent commits or console events
4. Ask the model to explain likely causes and risks of applying
5. Output a review with the riskiest changes first

## Done when

- [ ] Deletions of stateful resources are always at the top
- [ ] Each explanation links the plan entry
- [ ] The agent never runs apply

## Risks

Applying a wrong plan can delete data, so the agent is read-only and must not run infrastructure commands. Plans may include secret values, so mask them.
