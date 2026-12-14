---
title: Long document editor agent
slug: long-document-editor-agent
category: writing-and-content
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [editing, long-context]
updated: 2026-12-14
---

## Problem

Editing a 50-page report needs consistent terms and structure across sections. An agent edits section by section while tracking a running style sheet.

## Users

Technical writers and report authors.

## Inputs and tools

A long document split by headings, a style sheet that the agent updates and a local model.

## Build steps

1. Split the document into sections by heading
2. Create a style sheet of names, spellings and formats
3. Edit each section with the style sheet and a summary of earlier sections in the prompt
4. Update the style sheet when a new term appears
5. Produce a tracked-changes style diff for the whole document

## Done when

- [ ] Term spelling is consistent across all sections
- [ ] The diff shows every change with its section
- [ ] Facts and numbers are unchanged, verified by a number comparison

## Risks

Edits can alter meaning in long text. Use the number comparison and read the diff in full before accepting.
