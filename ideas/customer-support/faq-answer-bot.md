---
title: FAQ answer bot
slug: faq-answer-bot
category: customer-support
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [rag, faq]
references: [{repo: "run-llama/llama_index", note: "retrieval toolkit for comparison"}]
updated: 2026-12-14
---

## Problem

The same ten questions fill the support inbox. An agent answers them from the help articles and says when it does not know.

## Users

Small companies with a help centre.

## Inputs and tools

Help articles as Markdown or HTML, a local embedding model and a local chat model.

## Build steps

1. Split the help articles into sections with titles and URLs
2. Embed the sections and store them locally
3. Retrieve the top sections for each question
4. Answer only from those sections and link the article
5. Return a handoff message when the best match is below a threshold

## Done when

- [ ] Twenty sample questions give answers that link the right article for at least fifteen
- [ ] Out-of-scope questions get the handoff message
- [ ] Every answer cites at least one article URL

## Risks

A wrong answer about prices or policy can cost money. Keep the answer limited to quoted article text and test with questions the articles do not cover.
