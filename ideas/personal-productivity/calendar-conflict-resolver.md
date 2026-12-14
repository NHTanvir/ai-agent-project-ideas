---
title: Calendar conflict resolver
slug: calendar-conflict-resolver
category: personal-productivity
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [calendar, scheduling, pii]
updated: 2026-12-14
---

## Problem

Overlapping invites and travel time cause double bookings. An agent finds conflicts and proposes moves that respect priorities and time zones.

## Users

Executives and people who manage several calendars.

## Inputs and tools

Calendar exports for several calendars, a priority rules file and a local model.

## Build steps

1. Merge the calendars into one list with time zones normalised
2. Detect overlaps and gaps shorter than travel time
3. Score each event by the rules file such as external, recurring and optional
4. Ask the model to propose moves and a short message for each affected attendee
5. Write proposals to a file and send nothing

## Done when

- [ ] All overlaps in a test calendar are found
- [ ] Proposals never move an event marked fixed
- [ ] No messages are sent or invites changed by the agent

## Risks

Calendars reveal where you are and who you meet, so process locally. A wrong move can annoy people, so keep every change manual.
