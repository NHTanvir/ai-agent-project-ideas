---
title: Email triage assistant
slug: email-triage-assistant
category: personal-productivity
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [email, triage, pii]
updated: 2026-12-14
---

## Problem

An inbox hides the three emails that need a reply today. An agent sorts messages into reply today, read later and ignore, with a reason.

## Users

Anyone with a busy personal or work inbox.

## Inputs and tools

Emails fetched through IMAP in read-only mode, a rules file of senders and topics and a local model.

## Build steps

1. Fetch the last 100 unread messages headers and bodies
2. Strip signatures and quoted replies
3. Ask the model for a category and a one-line reason
4. Apply the rules file first so known senders skip the model
5. Print a ranked list and write nothing back to the mailbox

## Done when

- [ ] Each email is listed with a category and a reason
- [ ] Known senders follow the rules file
- [ ] The mailbox is never modified

## Risks

Email holds private and sometimes legal or medical content. Keep the model local, use read-only access and keep logs free of message text. Emails can contain text that tries to command the agent, so it must not act on them.
