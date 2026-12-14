---
title: Sales call summarizer
slug: sales-call-summarizer
category: business-and-finance
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [sales, transcripts, pii]
updated: 2026-12-14
---

## Problem

Sales reps spend time writing call notes for the CRM. An agent summarises a call transcript into the fields the CRM needs.

## Users

Sales reps and account managers.

## Inputs and tools

Call transcripts, a list of CRM fields and a local model.

## Build steps

1. Redact personal identifiers from the transcript
2. Define the fields such as need, budget, timeline, decision maker and next step
3. Ask the model to fill each field with a supporting quote
4. Mark fields with no evidence as unknown
5. Show a draft for the rep to edit before saving

## Done when

- [ ] Each filled field has a quote
- [ ] Fields with no evidence say unknown
- [ ] Nothing is saved to the CRM without the rep's approval

## Risks

Calls include personal and commercial information, so keep audio and text local and follow recording consent rules. A wrong budget note can mislead a forecast, so reps must check.
