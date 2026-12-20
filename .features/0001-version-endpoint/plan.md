---
id: PLAN-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: plan
schema_version: 2
status: completed
phase: plan
created: 2026-12-20
updated: 2026-12-20
source: RESEARCH-0001
links: {"derived_from":["RESEARCH-0001"],"informed_by":[],"supersedes":[]}
based_on: {"SPEC-0001":"sha256:a318be1b7eeba89aa786023707d663af657eb9779bd119d6bbc897fb25534474","RESEARCH-0001":"sha256:9810d5d2e91f7f4dd0fb1e050f11a8334ad52c85deb89b1f3ef3fd24f2dcd7df"}
related:
  brief: BRIEF-0001
  spec: SPEC-0001
  research: RESEARCH-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
  knowledge: KB-0001
tags: []
---

# Plan: Version Endpoint

## Research Findings

- Routing is one `app()` function dispatching on `PATH_INFO`; JSON responses go through `_json()`, which already sets `Content-Type: application/json` (RESEARCH-0001 FC-001, FC-002; app/main.py:12-22).
- The version is declared once in `pyproject.toml` (`0.1.0`); `importlib.metadata` is unusable because the package is not installed, so the source must be `pyproject.toml` via stdlib `tomllib` (FC-003, FC-005, FC-006).
- The test helper `call()` discards headers, so AC-003 needs header capture (FC-004).
- Baseline: `python3 -m pytest` → 2 passed (FC-007).

## Architectural Decisions

- AD-001: Read the version once at import time
  - **Decision**: A module-level constant `VERSION` is loaded with `tomllib` from `pyproject.toml` when `app.main` is imported.
  - **Rationale**: Simplest option. The version changes only with a new build/restart, and a missing or broken file fails at startup instead of on the first request.
  - **Alternatives considered**: Per-request read — rejected, it adds file I/O to every call for a value that is static at runtime.
- AD-002: Resolve `pyproject.toml` relative to the module
  - **Decision**: `Path(__file__).resolve().parent.parent / "pyproject.toml"`.
  - **Rationale**: Independent of the CWD the service starts from (research risk).
  - **Alternatives considered**: CWD-relative path — rejected, it breaks when started elsewhere.
- AD-003: No HTTP method check
  - **Decision**: `/version` is matched on path only, like `/healthz` (confirms HY-001).
  - **Rationale**: The spec's Non-Goals exclude other methods; no AC requires a 405, and FR-004 keeps existing behaviour uniform.
  - **Alternatives considered**: 405 for non-GET — rejected, adds behaviour nobody asked for.
- AD-004: Tests capture headers locally
  - **Decision**: The Content-Type test uses its own `start_response` to capture headers; `call()` and the two existing tests stay untouched.
  - **Rationale**: Keeps FR-004 regression tests byte-for-byte unchanged.
  - **Alternatives considered**: Change `call()` to return headers — rejected, it changes the tuple the existing assertions compare against.

## Phases

### PH-01: `/version` endpoint end to end

> Addresses: FR-001, FR-002, FR-003, FR-004
> Acceptance: AC-001, AC-002, AC-003, AC-004

Add the `VERSION` constant and the `/version` branch in `app/main.py`, plus tests in `tests/test_main.py` asserting status, exact body keys, `name`, version equality against `pyproject.toml` read by the test, and the `Content-Type` header. The full suite (including the unchanged `/healthz` and 404 tests) must pass. A single slice: the whole feature is one route.

## Risks & Mitigations

| Risk | Impact | Mitigation |
|:-----|:-------|:-----------|
| `pyproject.toml` not shipped in an installed wheel | Import fails outside the repo | Accepted: the service runs only from the repo (README.md:3-4); fails loudly at import (AD-001) |
| CWD-dependent path | Wrong/missing file when started elsewhere | Module-relative path (AD-002) |
| Test that hard-codes `0.1.0` | Defeats FR-002 | Test reads `pyproject.toml` itself with `tomllib` (AC-002) |

## Open Questions

- [x] OQ-001: Version source — resolved in brief: `pyproject.toml`.
- [x] OQ-002: Method handling — resolved by AD-003.
