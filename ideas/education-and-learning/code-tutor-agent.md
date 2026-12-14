---
title: Code tutor agent
slug: code-tutor-agent
category: education-and-learning
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [tutoring, programming]
updated: 2026-12-14
---

## Problem

Beginners get stuck and just want the answer. An agent gives hints in steps and only shows the solution when asked.

## Users

Programming learners and teachers of intro courses.

## Inputs and tools

An exercise statement, the student's code, test results and a local code model. Tools: a sandboxed test runner.

## Build steps

1. Run the student's code against the exercise tests in a sandbox
2. Pass failing test output and the code to the model
3. Ask for a hint at level one that points to the area
4. Give level two and three hints only when asked
5. Keep a log of hints used per exercise

## Done when

- [ ] The first reply never contains the full solution
- [ ] A student can request the next hint level
- [ ] The hint log counts hints per exercise

## Risks

Student code runs on the machine, so run it in a container with no network and a time limit. Hints can be wrong, so keep the tests as the judge.
