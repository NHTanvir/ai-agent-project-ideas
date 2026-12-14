---
title: PR risk summarizer
slug: pr-risk-summarizer
category: software-development
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [git, code-review]
updated: 2026-12-14
---

## Problem

Reviewers open a pull request and cannot tell which of 40 changed files deserve attention first. An agent reads the diff and ranks the risky parts.

## Users

Maintainers and reviewers of small to mid-size repositories.

## Inputs and tools

`git diff` output, file paths and a local model. Tools: a diff reader and a file-extension to risk-hint table (migrations, auth, config).

## Build steps

1. Read the diff for a branch with `git diff main...HEAD`
2. Split it per file and drop lockfiles and generated code
3. Ask the model for a risk note per file using a fixed template
4. Rank files by risk and print a short top-five list
5. Add a flag that writes the summary to a Markdown file

## Done when

- [ ] A 30-file diff produces a ranked list in under a minute
- [ ] Each listed risk points at a file and line range
- [ ] Lockfiles and generated files never appear in the ranking

## Risks

The model can call a risky change safe, so treat the output as a reading order and not an approval. Large diffs may exceed the context window and must be chunked.
