---
title: RFP answer drafter
slug: rfp-answer-drafter
category: business-and-finance
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [proposals, rag]
updated: 2026-12-14
---

## Problem

Teams answer the same questions in every proposal. An agent drafts answers from past approved responses and flags gaps.

## Users

Proposal and sales engineering teams.

## Inputs and tools

A library of approved past answers, a new questionnaire and a local model with embeddings.

## Build steps

1. Index past answers with product, date and owner
2. Parse the questionnaire into questions
3. Retrieve the closest past answers for each question
4. Draft an answer using only those and flag stale ones older than a year
5. Mark questions with no match for a subject expert

## Done when

- [ ] Every draft links to the past answers it used
- [ ] Questions with weak matches go to an expert
- [ ] Answers older than a year are flagged

## Risks

Old answers can contain outdated claims, so require an owner review before submission. Do not state product capabilities that are not in the sources.
