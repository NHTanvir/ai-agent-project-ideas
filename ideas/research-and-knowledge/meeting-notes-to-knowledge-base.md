---
title: Meeting notes to knowledge base
slug: meeting-notes-to-knowledge-base
category: research-and-knowledge
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [notes, rag, pii]
updated: 2026-12-14
---

## Problem

Decisions made in meetings are lost in notes nobody reads. An agent turns notes into short entries with decision, owner and date and makes them searchable.

## Users

Small teams and project managers.

## Inputs and tools

Meeting notes as text, a local model, a local vector store and a folder of Markdown entries.

## Build steps

1. Read each notes file and split it by topic
2. Extract decisions, actions, owners and dates in a fixed JSON format
3. Write one Markdown entry per decision with a link to the source
4. Embed the entries into a local index
5. Add a search command that answers with entry links

## Done when

- [ ] A sample meeting yields entries with decision, owner and date
- [ ] A search for a past decision returns its entry
- [ ] Entries without an owner are listed for follow-up

## Risks

Notes can hold personal opinions and HR matters. Keep the store on the local disk with the same access as the notes, and let people mark notes as private.
