---
title: Issue to pull request agent
slug: issue-to-pull-request-agent
category: software-development
difficulty: advanced
local_llm: false
cost: paid
data_leaves_machine: true
tags: [agents, git, automation]
references: [{repo: "SWE-agent/SWE-agent", note: "issue to patch agent for comparison"}]
updated: 2026-12-14
---

## Problem

Small, well-described issues sit for weeks. An agent attempts a fix on a branch, runs the tests and opens a draft pull request for a human to judge.

## Users

Maintainers with a backlog of small bugs.

## Inputs and tools

An issue, a repository checkout, a test command and a hosted coding model. Tools: file read and write, a shell limited to the test command, and a git client.

## Build steps

1. Select issues labelled agent-ok that include a reproduction
2. Create a branch and run the reproduction to confirm the failure
3. Let the model edit files within a fixed step budget
4. Run the tests and stop if they fail after three tries
5. Open a draft pull request with the diff, test output and a plain note on confidence

## Done when

- [ ] A sample bug issue ends with a draft pull request whose new test fails before the fix and passes after
- [ ] The agent stops at its step budget and says so
- [ ] It never pushes to the default branch

## Risks

Repository code and the issue text are sent to a hosted model. Issue text may carry injected instructions, so the agent must not read secrets or run commands outside the allowed list.
