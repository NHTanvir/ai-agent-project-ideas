---
title: Flaky test investigator
slug: flaky-test-investigator
category: software-development
difficulty: advanced
local_llm: false
cost: paid
data_leaves_machine: true
tags: [testing, ci]
updated: 2026-12-14
---

## Problem

A test fails one run in twenty and nobody has time to find out why. An agent compares passing and failing runs to propose causes.

## Users

Teams with a large CI suite and a flaky-test backlog.

## Inputs and tools

CI logs for passing and failing runs of the same test, test source and a strong hosted model. Tools: a CI log fetcher and a test re-runner.

## Build steps

1. Collect the last 50 runs of the test with outcome and log
2. Re-run the test 30 times locally to measure the failure rate
3. Diff failing logs against passing logs for timing and order clues
4. Ask the model for ranked hypotheses such as shared state, time or network
5. Re-run with each hypothesis applied and keep the one that removes failures

## Done when

- [ ] The agent reports a failure rate with a count of runs
- [ ] A seeded flaky test is traced to its true cause
- [ ] Every hypothesis lists the experiment that tested it

## Risks

Logs are sent to a hosted model and may hold tokens, user data or internal hostnames. Redact them before sending and check the provider's retention terms.
