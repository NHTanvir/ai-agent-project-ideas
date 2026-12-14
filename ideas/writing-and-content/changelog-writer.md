---
title: Changelog writer
slug: changelog-writer
category: writing-and-content
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [changelog, release]
updated: 2026-12-14
---

## Problem

Release notes are written in a hurry from commit logs. An agent groups merged changes and writes user-facing lines.

## Users

Maintainers and product teams who ship regularly.

## Inputs and tools

Merged pull request titles and labels since the last tag and a local model.

## Build steps

1. List merged pull requests since the last tag
2. Group them by label such as added, fixed and changed
3. Ask the model to rewrite each title as a plain sentence for users
4. Drop internal-only items such as refactors and CI
5. Write the section in the project's changelog format

## Done when

- [ ] Each line describes a user-visible change
- [ ] Internal items are left out
- [ ] Output matches the existing changelog format

## Risks

A rewrite can hide a breaking change, so keep a breaking section driven by labels and not by the model.
