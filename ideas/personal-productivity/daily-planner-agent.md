---
title: Daily planner agent
slug: daily-planner-agent
category: personal-productivity
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [planning, tasks]
updated: 2026-12-14
---

## Problem

A to-do list is long and the day is short. An agent proposes a realistic plan from tasks, estimates and calendar gaps.

## Users

Individuals who plan their own day.

## Inputs and tools

A task list with rough estimates, calendar free slots and a local model.

## Build steps

1. Read tasks from a Markdown file with a size tag on each
2. Read today's free slots from a calendar export
3. Ask the model to fit high-priority tasks into the slots with buffer
4. Check in code that planned time does not exceed free time
5. Write the plan back as a checklist

## Done when

- [ ] Planned time never exceeds free time
- [ ] Each task appears once
- [ ] Tasks that do not fit are listed as deferred with a reason

## Risks

Estimates are guesses, so plans are suggestions. Keep the human in charge of the final order.
