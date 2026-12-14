---
title: Translation glossary keeper
slug: translation-glossary-keeper
category: writing-and-content
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [translation, localization]
updated: 2026-12-14
---

## Problem

Translations use different words for the same product term. An agent enforces a glossary across files.

## Users

Localization managers and translators.

## Inputs and tools

Source and translated files, a glossary table and a local model.

## Build steps

1. Load the glossary of source terms and approved translations
2. Find each source term in the source file
3. Check that the translated segment uses the approved term
4. Ask the model to suggest a corrected segment that keeps the meaning
5. Report mismatches with file and line

## Done when

- [ ] A segment using the wrong term is reported with the correct one
- [ ] Segments without glossary terms are not touched
- [ ] Suggestions never edit the file directly

## Risks

Inflected languages need word-form handling, so matching may miss valid forms. A native speaker must review suggestions.
