---
title: Forecasting sanity checker
slug: forecasting-sanity-checker
category: data-and-analytics
difficulty: advanced
local_llm: true
cost: free
data_leaves_machine: false
tags: [statistics, forecasting]
updated: 2026-12-14
---

## Problem

Forecasts are shared with no check for leakage, seasonality or a naive baseline. An agent runs standard checks and reports where a forecast is weaker than a simple rule.

## Users

Analysts who build or consume forecasts.

## Inputs and tools

A time series, a forecast file, a local model and a Python script with a naive and a seasonal-naive baseline.

## Build steps

1. Load the actuals and the forecast and align them by date
2. Compute error against naive and seasonal-naive baselines
3. Check for look-ahead by comparing forecast issue dates to actual dates
4. Check bias and error by period
5. Ask the model to write the findings as a one-page review with the numbers

## Done when

- [ ] A forecast that loses to the naive baseline is reported as such
- [ ] A forecast using future data is flagged
- [ ] Each claim in the review cites a computed metric

## Risks

Metrics can be gamed by the period chosen. Show results for more than one window and let the user pick the metric.
