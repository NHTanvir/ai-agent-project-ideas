---
title: Receipt organizer
slug: receipt-organizer
category: personal-productivity
difficulty: intermediate
local_llm: true
cost: free
data_leaves_machine: false
tags: [receipts, ocr, money, pii]
updated: 2026-12-14
---

## Problem

Receipts pile up as photos and PDFs before tax time. An agent reads them, extracts the vendor, date and amount and files them.

## Users

Freelancers and small business owners.

## Inputs and tools

Receipt images and PDFs, a local OCR tool, a local model and a folder structure for filing.

## Build steps

1. Run OCR on each file
2. Ask the model to extract vendor, date, total, tax and currency into JSON
3. Validate the date and that the total is a number
4. Rename and move the file to a year and month folder
5. Append a row to a CSV ledger and mark low-confidence rows for review

## Done when

- [ ] A batch of 20 receipts creates 20 ledger rows
- [ ] Rows with failed validation are marked for review
- [ ] Original files are kept unchanged in an archive folder

## Risks

Receipts show purchases and sometimes card digits. Process locally, keep the archive private and have an accountant check totals before filing.
