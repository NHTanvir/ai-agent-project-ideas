---
title: Patent prior art scout
slug: patent-prior-art-scout
category: research-and-knowledge
difficulty: advanced
local_llm: false
cost: low
data_leaves_machine: true
tags: [patents, search]
updated: 2026-12-14
---

## Problem

Checking whether an idea already exists needs hours in patent databases. An agent turns an idea into queries and ranks matches by overlap.

## Users

Inventors and small companies doing a first check before talking to a lawyer.

## Inputs and tools

An idea description, a public patent search API, a hosted model and an embedding model.

## Build steps

1. Rewrite the idea as claims-style language and a set of search terms
2. Query a public patent database with the terms
3. Fetch the abstract and first claim of each hit
4. Ask the model to compare each hit to the idea element by element
5. Rank results and list which elements overlap

## Done when

- [ ] Each result shows which idea elements it overlaps
- [ ] The report says it is not legal advice
- [ ] Searches run only against public sources

## Risks

The idea description is sent to external services, so an unfiled invention may be exposed. This is a screening tool and does not replace a patent attorney.
