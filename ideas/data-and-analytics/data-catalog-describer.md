---
title: Data catalog describer
slug: data-catalog-describer
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [metadata, documentation]
updated: 2026-12-14
---

## Problem

Data catalogs have tables with no descriptions. An agent drafts table and column descriptions from schema, sample values and the queries that use them.

## Users

Data teams who maintain a warehouse.

## Inputs and tools

Table schemas, query history, sample values and a local model. Tools: a schema reader and a query-log parser.

## Build steps

1. Export schemas and the most common queries per table
2. Build a prompt per table with names, types and sample values
3. Ask for a table summary and a description per column
4. Mark each description as confident or guessed
5. Write drafts to a review file for the table owner

## Done when

- [ ] Every table in a sample schema has a draft description
- [ ] Guessed descriptions are marked
- [ ] Drafts are not written to the catalog until approved

## Risks

Wrong descriptions mislead everyone who trusts the catalog. Keep owners in the loop and show which descriptions are drafts.
