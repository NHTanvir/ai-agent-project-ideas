---
title: Call transcript QA scorer
slug: call-transcript-qa-scorer
category: customer-support
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [quality-assurance, transcripts, pii]
updated: 2026-12-14
---

## Problem

Teams review only a few calls by hand. An agent scores every call transcript against a rubric and shows evidence.

## Users

Support managers and quality teams.

## Inputs and tools

Call transcripts, a rubric with criteria and examples and a local model.

## Build steps

1. Redact names, numbers and addresses from transcripts
2. Convert the rubric into scored questions with yes, no and not-applicable answers
3. Ask the model each question with the matching transcript section
4. Require a quote for every yes or no
5. Calibrate against 30 human-scored calls and report agreement

## Done when

- [ ] Each score has a quote from the transcript
- [ ] Agreement with human scores is reported per criterion
- [ ] Criteria with low agreement are marked as not auto-scored

## Risks

Scores affect people's work reviews, so use them to choose calls for human review and not for ratings or pay. Transcripts hold personal data and stay local.
