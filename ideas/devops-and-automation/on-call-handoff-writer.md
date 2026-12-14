---
title: On-call handoff writer
slug: on-call-handoff-writer
category: devops-and-automation
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [on-call, handoff]
updated: 2026-12-14
---

## Problem

On-call handoffs are a few lines in chat and context is lost. An agent writes a handoff note from the week's alerts, incidents and open tasks.

## Users

On-call engineers and team leads.

## Inputs and tools

A week of alerts, incident notes, open tickets and a local model.

## Build steps

1. Collect the week's alerts and incidents from exports
2. List open tickets that touch the on-call service
3. Ask for sections on what happened, what is still open and what to watch
4. Add links to the sources for each item
5. Save the note as a Markdown file

## Done when

- [ ] Every item in the note links its source
- [ ] Open tickets appear under what is still open
- [ ] The note fits one page

## Risks

Notes may repeat details of incidents that are private to a team. Share it only with the incoming engineer.
