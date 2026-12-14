---
title: Threat model assistant
slug: threat-model-assistant
category: security-and-privacy
difficulty: advanced
local_llm: true
cost: low
data_leaves_machine: false
tags: [threat-modeling, architecture]
updated: 2026-12-14
---

## Problem

Threat models are written once and rarely updated. An agent reads an architecture description and proposes threats per component and data flow.

## Users

Security engineers and architects.

## Inputs and tools

An architecture document or diagram description, a threat category list such as STRIDE and a local model.

## Build steps

1. Extract components, data stores and data flows from the description
2. Create a table of each flow and its trust boundary
3. Ask the model for threats per flow using the category list
4. Ask for an existing control or a gap for each threat
5. Output a threat table that a reviewer can edit

## Done when

- [ ] Every data flow crossing a trust boundary has at least one threat
- [ ] Each threat names the control or marks a gap
- [ ] The table is a file the team can keep under version control

## Risks

The output is a checklist to start a review and cannot show unknown threats. Architecture documents are sensitive, so keep them local.
