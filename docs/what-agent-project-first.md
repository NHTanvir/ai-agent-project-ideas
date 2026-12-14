# What AI agent project should I build first?

Build something small, local and easy to check. The first project should teach you three things: getting structured output from a model, giving it only the data it needs, and checking its work with code.

## A good first project

- Reads one kind of input (a file, a diff, a CSV) and produces one kind of output.
- Runs with a local model, so it costs nothing and your data stays on your machine.
- Has a "done when" list you can test without asking anyone.
- Cannot change anything outside a folder you control.

## Where to start

Follow [Path 1: Your first agent](../README.md#path-1-your-first-agent-beginner). It starts with [CSV explainer](../ideas/data-and-analytics/csv-explainer.md) and [Commit message writer](../ideas/software-development/commit-message-writer.md), which both work on one local file or diff.

## What to avoid at first

- Ideas that send emails, change calendars or touch money.
- Ideas whose Risks section mentions untrusted web pages or text that could steer the agent.
- Ideas that need a paid model. Filter them out with `ideas.json` (`cost` is `free` or `low`, `local_llm` is `true`).
