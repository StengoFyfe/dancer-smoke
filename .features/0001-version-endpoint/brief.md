---
id: BRIEF-0001
feature: "0001-version-endpoint"
title: "Version Endpoint"
type: brief
schema_version: 2
status: completed
phase: brief
created: 2026-12-19
updated: 2026-12-19
related:
  spec: SPEC-0001
  research: RESEARCH-0001
  plan: PLAN-0001
  tasks: TASKS-0001
  review: REVIEW-0001
  scratchpad: SCRATCH-0001
  continuity: CONT-0001
  knowledge: KB-0001
tags: []
---

# Brief: Version Endpoint

<!-- =====================================================================
LEAN BRIEF INSTRUCTIONS (read before filling)

Posture: intent-extraction, not interview.
1. Gather context FIRST — read CLAUDE.md, .features/INDEX.md, recent feature briefs,
   and 1–2 scoped repo files relevant to this feature. Don't ask before inspecting.
2. Propose ideas or draft inferable sections (Problem, Context, Constraints) from
   inference. Label inferred content with source: <!-- inferred from CLAUDE.md -->
3. Ask only intent-level questions (Motivation, Vision). Soft cap ~3 questions total.
4. Forbidden question types:
   - Research/plan-phase questions (what files to touch, what data flows look like)
   - Code-logic questions (how to implement)
   - Anything answerable by inspecting CLAUDE.md / INDEX.md / scoped repo files
5. Every question MUST come paired with a **Recommended**: line carrying a proposed
   answer or idea — the user should be able to confirm/redirect quickly.
6. All 5 sections below are required, but Problem / Context / Constraints are usually
   fillable by interpretation. Don't ask one question per section.
===================================================================== -->

## Short Description

GET /version returns the service version

## Long Description

The service gets a read-only `/version` endpoint that reports which version of
dancer-smoke is running, taken from the single version source the project
already has (`pyproject.toml`).

## Motivation

Operators and smoke checks need to see which build of the service answers a
request. Today the only endpoint is `/healthz`, which says "up" but not "which
version". A version endpoint is the smallest useful, externally verifiable
feature for this repository. <!-- source: repo README + app/main.py -->

## Problem

Whoever calls the service (a person with curl, a deploy check) cannot tell
which version is live without access to the source tree or the host.
<!-- inferred from app/main.py: only /healthz exists -->

## Vision

`GET /version` answers with JSON containing the service name and its version,
the same version string that `pyproject.toml` declares, so there is exactly one
place to bump it. Unknown paths keep answering 404 as before.

## Context

- Stdlib-only WSGI app in `app/main.py`, tests in `tests/` run with
  `python3 -m pytest`, no third-party dependencies. <!-- source: README.md, pyproject.toml -->
- The version is declared once, in `pyproject.toml` (`[project] version`).

## Constraints

- No new runtime or test dependencies (stdlib only; Python >= 3.11).
- Existing behaviour of `/healthz` and of the 404 path stays unchanged.
- The version must not be duplicated as a second hard-coded literal.

## Q&A Record

### Q1: Which version source counts?

**Recommended:** `pyproject.toml` `[project] version`, because it already exists
and is the only declared version.

**Answer:** Accepted — `pyproject.toml` is the single source of truth.
