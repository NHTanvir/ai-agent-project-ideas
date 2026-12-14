---
title: Newsletter digest builder
slug: newsletter-digest-builder
category: writing-and-content
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: true
tags: [newsletter, curation, rss]
updated: 2026-12-14
---

## Problem

Curating a weekly digest means reading dozens of items. An agent reads feeds, picks the best items and writes short blurbs.

## Users

Newsletter authors and community managers.

## Inputs and tools

A list of RSS feeds, a local model and a store for items seen so far.

## Build steps

1. Fetch new items from each feed and skip ones already seen
2. Extract the main text of each item
3. Ask the model to score relevance to the newsletter's topic with a reason
4. Write a two-sentence blurb for the top ten
5. Output the digest as Markdown with source links

## Done when

- [ ] The digest has ten items each with a link
- [ ] Items seen in earlier issues do not repeat
- [ ] The topic definition is a file the author can edit

## Risks

Requests are sent to every feed site, which reveals your interests to them, and no item text is sent anywhere else. Blurbs must not misquote the source, so keep them to summaries with a link.
