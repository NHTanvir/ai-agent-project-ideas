---
title: Learning path planner
slug: learning-path-planner
category: education-and-learning
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [planning, curriculum]
updated: 2026-12-14
---

## Problem

Learners do not know the order to study a new topic. An agent turns a goal and a start level into a weekly plan with prerequisites.

## Users

Self-learners starting a new field.

## Inputs and tools

A goal, current level, weekly hours and a local model.

## Build steps

1. Ask five questions about goal, level and available time
2. List the skills needed for the goal
3. Order skills by prerequisite
4. Spread them across weeks within the hour limit
5. Output a plan with one small project per week

## Done when

- [ ] The plan never exceeds weekly hours
- [ ] Each week has one project
- [ ] A skill appears after its prerequisites

## Risks

Plans reflect the model's view of a field and may miss current practice. Compare with a course outline from a trusted source.
