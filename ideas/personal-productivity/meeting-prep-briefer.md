---
title: Meeting prep briefer
slug: meeting-prep-briefer
category: personal-productivity
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [meetings, briefing]
updated: 2026-12-14
---

## Problem

People enter meetings without remembering the last one. An agent assembles a one-page brief from past notes, open actions and recent messages.

## Users

Managers and consultants with many recurring meetings.

## Inputs and tools

Calendar entries, past meeting notes, an action list and a local model.

## Build steps

1. Read the next day's meetings from a calendar export
2. Find past notes and open actions for the same attendees or title
3. Collect recent messages with those people from a chat export
4. Ask the model for a brief with last decisions, open items and questions to ask
5. Save one brief per meeting

## Done when

- [ ] Each meeting has a brief with open actions
- [ ] Open items link to the note they came from
- [ ] Meetings with no history say so

## Risks

The brief mixes private notes and chat, so store it where only you can read it and never share it by default.
