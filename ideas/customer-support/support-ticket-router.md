---
title: Support ticket router
slug: support-ticket-router
category: customer-support
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [tickets, classification, pii]
updated: 2026-12-14
---

## Problem

New tickets land in one queue and a person sorts them. An agent reads each ticket and assigns a team and a priority with a reason.

## Users

Small support teams using a shared inbox or helpdesk.

## Inputs and tools

Ticket text, a list of teams with a one-line scope and a local model. Tools: a helpdesk API in read-only mode and a CSV output.

## Build steps

1. Export 200 past tickets with their final team
2. Write a short scope description per team
3. Ask the model to pick a team and a priority for each ticket
4. Compare against the final team and report accuracy
5. Add a confidence threshold below which tickets go to a human

## Done when

- [ ] Accuracy on the 200 past tickets is reported per team
- [ ] Low-confidence tickets are left unrouted
- [ ] Every routing decision includes a one-line reason

## Risks

Tickets contain names, emails and sometimes account details. Run the model locally, keep logs free of ticket text and limit who can read the output.
