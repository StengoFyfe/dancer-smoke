---
id: RESEARCH-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: research
schema_version: 2
status: completed
phase: research
created: 2026-12-19
updated: 2026-12-20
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

- FC-001 (confirmed fact): routing is a single `app(environ, start_response)` function that dispatches on `PATH_INFO` (`/healthz` → 200, everything else → 404); it does not inspect `REQUEST_METHOD` / Evidence source: app/main.py:18-22
- FC-002 (confirmed fact): JSON responses go through `_json(start_response, status, payload)`, which sets `Content-Type: application/json` and `Content-Length` / Evidence source: app/main.py:12-15
- FC-003 (confirmed fact): the version is declared once, `[project] version = "0.1.0"`, and `name = "dancer-smoke"` / Evidence source: pyproject.toml:1-3
- FC-004 (confirmed fact): tests call the WSGI app directly through a `call(path)` helper that captures only the status (headers are discarded) and decodes the JSON body; pytest config sets `pythonpath = ["."]` and `testpaths = ["tests"]` / Evidence source: tests/test_main.py:6-13, pyproject.toml:7-9
- FC-005 (confirmed fact): the project requires Python >= 3.11 (`tomllib` in stdlib); the local interpreter is 3.12.16 / Evidence source: pyproject.toml:5, `python3 --version`
- FC-006 (confirmed fact): the package is not installed, so `importlib.metadata.version("dancer-smoke")` raises `PackageNotFoundError`; reading `pyproject.toml` with `tomllib` returns `0.1.0` / Evidence source: command output 2026-12-20
- FC-007 (confirmed fact): baseline `python3 -m pytest` passes (2 passed) / Evidence source: command output 2026-12-20
- FC-008 (confirmed fact): the factory verification gate runs `python3 -m pytest` / Evidence source: postbuild.verify:6-10

## Hypotheses

- HY-001: Method handling should follow `/healthz` (no method check), since the spec's Non-Goals exclude "other HTTP methods" rather than requiring a 405. Plan should confirm; it does not change any AC.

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
- `tomllib.load()` needs a binary file handle (`open(..., "rb")`) or use `tomllib.loads(path.read_text())`.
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

- `python3 -m pytest` runs `tests/test_main.py`; existing tests cover `/healthz` and the 404 path. The new tests read `pyproject.toml` with `tomllib` to compare the version (AC-002) and need header capture for AC-003 — the existing `call()` helper drops headers (tests/test_main.py:9-10), so either extend it without breaking the two existing assertions or capture headers in the new test.

## Prior Art

- The `/healthz` route is the pattern to follow.

## System Context

- Single-module service; no other callers.

## Risks & Concerns

- Reading `pyproject.toml` relative to the CWD would break when the service starts from another directory — resolve it relative to the module file.
- Reading `pyproject.toml` at runtime couples the service to the source tree layout; an installed wheel would not ship it. Acceptable here: the service is only run from the repo (README.md:3-4) and `importlib.metadata` is not usable because the package is not installed (FC-006).
- Plan decision pending: read the version at import time vs. per request (import time fails fast; per request picks up edits without restart).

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
