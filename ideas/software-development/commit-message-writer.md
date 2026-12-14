---
title: Commit message writer
slug: commit-message-writer
category: software-development
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [git]
updated: 2026-12-14
---

## Problem

Commit messages drift into "fix stuff". An agent reads the staged diff and proposes a message in the team's format.

## Users

Developers who commit often and teams with a message convention.

## Inputs and tools

`git diff --staged`, the last 20 commit subjects as style examples, and a local model.

## Build steps

1. Collect the staged diff and recent subjects
2. Build a prompt with the convention and two example messages
3. Ask for one subject line under 72 characters and an optional body
4. Reject outputs that break the length or format rule and retry once
5. Print the message and let the user accept or edit it

## Done when

- [ ] The subject line is always 72 characters or fewer
- [ ] The message follows the configured convention
- [ ] Nothing is committed without the user pressing a key

## Risks

A message can describe code the diff does not contain, so the user must read it. Secrets in a diff would be read by the model, so keep the model local.
