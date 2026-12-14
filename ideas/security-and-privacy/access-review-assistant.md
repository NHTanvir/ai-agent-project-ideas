---
title: Access review assistant
slug: access-review-assistant
category: security-and-privacy
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [access-control, compliance, pii]
updated: 2026-12-14
---

## Problem

Quarterly access reviews are long lists of people and permissions. An agent flags unusual access and explains why.

## Users

Security and IT teams who run access reviews.

## Inputs and tools

An export of users, roles and last login, a role policy file and a local model.

## Build steps

1. Load users, groups, roles and last-login dates
2. Apply policy rules in code, such as no admin without a justification
3. Flag stale accounts and unusual combinations of roles
4. Ask the model to write a one-line review note for each flag
5. Output a worksheet for reviewers to approve or revoke

## Done when

- [ ] Rule-based flags come from code and not from the model
- [ ] Each flag has a note with the evidence
- [ ] The agent changes no permissions

## Risks

The export lists employees and their access, so keep it local and restrict who sees it. The reviewer decides on every access.
