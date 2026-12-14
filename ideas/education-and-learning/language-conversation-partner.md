---
title: Language conversation partner
slug: language-conversation-partner
category: education-and-learning
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [language-learning, speech]
updated: 2026-12-14
---

## Problem

Language learners lack someone to practise with. An agent holds a conversation at the learner's level and corrects mistakes afterwards.

## Users

Language learners.

## Inputs and tools

A target language and level, optional speech-to-text and a local model.

## Build steps

1. Set the language, level and a topic list
2. Hold a short conversation in the target language
3. Keep corrections until the end of each turn set
4. Store mistakes in a file with categories
5. Create a practice list from the most frequent mistakes

## Done when

- [ ] Replies stay at the chosen level
- [ ] Corrections come after the conversation, not during it
- [ ] The mistake file groups errors by type

## Risks

Models make mistakes in less common languages and may teach unnatural phrasing. Check key points with a native speaker or a dictionary.
