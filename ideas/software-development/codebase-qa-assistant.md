---
title: Codebase Q&A assistant
slug: codebase-qa-assistant
category: software-development
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [rag, code-search]
references: [{repo: "Aider-AI/aider", note: "repository map approach to code context"}]
updated: 2026-12-14
---

## Problem

New team members ask where things happen in a large repository. An agent answers with file paths and short quotes from the code.

## Users

Developers onboarding to a codebase.

## Inputs and tools

A repository, an embedding model, a local vector store and a local chat model. Tools: a code chunker, vector search and a file reader.

## Build steps

1. Chunk source files by function or class with path and line metadata
2. Embed the chunks and store them locally
3. Retrieve the top chunks for a question plus the file's imports
4. Ask the model to answer only from the retrieved code and cite paths
5. Refuse and say so when nothing relevant is retrieved

## Done when

- [ ] Ten sample questions get answers with a correct file path
- [ ] An unanswerable question gets a refusal
- [ ] Re-indexing after a commit updates only changed files

## Risks

The index holds the full source, so keep it on the local disk and out of the repository.
