---
title: SQL question answerer
slug: sql-question-answerer
category: data-and-analytics
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [sql, text-to-sql]
updated: 2026-12-14
---

## Problem

Business users wait days for simple queries. An agent turns a question into read-only SQL, runs it and explains the result.

## Users

Analysts and product managers with database access.

## Inputs and tools

A database schema, a few example queries, a local code model and a read-only database connection. Tools: a schema reader and a query runner with a row limit.

## Build steps

1. Export table and column names with short descriptions
2. Prompt the model with the schema and the question
3. Parse the SQL and reject anything that is not a single SELECT
4. Run it with a timeout and a row limit on a read-only user
5. Show the SQL, the rows and a two-sentence explanation

## Done when

- [ ] Twenty sample questions produce a correct query for at least fifteen
- [ ] An UPDATE or DROP request is refused
- [ ] Every answer shows the exact SQL that ran

## Risks

A wrong query gives a confident wrong number, so always show the SQL. Use a read-only database user and a row limit.
