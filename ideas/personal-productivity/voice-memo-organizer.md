---
title: Voice memo organizer
slug: voice-memo-organizer
category: personal-productivity
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [audio, transcription, pii]
updated: 2026-12-14
---

## Problem

Voice memos hold ideas that are never found again. An agent transcribes them, titles them and files the ideas by topic.

## Users

People who think out loud on their phone.

## Inputs and tools

Audio files, a local speech-to-text model and a local chat model.

## Build steps

1. Transcribe each memo with a local speech model
2. Ask the model for a title, a summary and tags
3. Extract tasks and ideas into separate lists
4. File the transcript under its main tag
5. Build a searchable index of transcripts

## Done when

- [ ] Each memo has a transcript, a title and tags
- [ ] Tasks extracted are linked to their memo
- [ ] A search for a word finds the memos that contain it

## Risks

Memos may include other people's voices and private details. Transcribe locally and keep audio and text off cloud sync unless you choose it.
