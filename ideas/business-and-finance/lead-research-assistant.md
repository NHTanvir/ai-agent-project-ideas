---
title: Lead research assistant
slug: lead-research-assistant
category: business-and-finance
difficulty: intermediate
local_llm: false
cost: low
data_leaves_machine: true
tags: [sales, research, pii]
updated: 2026-12-14
---

## Problem

Preparing for an outreach call means reading company pages and news. An agent builds a short profile from public sources before the call.

## Users

Sales development reps and founders.

## Inputs and tools

A company name and website, a search API, a page fetcher and a hosted model.

## Build steps

1. Fetch the company's about, product and news pages
2. Search for recent news with the company name
3. Ask the model to list what they do, size signals and recent events with links
4. Mark any claim without a source as unverified
5. Output a one-page profile

## Done when

- [ ] Every fact has a source link
- [ ] Unverified claims are marked
- [ ] The profile uses company information only and no personal social media

## Risks

Company names and queries are sent to external services. Do not collect personal data about individuals beyond business roles, and follow marketing and privacy rules in your region.
