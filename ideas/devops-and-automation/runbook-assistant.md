---
title: Runbook assistant
slug: runbook-assistant
category: devops-and-automation
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [runbooks, operations, rag]
updated: 2026-12-14
---

## Problem

On-call engineers search wikis at night. An agent finds the runbook for an alert and lists the first steps with links.

## Users

On-call engineers and SRE teams.

## Inputs and tools

Runbooks as Markdown, alert payloads and a local model with embeddings.

## Build steps

1. Index runbooks by service and alert name
2. Parse the alert payload for service and symptoms
3. Retrieve the closest runbook sections
4. Ask the model to list the first three steps only from the text
5. Return the steps with links and say when no runbook matches

## Done when

- [ ] An alert for a known service returns its runbook steps
- [ ] An unknown alert returns no match and not a guess
- [ ] Steps are quoted from the runbook

## Risks

Steps run during an incident can cause damage, so the agent must only quote documented steps and never execute commands.
