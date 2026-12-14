---
title: Personal notes search
slug: personal-notes-search
category: research-and-knowledge
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [rag, notes]
references: [{repo: "chroma-core/chroma", note: "local vector database"}]
updated: 2026-12-14
---

## Problem

Years of notes are impossible to search by keyword alone. An agent indexes them locally and answers questions with links to the right note.

## Users

People who keep notes in Markdown or text files.

## Inputs and tools

A folder of notes, a local embedding model, a local vector store and a local chat model.

## Build steps

1. Walk the folder and split each note by heading
2. Embed the chunks and save the index to disk
3. Retrieve the top chunks for a question
4. Ask the model to answer only from them and list the note paths
5. Re-index only notes whose modified time changed

## Done when

- [ ] A question about an old note returns that note's path
- [ ] An unrelated question gets a no-answer reply
- [ ] Updating one note re-embeds only that note

## Risks

The index copies note content, so keep it inside the same private folder. Retrieval can miss a note, so do not treat no result as proof it is absent.
