---
title: Sentiment escalation watcher
slug: sentiment-escalation-watcher
category: customer-support
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [sentiment, escalation]
updated: 2026-12-14
---

## Problem

Angry customers wait in the same queue as simple questions. An agent spots frustration and repeated contact and raises the ticket.

## Users

Support leads who manage queues.

## Inputs and tools

Ticket threads, contact counts per customer and a local model.

## Build steps

1. Collect new messages and the count of earlier contacts for the same issue
2. Ask the model to rate frustration and mention of leaving or legal action
3. Combine the rating with wait time into an escalation score
4. Tag tickets above a threshold for a lead
5. Review weekly which tags were right

## Done when

- [ ] A sample set of angry messages is tagged at a higher rate than neutral ones
- [ ] Each tag shows the phrase that triggered it
- [ ] The threshold is a single setting

## Risks

Sentiment models misread sarcasm and some dialects, so use the tag to prioritise, never to dismiss a ticket.
