---
title: Cron job doctor
slug: cron-job-doctor
category: devops-and-automation
difficulty: beginner
local_llm: true
cost: free
data_leaves_machine: false
tags: [cron, debugging]
updated: 2026-12-14
---

## Problem

Cron jobs fail silently. An agent reads a crontab and the job logs and explains why a job did not run or fail.

## Users

Developers and sysadmins with scheduled scripts.

## Inputs and tools

A crontab, a job script, the system log and a local model.

## Build steps

1. Parse each cron line into schedule, user and command
2. Compute the next five run times in code
3. Check that the command path exists and is executable
4. Read the last log lines for the job
5. Ask the model for the likely reason a run failed

## Done when

- [ ] Next run times come from code
- [ ] A missing path is reported before the model is asked
- [ ] The report never edits the crontab

## Risks

Cron commands often hold passwords in arguments, so mask them. Do not let the agent change the crontab.
