---
title: Test gap finder
slug: test-gap-finder
category: software-development
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [testing, coverage]
updated: 2026-12-14
---

## Problem

Coverage reports show uncovered lines but not which gaps matter. An agent connects uncovered code to behaviour that is likely to break.

## Users

Developers adding tests to a legacy module.

## Inputs and tools

A coverage report (XML or JSON), source files and a local model. Tools: a coverage parser and a file reader.

## Build steps

1. Parse the coverage report into uncovered ranges per function
2. Rank functions by size and by how many branches are missed
3. Show the model each top function with its uncovered lines
4. Ask for the behaviours that are untested, as short test case titles
5. Write a test plan file with one checkbox per case

## Done when

- [ ] The plan lists test cases for the five most uncovered functions
- [ ] Each case names the function and the branch it covers
- [ ] Re-running after new tests drops covered cases from the plan

## Risks

Suggested cases may test implementation details. The agent writes a plan only and never edits test files.
