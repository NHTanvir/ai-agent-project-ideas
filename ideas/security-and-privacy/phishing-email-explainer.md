---
title: Phishing email explainer
slug: phishing-email-explainer
category: security-and-privacy
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [phishing, email, pii]
updated: 2026-12-14
---

## Problem

People cannot tell if a message is phishing. An agent lists the warning signs in an email and what to do.

## Users

Employees and family members who forward suspicious mail.

## Inputs and tools

A raw email with headers and a local model. Tools: a header parser and a link extractor.

## Build steps

1. Parse sender, reply-to and authentication results from the headers
2. Extract all links and show the real domains
3. Ask the model to list wording tricks such as urgency and unusual requests
4. Combine into a risk note with the reasons
5. Print clear next steps such as do not click and report to IT

## Done when

- [ ] A sample phishing email is rated high risk with reasons
- [ ] A normal newsletter is rated low
- [ ] The agent never opens links

## Risks

A clean result does not mean an email is safe, so say so in every report. Emails hold private data, so analyse locally and never fetch the links automatically.
