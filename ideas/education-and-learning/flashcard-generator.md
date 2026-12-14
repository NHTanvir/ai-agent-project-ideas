---
title: Flashcard generator
slug: flashcard-generator
category: education-and-learning
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [flashcards, study]
updated: 2026-12-14
---

## Problem

Making flashcards by hand takes longer than studying. An agent turns notes into question and answer cards that test one fact each.

## Users

Students and self-learners.

## Inputs and tools

Study notes as text or Markdown and a local model.

## Build steps

1. Split notes by heading
2. Ask for cards that each test one fact in a question and answer format
3. Reject cards whose answer is longer than 25 words
4. Remove near-duplicate questions
5. Export to a CSV that Anki can import

## Done when

- [ ] Each card tests a single fact
- [ ] No two cards ask the same question
- [ ] The CSV imports into Anki without errors

## Risks

Cards can contain wrong facts if the notes do. Spot-check a sample against the source before studying.
