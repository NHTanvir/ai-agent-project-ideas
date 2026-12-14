---
title: Social post repurposer
slug: social-post-repurposer
category: writing-and-content
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [social-media, repurposing]
updated: 2026-12-14
---

## Problem

One article should become several short posts. An agent drafts posts for each channel in the right length and tone.

## Users

Solo creators and small marketing teams.

## Inputs and tools

An article, a channel list with length limits and a local model.

## Build steps

1. Extract the key points of the article
2. Write a channel profile with length and tone
3. Ask for three posts per channel that quote or link the article
4. Check length limits in code and retry once on failure
5. Save drafts to a file for scheduling

## Done when

- [ ] Every draft respects its channel's length limit
- [ ] Each post links back to the article
- [ ] Nothing is posted automatically

## Risks

Posts can overstate claims from the article. Check facts and add the link before publishing.
