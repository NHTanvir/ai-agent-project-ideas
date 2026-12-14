---
title: Code migration assistant
slug: code-migration-assistant
category: software-development
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [refactoring, migration]
updated: 2026-12-14
---

## Problem

Moving a codebase from one library version or language idiom to another is repetitive and easy to get wrong. An agent migrates file by file and proves each step with tests.

## Users

Teams upgrading a framework, a typing style or a deprecated API.

## Inputs and tools

A repository, a migration rule description, its test suite and a local code model. Tools: a file editor, a test runner and git.

## Build steps

1. Write the migration rule and three before and after examples
2. Find all files that match the old pattern with a code search
3. Migrate one file at a time on a throwaway branch
4. Run the tests for that file and keep or revert the change
5. Log every file with status migrated, reverted or needs-human

## Done when

- [ ] Every kept change passes the project's tests
- [ ] Reverted files are listed with the failing test output
- [ ] The agent never touches a file outside the match list

## Risks

Semantic changes can pass weak tests. Run the full suite at the end and review the diff by hand. Commands run on the local machine, so restrict the runner to the test command.
