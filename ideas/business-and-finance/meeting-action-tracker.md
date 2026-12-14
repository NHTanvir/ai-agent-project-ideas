---
title: Meeting action tracker
slug: meeting-action-tracker
category: business-and-finance
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [meetings, actions]
updated: 2026-12-14
---

## Problem

Action items from meetings are forgotten. An agent extracts them from notes and reminds owners before they are due.

## Users

Project managers and team leads.

## Inputs and tools

Meeting notes, a list of team members and a local model.

## Build steps

1. Read the notes file for each meeting
2. Ask the model for actions with owner and due date
3. Confirm the owner exists in the team list
4. Add the actions to a tracker file
5. Print a daily list of items due soon

## Done when

- [ ] Each action has an owner and a due date or is marked missing
- [ ] Owners not in the team list are flagged
- [ ] The daily list shows only open items due within three days

## Risks

The model may assign the wrong owner, so show the quote and let the meeting lead confirm before assigning.
