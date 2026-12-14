---
title: Task extractor from chats
slug: task-extractor-from-chats
category: personal-productivity
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [chat, tasks, pii]
updated: 2026-12-14
---

## Problem

Tasks get lost in chat threads. An agent reads an exported chat and lists the commitments with who, what and when.

## Users

Team members who work across chat apps.

## Inputs and tools

An exported chat file and a local model.

## Build steps

1. Parse the export into messages with sender and time
2. Group messages into windows of about 30
3. Ask the model to list commitments with owner, task and due date
4. Check each task against a quoted message
5. Write a checklist with links to the original message time

## Done when

- [ ] Each task includes the quoted message it came from
- [ ] A thread with no commitments returns an empty list
- [ ] Tasks without an owner are shown in a separate list

## Risks

Chats contain private talk. Process locally and delete the export when done. The model may assign a task to the wrong person, so check quotes.
