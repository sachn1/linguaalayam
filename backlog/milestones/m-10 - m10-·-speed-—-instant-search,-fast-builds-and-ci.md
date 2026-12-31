---
id: m-10
title: "M10 · Speed — instant search, fast builds and CI"
creation_key: "68b9ded9-338c-4daa-80a8-e9068fb47a10"
---

## Description

**M10 · Speed** — instant search, fast builds and CI.

**Objective.** Search feels instant, and builds and CI are fast, so changes ship quickly.

**Questions this milestone answers**
- Where does the time go in a production request, a cold start, a Docker build and a GitHub Actions run?
- Which levers pay off: a query cache, int8 quantisation, moving Poetry to uv, smaller images?
- What are realistic targets for search latency, build time and CI time?

**Done when (proposed; the numbers are yours to set)**
- Measured timings exist for each, with targets agreed.
- Each lever is adopted or dropped with a reason, and the targets are met.

Currently one task (TASK-32, the performance and cost audit); more arrive once it shows where the time goes.
