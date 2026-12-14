---
title: Reply draft assistant
slug: reply-draft-assistant
category: customer-support
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [email, drafting, pii]
updated: 2026-12-14
---

## Problem

Agents spend most of their time typing similar replies. An agent drafts a reply from the ticket and past good replies, and a person edits and sends.

## Users

Support agents handling repeat questions.

## Inputs and tools

The ticket thread, a library of approved past replies and a local model.

## Build steps

1. Index approved past replies by topic
2. Retrieve the three closest replies for a new ticket
3. Ask the model for a draft that follows the tone guide and uses facts only from the ticket and the replies
4. Highlight any fact in the draft that is not found in the sources
5. Put the draft in the helpdesk as an internal note, never as a sent message

## Done when

- [ ] Drafts appear as internal notes only
- [ ] Facts not found in the sources are highlighted
- [ ] A person must press send

## Risks

The model may promise refunds or dates it cannot keep. Ban commitments in the prompt and review every draft. Ticket content stays on the local machine.
