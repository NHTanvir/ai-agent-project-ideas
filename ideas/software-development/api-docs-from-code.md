---
title: API docs from code
slug: api-docs-from-code
category: software-development
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [documentation]
updated: 2026-12-14
---

## Problem

Public functions lack docstrings or have stale ones. An agent drafts docs from the signature and body and marks what it is unsure about.

## Users

Library authors and teams with undocumented internal modules.

## Inputs and tools

Source files, type hints, existing docstrings and a local model. Tools: a parser that lists public functions.

## Build steps

1. List public functions and classes with an AST parser
2. Send each with its body and type hints to the model
3. Request a one-line summary, parameters and a return note
4. Mark any sentence that guesses behaviour with a TODO tag
5. Write results to a patch file instead of editing sources

## Done when

- [ ] Every public function in a sample module gets a draft
- [ ] Guessed statements carry a TODO tag
- [ ] Applying the patch leaves the code unchanged apart from docstrings

## Risks

The model can describe intent the code does not have. Reviewers must read each draft, and the patch must be limited to docstrings.
