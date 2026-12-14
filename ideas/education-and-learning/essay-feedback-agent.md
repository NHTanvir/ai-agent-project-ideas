---
title: Essay feedback agent
slug: essay-feedback-agent
category: education-and-learning
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [writing, feedback]
updated: 2026-12-14
---

## Problem

Students wait a week for feedback on a draft. An agent gives feedback against the assignment rubric and quotes the lines it talks about.

## Users

Students and writing tutors.

## Inputs and tools

An essay, the assignment rubric and a local model.

## Build steps

1. Parse the rubric into criteria
2. Send the essay paragraph by paragraph with the criteria
3. Ask for strengths and issues with a quote for each
4. Add a note on thesis clarity and structure from the whole text
5. Output a feedback report without a grade

## Done when

- [ ] Every comment quotes the line it refers to
- [ ] The report has no numerical grade
- [ ] Feedback is grouped by rubric criterion

## Risks

The agent must not rewrite the essay or assign a grade, as that would replace the student's own work and the teacher's judgement.
