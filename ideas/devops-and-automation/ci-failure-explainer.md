---
title: CI failure explainer
slug: ci-failure-explainer
category: devops-and-automation
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [ci, logs]
updated: 2026-12-14
---

## Problem

CI logs run to thousands of lines and the cause is a single error. An agent finds the failing step and explains the cause in plain words.

## Users

Developers waiting on a red build.

## Inputs and tools

A CI log file and a local model. Tools: a log splitter by step.

## Build steps

1. Split the log by step and find the first failing step
2. Keep the last 80 lines before the failure
3. Ask the model for the likely cause and one fix to try
4. Link the log line numbers it relied on
5. Print the result under the failed check

## Done when

- [ ] The explanation points to the first failing step
- [ ] It cites log line numbers
- [ ] A passing build produces no output

## Risks

Logs may contain tokens or internal hostnames, so use a local model and mask secrets. The suggestion is a lead and not a verified fix.
