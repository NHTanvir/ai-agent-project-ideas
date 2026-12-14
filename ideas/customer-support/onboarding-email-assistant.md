---
title: Onboarding email assistant
slug: onboarding-email-assistant
category: customer-support
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [email, onboarding]
updated: 2026-12-14
---

## Problem

New customers get the same welcome emails whatever they bought. An agent personalises the next step from what the customer did.

## Users

Small SaaS and e-commerce teams.

## Inputs and tools

A customer's plan and recent actions, email templates and a local model.

## Build steps

1. Define three onboarding states such as signed up, first project and inactive
2. Write one template per state with fixed facts
3. Ask the model to adjust only the opening and example lines to the customer's plan
4. Check that links and prices match the template
5. Send drafts to a queue for approval

## Done when

- [ ] Links and prices in drafts match the template exactly
- [ ] A draft is created for each state
- [ ] No email is sent without approval

## Risks

A model can alter prices or links in free text, so the check against the template must run on every draft.
