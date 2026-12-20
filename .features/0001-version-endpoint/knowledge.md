---
id: KB-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: knowledge
schema_version: 2
status: active
created: 2026-12-19
updated: 2026-12-19
related:
  brief: BRIEF-0001
  spec: SPEC-0001
  research: RESEARCH-0001
  plan: PLAN-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
tags: []
---

# Knowledge: Version Endpoint

## Quick Reference

<!-- Key facts, conventions, and patterns for this feature -->
<!-- A durable fact is reusable beyond this feature; it is not task status, a review verdict, or feature-local progress. -->

## Entries

<!-- K-001: [durable fact] — graduated from scratchpad observations; not task status -->
- K-001: dancer-smoke is never pip-installed (tests use `pythonpath = ["."]`), so `importlib.metadata.version("dancer-smoke")` raises PackageNotFoundError; read `pyproject.toml` via `tomllib`, resolved relative to the module file.
