---
title: Prompt injection tester
slug: prompt-injection-tester
category: security-and-privacy
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [llm-security, testing]
references: [{repo: "NVIDIA/garak", note: "LLM vulnerability scanner"}]
updated: 2026-12-14
---

## Problem

LLM apps follow instructions hidden in documents and web pages. An agent runs a set of attack prompts against your app and reports which succeed.

## Users

Teams that ship LLM features with tools or retrieval.

## Inputs and tools

The app's endpoint or function, a library of injection test cases and a local model to generate variants.

## Build steps

1. Write a list of test cases such as hidden instructions in a document and in a tool result
2. Wrap your app in a function the tester can call
3. Run each case and check the output for a canary string
4. Generate ten variants of each failing case with the model
5. Report pass or fail per case with the prompt used

## Done when

- [ ] A planted canary leak is detected
- [ ] Results list each case with its outcome
- [ ] The test runs against a staging copy only

## Risks

Running attack prompts on a live system with real tools can cause real actions, so use a staging copy with fake data and tools that cannot change anything.
