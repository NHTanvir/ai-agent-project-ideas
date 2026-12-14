---
title: PII redactor
slug: pii-redactor
category: security-and-privacy
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [privacy, redaction, pii]
references: [{repo: "microsoft/presidio", note: "PII detection and anonymisation toolkit"}]
updated: 2026-12-14
---

## Problem

Text must be shared or sent to a model but contains names, emails and ids. An agent finds personal data and replaces it locally before anything leaves the machine.

## Users

Teams that share logs, tickets or transcripts with vendors or hosted models.

## Inputs and tools

Text files, regex patterns for emails, phones and ids, a local named-entity model and a local chat model for ambiguous cases.

## Build steps

1. Run regex detectors for emails, phone numbers, ids and card-like numbers
2. Run a local entity recogniser for names, places and organisations
3. Replace each item with a stable placeholder such as PERSON_1
4. Save a mapping file that stays on the machine
5. Test on a labelled set and report recall per entity type

## Done when

- [ ] Recall per entity type is reported on a labelled sample
- [ ] The same person gets the same placeholder in one document
- [ ] Redaction runs fully offline

## Risks

No detector finds everything, so a missed name will leave the machine. Check samples by hand, keep the mapping file private and never claim the output is anonymous.
