---
title: Habit check-in coach
slug: habit-check-in-coach
category: personal-productivity
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [habits, coaching, health]
updated: 2026-12-14
---

## Problem

Habit apps count streaks but do not help when you miss a day. An agent runs a short daily check-in and suggests a smaller step.

## Users

Individuals who track a habit such as walking, reading or sleep.

## Inputs and tools

A habit log in a text file and a local model.

## Build steps

1. Define one habit and a minimum version of it
2. Ask three fixed questions each day through the command line
3. Log answers to a file
4. After two misses ask the model to propose a smaller step using past notes
5. Show a weekly summary with counts

## Done when

- [ ] The check-in takes under a minute
- [ ] A smaller step is suggested after two misses in a row
- [ ] The weekly summary matches the log

## Risks

Health and mood notes are sensitive and the agent is not a medical or mental health service. Keep logs local and show a message pointing to professional help if the user writes about harm.
