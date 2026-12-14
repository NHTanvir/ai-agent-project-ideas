---
title: Reading list prioritizer
slug: reading-list-prioritizer
category: research-and-knowledge
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [reading, ranking]
updated: 2026-12-14
---

## Problem

A reading list of 200 links never shrinks. An agent scores each item against current goals and proposes what to read this week.

## Users

Anyone with a read-later backlog.

## Inputs and tools

A list of saved links with titles and notes, a short goals file and a local model.

## Build steps

1. Load the list and fetch each page's title and first paragraph
2. Write a goals file with three current topics
3. Ask the model to score each item from 1 to 5 against the goals with a reason
4. Sort by score and age
5. Print five items for this week and flag ones to archive

## Done when

- [ ] The weekly list contains five items with a reason each
- [ ] Items scoring 1 are offered for archiving
- [ ] Changing the goals file changes the list

## Risks

Scores are opinions of the model, so keep the goals file explicit and let the user override any score.
