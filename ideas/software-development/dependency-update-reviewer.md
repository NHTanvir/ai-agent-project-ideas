---
title: Dependency update reviewer
slug: dependency-update-reviewer
category: software-development
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [dependencies, release-notes]
updated: 2026-12-14
---

## Problem

Update bots open many pull requests and people merge them unread. An agent reads the changelog and diff and says what could break for this project.

## Users

Teams that use Dependabot or Renovate.

## Inputs and tools

The update pull request, the dependency's changelog text, the project's import list and a local model.

## Build steps

1. Parse the update pull request for package, old and new version
2. Read the changelog section between the versions
3. Search the project for imports and calls of the package
4. Ask the model which listed changes touch those usages
5. Post a short report with breaking, deprecated and safe items

## Done when

- [ ] A major version bump report names at least one affected call site
- [ ] A patch bump report says no used API changed
- [ ] The report always links the changelog it read

## Risks

Changelogs can be incomplete, so the report cannot prove an update is safe. The test suite still decides.
