---
title: Lecture note condenser
slug: lecture-note-condenser
category: education-and-learning
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [notes, summarization]
updated: 2026-12-14
---

## Problem

Lecture notes are long and uneven. An agent condenses them into a clean outline and lists the terms to learn.

## Users

Students.

## Inputs and tools

Raw notes or a transcript and a local model.

## Build steps

1. Split the notes into topic blocks
2. Summarise each block as bullets
3. Extract defined terms with a one-line meaning
4. List open questions where the notes are unclear
5. Output an outline and a glossary

## Done when

- [ ] Each topic block has a bullet summary
- [ ] The glossary lists terms found in the notes only
- [ ] Unclear parts are listed as questions

## Risks

The model may fill gaps in the notes with outside facts. Keep terms limited to those present in the source.
