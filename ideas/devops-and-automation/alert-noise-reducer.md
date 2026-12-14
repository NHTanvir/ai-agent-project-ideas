---
title: Alert noise reducer
slug: alert-noise-reducer
category: devops-and-automation
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [monitoring, alerts]
updated: 2026-12-14
---

## Problem

Teams get hundreds of alerts and most are repeats. An agent groups alerts into incidents and proposes rules to cut the noise.

## Users

SRE and operations teams.

## Inputs and tools

A month of alert history, embeddings and a local model.

## Build steps

1. Load alerts with time, service and message
2. Group alerts that fire together within a time window
3. Cluster similar messages with embeddings
4. Ask the model to name each group and suggest a rule such as a threshold or a dedupe window
5. Back-test each rule on the history to see how many pages it removes and whether it hides a real incident

## Done when

- [ ] Each suggested rule shows pages removed in the back-test
- [ ] Rules that hide a past real incident are rejected
- [ ] Suggestions are written as a file and not applied

## Risks

Silencing an alert can hide a real outage. Require the back-test and a human decision for each rule.
