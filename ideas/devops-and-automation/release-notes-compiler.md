---
title: Release notes compiler
slug: release-notes-compiler
category: devops-and-automation
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [release, git]
updated: 2026-12-14
---

## Problem

Release notes are written in a rush from a long list of commits. An agent groups changes and drafts notes for users and for operators.

## Users

Release managers and maintainers.

## Inputs and tools

Commits and pull requests between two tags and a local model.

## Build steps

1. List commits between two tags with pull request titles
2. Group by labels such as feature, fix and breaking
3. Ask for one note for users and one for operators
4. Check that every breaking item appears in the output
5. Write a draft file

## Done when

- [ ] All items labelled breaking appear in the notes
- [ ] Users and operators get separate sections
- [ ] The draft is a file and not published

## Risks

The model may soften a breaking change, so a code check on labels must confirm each breaking item is present.
