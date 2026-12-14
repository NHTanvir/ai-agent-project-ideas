---
title: Exam practice grader
slug: exam-practice-grader
category: education-and-learning
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [grading, assessment]
updated: 2026-12-14
---

## Problem

Practice answers get no feedback. An agent compares a short answer to a model answer and marks missing key points.

## Users

Students preparing for exams and teachers who set practice sets.

## Inputs and tools

Questions with model answers and key points, student answers and a local model.

## Build steps

1. List the key points for each question
2. Ask the model whether each point appears in the student answer with a quote
3. Count points found and missing
4. Output feedback that names missing points
5. Keep a history of scores per topic

## Done when

- [ ] Feedback names each missing key point
- [ ] A point is marked found only with a quote
- [ ] Scores per topic are saved over time

## Risks

Marks given by the agent are practice feedback and not official grades. Valid answers worded differently may be marked missing.
