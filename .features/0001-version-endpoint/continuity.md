---
id: CONT-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: continuity
schema_version: 2
# status: active | completed | abandoned | superseded
# Detection treats completed/abandoned/superseded as inactive — set explicitly
# when a feature is replaced (add `superseded_by:`) or dropped.
status: completed
created: 2026-12-19
updated: 2026-12-20
related:
  brief: BRIEF-0001
  spec: SPEC-0001
  research: RESEARCH-0001
  plan: PLAN-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  knowledge: KB-0001
tags: []
---

# Continuity: Version Endpoint

## Goal

GET /version returns the service version

## Constraints / Assumptions

- Stdlib only; tests run with plain `python3 -m pytest`; version single-sourced in pyproject.toml.

## Key Decisions

- AD-001 version read once at import; AD-002 module-relative path; AD-003 no method check; AD-004 Content-Type test captures headers locally (call() untouched).

## State

<!-- SDD-AUTO-START -->
### Done

- Phase: review
- Tasks: 2 completed, 0 in-progress, 0 pending, 0 blocked
- T-001: Serve `GET /version` from pyproject.toml
- T-002: Full-suite regression gate

### Now

- Current task: none

### Next

- No pending tasks.

### Working Set

- None listed.
<!-- SDD-AUTO-END -->

## Open Questions

<!-- Unresolved questions blocking or influencing work -->

## Reasoning State

### Active Assumptions

<!-- Assumptions you are currently relying on; remove or revise when disproven -->

### Open Ambiguity

<!-- Ambiguities that still need clarification or evidence -->

### Current Blocker

- Review verdict pending the sdd-quality-reviewer result (spec reviewer: PASS, no findings).

### Next Verification Target

<!-- The next command, AC, or evidence check that should run before calling work done -->

### Active Scope Boundary

<!-- What is intentionally in scope for the current task and what is explicitly out -->

## Session End (2026-12-20T06:13:06)

- Reason: other
- Phase: plan
- Current task: none
- Tasks: 0 completed, 0 in-progress, 0 pending, 0 blocked

### Recent Observations

- [2026-12-19] Feature initialized — entering Brief phase
- [2026-12-20] Research: re-verified the draft facts against app/main.py, pyproject.toml, tests/test_main.py and added line citations. New: `call()` drops headers (AC-003 needs header capture); `importlib.metadata` cannot be used because the package is not installed. Baseline pytest: 2 passed.
- [2026-12-20] `sdd advise research` printed "No findings", but its `claude -p` subprocess failed, so the rubric did not actually run.

## Session End (2026-12-20T06:13:06)

- Reason: other
- Phase: plan
- Current task: none
- Tasks: 0 completed, 0 in-progress, 0 pending, 0 blocked

### Recent Observations

- [2026-12-19] Feature initialized — entering Brief phase
- [2026-12-20] Research: re-verified the draft facts against app/main.py, pyproject.toml, tests/test_main.py and added line citations. New: `call()` drops headers (AC-003 needs header capture); `importlib.metadata` cannot be used because the package is not installed. Baseline pytest: 2 passed.
- [2026-12-20] `sdd advise research` printed "No findings", but its `claude -p` subprocess failed, so the rubric did not actually run.
