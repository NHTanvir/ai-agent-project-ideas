---
title: Quiz builder from notes
slug: quiz-builder-from-notes
category: education-and-learning
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [quizzes, assessment]
updated: 2026-12-14
---

## Problem

Teachers write quizzes late in the evening. An agent builds a quiz with answer keys and the note section behind each answer.

## Users

Teachers and tutors.

## Inputs and tools

Lesson notes, a question-type list and a local model.

## Build steps

1. Choose the number of multiple choice and short answer questions
2. Ask for questions with the supporting sentence from the notes
3. Ask for plausible wrong options that are clearly wrong on review
4. Check that every answer key appears in the cited sentence
5. Output the quiz and the key as two files

## Done when

- [ ] Every question has an answer key and a cited note sentence
- [ ] Distractors differ from the correct answer
- [ ] The answer key is a separate file

## Risks

Questions can be ambiguous or have two right answers. The teacher must review every question before use.
