---
title: Course material assistant
slug: course-material-assistant
category: education-and-learning
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [rag, education]
updated: 2026-12-14
---

## Problem

Students ask the same questions about a syllabus and slides. An agent answers from the course materials and points to the slide or page.

## Users

Instructors and teaching assistants.

## Inputs and tools

Slides, readings and the syllabus as text, embeddings and a local chat model.

## Build steps

1. Convert slides and readings to text with page numbers
2. Embed chunks and store them locally
3. Retrieve chunks for each question
4. Answer only from them and cite the page
5. Send questions it cannot answer to the instructor

## Done when

- [ ] Answers cite a slide or page number
- [ ] Out-of-scope questions are routed to the instructor
- [ ] Re-indexing after a slide change updates only that file

## Risks

Students may rely on a wrong answer about deadlines or grading. Keep policy questions linked to the syllabus text and not paraphrased.
