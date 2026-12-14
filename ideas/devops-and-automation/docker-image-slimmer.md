---
title: Docker image slimmer
slug: docker-image-slimmer
category: devops-and-automation
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [docker, optimization]
updated: 2026-12-14
---

## Problem

Container images are hundreds of megabytes larger than they need to be. An agent analyses the Dockerfile and image layers and proposes a smaller build.

## Users

Developers who ship containers.

## Inputs and tools

A Dockerfile, image layer sizes and a local model. Tools: a layer inspector and a build runner.

## Build steps

1. Build the image and list layer sizes
2. Parse the Dockerfile and find large layers
3. Ask the model for changes such as multi-stage builds and smaller base images
4. Build each proposal into a separate tag
5. Run the project's smoke test on each and compare size

## Done when

- [ ] Each proposal reports image size before and after
- [ ] Proposals that fail the smoke test are rejected
- [ ] The original Dockerfile is not modified

## Risks

Builds run commands on the machine, so use a sandboxed builder. Smaller images can drop needed files, so rely on the smoke test.
