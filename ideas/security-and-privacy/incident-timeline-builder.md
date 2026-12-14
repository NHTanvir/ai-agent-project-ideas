---
title: Incident timeline builder
slug: incident-timeline-builder
category: security-and-privacy
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [incident-response, timeline]
updated: 2026-12-14
---

## Problem

After an incident someone spends hours stitching logs and chat into a timeline. An agent builds one with sources for every entry.

## Users

Incident responders and on-call engineers.

## Inputs and tools

Alert exports, chat logs, deploy history and a local model.

## Build steps

1. Normalise all timestamps to UTC
2. Merge events from alerts, deploys and chat in time order
3. Ask the model to group them into phases such as detection, mitigation and recovery
4. Keep a source reference on each entry
5. Output a timeline and a list of gaps where the time between events is large

## Done when

- [ ] Every timeline entry cites its source
- [ ] The timeline is sorted in UTC
- [ ] Gaps over ten minutes are listed

## Risks

Chat logs can hold sensitive details and blame. Keep the data local, and review the timeline for accuracy before it is shared outside the team.
