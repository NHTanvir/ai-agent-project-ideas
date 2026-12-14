---
title: Style guide checker
slug: style-guide-checker
category: writing-and-content
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [editing, style]
updated: 2026-12-14
---

## Problem

Style guides are long and nobody remembers them. An agent checks a draft against the rules and quotes the rule behind each comment.

## Users

Editors and teams with a written style guide.

## Inputs and tools

A style guide as Markdown rules, a draft and a local model. Tools: a rule splitter and a text diff.

## Build steps

1. Split the guide into numbered rules
2. Run simple rules such as banned words with plain code
3. Send the draft paragraph by paragraph with the remaining rules to the model
4. Require each comment to cite the rule number and the exact words
5. Output comments as a list with suggested edits

## Done when

- [ ] Every comment cites a rule number
- [ ] Banned words are caught by code, not by the model
- [ ] A draft with no violations returns an empty list

## Risks

The model may invent rules that are not in the guide, so reject any comment without a valid rule number.
