---
title: Security questionnaire answerer
slug: security-question-answerer
category: security-and-privacy
difficulty: intermediate
local_llm: true
cost: low
data_leaves_machine: false
tags: [questionnaires, compliance, rag]
updated: 2026-12-14
---

## Problem

Customers send long security questionnaires. An agent drafts answers from policies and past answers and flags what needs an expert.

## Users

Security and sales engineering teams.

## Inputs and tools

Policies, past completed questionnaires, a new questionnaire and a local model with embeddings.

## Build steps

1. Index policies and past answers with owner and date
2. Parse the new questionnaire into questions
3. Retrieve the closest policy text and past answers
4. Draft an answer that quotes the policy section
5. Flag questions with weak evidence for an expert

## Done when

- [ ] Each draft cites a policy section
- [ ] Questions without evidence are not answered by guesswork
- [ ] An expert approves before sending

## Risks

A wrong yes in a security answer is a contractual risk. Never allow the agent to state controls that are not documented.
