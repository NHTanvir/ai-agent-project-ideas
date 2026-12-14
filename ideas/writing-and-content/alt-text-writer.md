---
title: Alt text writer
slug: alt-text-writer
category: writing-and-content
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [accessibility, images]
updated: 2026-12-14
---

## Problem

Many images on a site have no alt text. An agent proposes alt text from the image and its surrounding text.

## Users

Web editors and accessibility maintainers.

## Inputs and tools

Image files, the page text near each image and a local vision model.

## Build steps

1. Find images with missing or empty alt text
2. Collect the nearby heading and paragraph for context
3. Ask the vision model for a short description suited to that context
4. Mark decorative images with empty alt text
5. Write a CSV of image path, current alt and proposed alt

## Done when

- [ ] Every image without alt text gets a proposal
- [ ] Proposals are under 125 characters
- [ ] Nothing is written to the site without review

## Risks

Vision models can misdescribe people and charts. Review each proposal, and describe people only as visible in the image.
