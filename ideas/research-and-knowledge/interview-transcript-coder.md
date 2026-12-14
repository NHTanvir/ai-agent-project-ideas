---
title: Interview transcript coder
slug: interview-transcript-coder
category: research-and-knowledge
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [qualitative-research, transcripts, pii]
updated: 2026-12-14
---

## Problem

Coding interviews by hand takes days. An agent applies a researcher's code book to transcripts and shows the supporting quote for every code.

## Users

UX researchers and social scientists.

## Inputs and tools

Interview transcripts, a code book with definitions and a local model.

## Build steps

1. Remove names and places from the transcripts
2. Split transcripts into speaker turns
3. Ask the model to apply each code to each turn with a quote
4. Store the codes in a CSV with turn ids
5. Measure agreement with a small hand-coded sample

## Done when

- [ ] Each applied code has a quoted turn
- [ ] Agreement with the hand-coded sample is reported
- [ ] The researcher can change a code and re-run

## Risks

Transcripts hold sensitive personal accounts, often under a consent agreement. Run the model locally and follow the study's ethics approval. The agent suggests codes and the researcher decides.
