---
id: TASKS-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: tasks
schema_version: 2
status: completed
phase: implement
created: 2026-12-20
updated: 2026-12-20
source: PLAN-0001
links: {"derived_from":["PLAN-0001"],"informed_by":[],"supersedes":[]}
based_on: {"PLAN-0001":"sha256:aa034f637633209802b0201b7de3339262a0b3086707aa29681538316a6629ae"}
related:
  brief: BRIEF-0001
  spec: SPEC-0001
  research: RESEARCH-0001
  plan: PLAN-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
  knowledge: KB-0001
tags: []
---

# Tasks: Version Endpoint

## Approach

- Load the version once at import from `pyproject.toml` (module-relative path, stdlib `tomllib`) and serve it from a new `/version` branch through the existing `_json()` helper.
- Add tests that compare against `pyproject.toml` read in the test itself and capture headers locally, leaving `call()` and the existing tests untouched.
- Finish with the full suite as the regression gate.

## T-001: Serve `GET /version` from pyproject.toml

> Status: completed
> Phase: PH-01
> Implements: ["FR-001", "FR-002", "FR-003"]
> Files: ["app/main.py (modify)", "tests/test_main.py (modify)"]

### Description

Add a module-level `VERSION` read with `tomllib` from `pyproject.toml` (resolved relative to `app/main.py`) and a `/version` branch in `app()` returning `{"name": "dancer-smoke", "version": VERSION}` via `_json()`, with tests for AC-001..AC-003.

### Done When

- `GET /version` returns `200 OK`, body with exactly keys `name`/`version`, `name == "dancer-smoke"`, `version` equal to `pyproject.toml`'s `[project] version`, and `Content-Type: application/json`.
- The version string appears only in `pyproject.toml`.

### Non-Goals

- No method check / 405 (AD-003), no build metadata, no change to `call()` or the existing tests.

### Scope Boundary

- In scope: `app/main.py` (imports, `VERSION` constant, one new branch in `app()`); new test functions in `tests/test_main.py`.
- Out of scope: `_json()`, `/healthz`, 404 branch, `pyproject.toml`, the `__main__` block, existing tests and `call()`.

### Steps

1. Write `test_version_body` (status, exact keys, name, version vs. `tomllib` read of `pyproject.toml`) and `test_version_content_type` (own `start_response` capturing headers); confirm they fail.
2. Import `tomllib` and `pathlib.Path`; define `VERSION` from `Path(__file__).resolve().parent.parent / "pyproject.toml"`.
3. Add `if path == "/version": return _json(start_response, "200 OK", {"name": "dancer-smoke", "version": VERSION})`.
4. Run the verification command.

### Acceptance Criteria

- [x] AC-001 covered by `test_version_body`
- [x] AC-002 covered by `test_version_body` (version read from `pyproject.toml`, not hard-coded)
- [x] AC-003 covered by `test_version_content_type`

### Verification

```bash
python3 -m pytest tests/test_main.py -k version -q
```

## T-002: Full-suite regression gate

> Status: completed
> Phase: PH-01
> Implements: ["FR-004"]
> Files: ["tests/test_main.py (verify only)"]
> Depends-on: ["T-001"]

### Description

Confirm the complete suite passes, including the unchanged `/healthz` and 404 tests, so existing behaviour is preserved.

### Done When

- `python3 -m pytest` passes with 4 tests (2 existing + 2 new) and no failures.

### Non-Goals

- No code or test edits; if anything fails, record it and return to T-001.

### Scope Boundary

- In scope: running the suite.
- Out of scope: any file modification.

### Steps

1. Run the verification command and confirm `test_healthz` and `test_unknown_path_is_404` pass unchanged.

### Acceptance Criteria

- [x] AC-004: `python3 -m pytest` passes, including `/healthz` and 404 tests

### Verification

```bash
python3 -m pytest -q
```
