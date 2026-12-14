---
title: Misconception detector
slug: misconception-detector
category: education-and-learning
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [assessment, diagnostics]
updated: 2026-12-14
---

## Problem

Wrong answers hide why a student is wrong. An agent infers the likely misconception from a set of answers and suggests a targeted question.

## Users

Teachers of maths and science.

## Inputs and tools

A catalogue of known misconceptions with example wrong answers, student answers and a local model.

## Build steps

1. Build a catalogue with ten known misconceptions for one topic
2. Collect wrong answers from past classes
3. Ask the model to match each wrong answer to a catalogue entry or none
4. Check matches against 50 teacher-labelled answers
5. Suggest one follow-up question per matched misconception

## Done when

- [ ] Match accuracy on the 50 labelled answers is reported
- [ ] Answers matching no entry are marked unknown
- [ ] Each match includes a follow-up question

## Risks

Labelling a child with a misconception can be wrong, so keep results with the teacher and treat them as hypotheses.
