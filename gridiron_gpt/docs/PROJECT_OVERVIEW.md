# GridironGPT Project Overview

## Vision

GridironGPT is a fantasy-football intelligence platform powered by **Gridiron Cortex**. It converts NFL news, structured football evidence, market context, historical production, projections, and live draft state into explainable player intelligence and fantasy decision support.

GridironGPT is the football product layer. Cortex owns reusable intelligence and reasoning; GridironGPT owns football-specific ingestion, fantasy workflows, draft state, presentation, and commissioner features.

## Fantasy Ranking and Draft Pipeline

```text
Historical production ─┐
Current ADP / market ───┤
Recent role / usage ────┤
Cortex intelligence ────┤→ weighted production ranking
Availability ────────────┤
Projected production ────┘
                         ↓
                frozen draft board
                         ↓
          tiers / value / explanations
                         ↓
                 Draft Assistant
             ┌────────┼────────┐
             ↓        ↓        ↓
      Best Available  Best Value  Best Fit Right Now
```

Projected production is active in the production ranking model at its configured weight. The live advisory layers consume that authoritative board rather than rewriting it.

## Live Draft Assistant

`DraftBoardState` tracks ordered picks plus **My Team** vs. **Other Team** ownership. `FantasyDraftPoolService` removes drafted players while preserving board order. `FantasyRosterNeedsService` and `FantasyRosterAdviceService` evaluate the user's roster separately from league availability.

**Best Fit Right Now** is now implemented as a separate advisory service and presentation view. It blends production ranking quality with modest roster-need and Draft Value context, then provides a concise explanation. The service reads `ranking_score` but never mutates it.

Current live behavior includes:
- Mark drafted players or assign picks to **My Team**.
- Undo, restore, and reset draft state.
- Remove drafted players from Best Available, Best Value, and Best Fit candidate pools.
- Preserve the frozen production ranking order.
- Track starter-oriented QB/RB/WR/TE roster needs.
- Display roster-need badges.
- Display **Best Fit Right Now** recommendations that respond to My Team composition.

## Major Capabilities

### Football Intelligence
- Multi-source ingestion and normalization.
- Entity resolution, signal interpretation, relationship propagation, and multidimensional scorecards.
- Persistent recommendations, confidence, evidence, explanations, trends, and decision history.

### Fantasy Decision Support
- Integrated production rankings with ADP, role, Cortex, availability, and projections.
- Position ranks, tiers, and Draft Value.
- Best Available and Best Value.
- Live draft-state and My Team ownership.
- Roster-needs advisory context.
- Best Fit Right Now advisory recommendations.
- Excel and PDF ranking exports.

### Persistence and Replay
- Correlated Cortex event history.
- JSON/JSONL repository-backed persistence.
- Persistent player scorecards.
- Replay of prior decisions after process restart.

### Commissioner Suite
- Configurable league settings, teams/divisions, schedules, rivalry/balance constraints, exports, playoffs, draft workflows, league history, and commissioner insights.

## Design Principles

1. Cortex owns reusable intelligence; GridironGPT owns football product behavior.
2. Evidence and provenance come before conclusions.
3. Presentation must not become a second production scoring engine.
4. Missing evidence is not negative evidence.
5. Draft-state context remains separate from production player ranking.
6. Contextual advice may reorder an advisory view without silently rewriting the authoritative board.
7. Important decisions should be explainable and replayable.
8. Infrastructure remains replaceable behind contracts.
9. The full regression suite defines the protected development boundary.

## Quality Baseline

Current verified full-suite checkpoint:

```text
878 passed
```

This checkpoint includes Best Fit service tests, Best Fit view-model tests, live Draft Assistant integration, roster-aware behavior, and the previously protected production ranking/draft functionality.

## Current Development Direction

The next Draft Assistant milestone is **positional scarcity / tier-drop awareness**: quantify how much worse the next realistic option at a position becomes if the user waits. Scarcity remains advisory-only and will be tested independently before it influences Best Fit explanations or fit scoring.

## Phase 5 - Final Capstone Delivery (2026-11-28)

### Objectives
- Deliver a functional, portable DFS research application.
- Support offline operation on Windows.
- Demonstrate historical machine learning predictions.
- Demonstrate constrained DraftKings lineup optimization.
- Preserve human-in-the-loop lineup approval.
- Prepare final technical documentation and presentation.

### Completed Milestones
- Created isolated phase05-final development branch.
- Established portable Python 3.12.9 Windows runtime.
- Installed isolated application dependencies.
- Validated native Windows execution.
- Created double-click application launcher.
- Passed offline DFS functionality testing.
- Generated 355 historical player predictions.
- Resolved 21 Windows-incompatible symbolic links.
- Excluded one broken embeddings link from portable package.
- Successfully copied portable package with zero failures.
- Confirmed application startup from relocated directory.

### Remaining Deliverables
- Complete relocated functional regression testing.
- Complete final automated testing.
- Verify USB execution and classroom compatibility.
- Complete user guide and technical report.
- Prepare presentation and backup demonstration.
- Rehearse live presentation.
- Package final submission.

### Important Dates
- Live presentation: December 4, 2026.
- Final submission: December 5, 2026, 11:59 PM.

### Scope and Limitations
- Synthetic slate data is intended for research and demonstration.
- Historical predictions are not live forecasts.
- FanDuel integration remains outside the validated scope.
- Classroom computer compatibility remains unverified.
- Unrelated functionality affected by the excluded embeddings
  link has not been fully evaluated.

### Phase 5 Automated Regression Validation (2026-11-28)

A dedicated Python 3.13.5 virtual environment was created for
Phase 5 development and testing.

Final combined regression results:

- Focused DFS tests: 13 passed.
- Broader application tests: 1,014 passed.
- Combined results: 1,027 passed, zero failures.
- Combined execution time: 19.20 seconds.
- Test pass rate: 100% of executed tests.
- Dependency integrity: passed.
- Revised dependency resolution dry run: passed.

Missing dependency declarations were identified and corrected.
No application source code changes were required to achieve
the successful regression results.

Validation limitations:

- One non-blocking Starlette deprecation warning remains.
- tests/test_profile_builder.py remains excluded due to an
  external phredenv dependency.
- Revised dependency resolution was validated through a dry run,
  not a separate clean installation.
- Physical USB and classroom computer compatibility remain
  unverified.


## Phase 5 Security Review - November 29, 2026

- Completed portable application security review.
- Removed two potentially sensitive hardcoded Slack webhooks.
- Sanitized both active Windows distributions.
- Removed obsolete Windows test package.
- Passed 1,027 automated regression tests.
- Scanned 30,938 portable distribution files.
- No recognized credential patterns found in application files.


## Phase 5 Final Application Validation - December 1, 2026

- Relocated Windows application successfully validated.
- Synthetic DraftKings lineup workflow passed.
- Player locking and exclusion passed.
- Salary cap and roster constraints passed.
- Human approval and CSV export passed.
- Historical Random Forest pipeline generated 355 predictions.
- Both core workflows successfully operated offline.
- Previously executed automated regression tests: 1,027 passed.


## Phase 5 Final Delivery Preparation - December 4, 2026

- Completed final technical report.
- Completed application user guide.
- Completed final 13-slide presentation.
- Completed presentation speaker notes.
- Completed backup demonstration presentation.
- Captured eight application demonstration screenshots.
- Preserved historical projection and optimized lineup CSV exports.
- Validated physical USB application startup following DLL repair.
- Completed portable package root README.
- Final submission package preparation remains in progress.
