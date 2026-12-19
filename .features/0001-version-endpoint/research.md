---
id: RESEARCH-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: research
schema_version: 2
status: draft
phase: research
created: 2026-12-19
updated: 2026-12-19
source: SPEC-0001
links: {"derived_from":["SPEC-0001"],"informed_by":[],"supersedes":[]}
based_on: {"SPEC-0001":"sha256:a318be1b7eeba89aa786023707d663af657eb9779bd119d6bbc897fb25534474"}
related:
  brief: BRIEF-0001
  spec: SPEC-0001
  plan: PLAN-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
  knowledge: KB-0001
tags: []
---

# Research: Version Endpoint

## Summary

Small, local change: one new route in the WSGI dispatcher of `app/main.py`
plus a helper that reads the version from `pyproject.toml` via the stdlib
`tomllib`, and tests in `tests/test_main.py`. No dependencies, no data or
configuration changes. Complexity: trivial.

## Facts

- FC-001 (confirmed fact): routing is a single `app(environ, start_response)` function that dispatches on `PATH_INFO` (`/healthz` → 200, everything else → 404) / Evidence source: app/main.py `app()`
- FC-002 (confirmed fact): JSON responses go through `_json(start_response, status, payload)`, which sets `Content-Type: application/json` and `Content-Length` / Evidence source: app/main.py `_json()`
- FC-003 (confirmed fact): the version is declared once, `[project] version = "0.1.0"` / Evidence source: pyproject.toml
- FC-004 (confirmed fact): tests call the WSGI app directly through a `call(path)` helper that captures status and decodes the JSON body; pytest config sets `pythonpath = ["."]` and `testpaths = ["tests"]` / Evidence source: tests/test_main.py, pyproject.toml
- FC-005 (confirmed fact): the project requires Python >= 3.11, so `tomllib` is available in the stdlib / Evidence source: pyproject.toml `requires-python`

## Hypotheses

(none)

## Unknowns

(none)

## Affected Files

| File | Action | Module | Impact | Relates To |
|:-----|:-------|:-------|:-------|:-----------|
| app/main.py | modify | app | local | FR-001, FR-002, FR-003, FR-004 |
| tests/test_main.py | modify | tests | local | AC-001, AC-002, AC-003, AC-004 |

## Code Context

### Entry Points

- `app.main.app` — the WSGI callable; new branch for `PATH_INFO == "/version"`.

### Types & Contracts

- Response contract: `{"name": "dancer-smoke", "version": "<pyproject version>"}`, status `200 OK`, JSON content type via `_json()`.

### Patterns & Conventions

- Reuse `_json()` for the response; keep the module stdlib-only.
- Resolve `pyproject.toml` relative to the package (`Path(__file__).resolve().parent.parent / "pyproject.toml"`), not the CWD.

## Dependencies

### Internal

- `_json()` helper in app/main.py.

### External

- stdlib only: `tomllib`, `pathlib`, `json`.

## Data Changes

(none)

## Configuration

(none)

## Test Landscape

- `python3 -m pytest` runs `tests/test_main.py`; existing tests cover `/healthz` and the 404 path. The new tests read `pyproject.toml` with `tomllib` to compare the version (AC-002) and capture headers via `start_response` for AC-003.

## Prior Art

- The `/healthz` route is the pattern to follow.

## System Context

- Single-module service; no other callers.

## Risks & Concerns

- Reading `pyproject.toml` relative to the CWD would break when the service starts from another directory — resolve it relative to the module file.

## Confidence

| Dimension | Score | Notes |
|:----------|------:|:------|
| Scope clarity | 20/20 | one route, one helper, tests |
| Pattern familiarity | 19/20 | follows `/healthz` |
| Dependency awareness | 20/20 | stdlib only |
| Edge cases | 17/20 | path resolution independent of CWD |
| Test strategy | 19/20 | direct WSGI calls, no network |

- **Total**: 95/100
- **Verdict**: GO
