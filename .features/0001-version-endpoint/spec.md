---
id: SPEC-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: spec
schema_version: 2
status: completed
phase: design
created: 2026-12-19
updated: 2026-12-19
source: BRIEF-0001
links: {"derived_from":["BRIEF-0001"],"informed_by":[],"supersedes":[]}
based_on: {"BRIEF-0001":"sha256:12aa90bde724b2d426101a60b52232690d6071550a4324a3719a52e34535a7d9"}
related:
  brief: BRIEF-0001
  research: RESEARCH-0001
  plan: PLAN-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
  knowledge: KB-0001
tags: []
---

# Spec: Version Endpoint

## Problem

A caller of dancer-smoke cannot find out which version of the service is
running; the only endpoint, `/healthz`, reports liveness but not the version.

## Solution

Add a read-only `GET /version` endpoint that returns the service name and the
version declared in `pyproject.toml` as JSON.

## User Stories

- US-01: As an operator, I want to ask the running service for its version, so
  that I can confirm which build is live without access to the host.

## Functional Requirements

- FR-001: `GET /version` responds with status `200 OK` and a JSON body
  `{"name": "dancer-smoke", "version": "<version>"}`.
- FR-002: `<version>` equals the `[project] version` value in `pyproject.toml`;
  the version string is not hard-coded a second time.
- FR-003: The response carries `Content-Type: application/json`.
- FR-004: `/healthz` and the 404 behaviour for unknown paths are unchanged.

## Acceptance Criteria

- [ ] AC-001: Given the service, when `GET /version` is called, then the status is `200 OK` and the JSON body has exactly the keys `name` and `version` with `name == "dancer-smoke"`.
- [ ] AC-002: Given `pyproject.toml` declares version `X`, when `GET /version` is called, then `version == X` (a test reads `pyproject.toml` and compares).
- [ ] AC-003: Given the service, when `GET /version` is called, then the `Content-Type` header is `application/json`.
- [ ] AC-004: Given the existing test suite, when `python3 -m pytest` runs, then all tests pass, including the unchanged `/healthz` and 404 tests.

## Non-Goals

- No build metadata (git SHA, build time), no authentication, no other HTTP methods.

## Constraints

- Standard library only (Python >= 3.11, `tomllib` is available); no new dependencies.
- Tests run with plain `python3 -m pytest` and need no network.

## Open Questions

- [x] OQ-001: Version source — resolved in the brief: `pyproject.toml`.
