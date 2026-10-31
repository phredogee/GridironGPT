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

### Daily Fantasy Sports (DFS) Capstone

The DFS capstone extends GridironGPT with DraftKings and FanDuel daily fantasy football workflows while preserving the existing season-long fantasy platform.

The extension includes:

* Historical NFL player-week datasets covering the 2020–2025 regular seasons.
* Machine-learning player projections and historical performance analysis.
* DraftKings and FanDuel salary-cap and roster-rule support.
* DFS lineup optimization with player locking and exclusion controls.
* A Streamlit demonstration dashboard supporting slate imports, lineup review, and human approval.
* Separate experimental DraftKings projection models and historical scoring analysis.

**Version 9 development:** A DraftKings-style historical scoring proxy and three bonus-frequency features have been implemented and validated. Two DraftKings-specific Random Forest experiments have been completed.

The current DraftKings proxy model achieved a 2024 validation MAE of 4.7717 and RMSE of 6.5887.

The existing tuned PPR model remains competitive when evaluated against the same DraftKings proxy target. No Version 9 model has demonstrated a meaningful overall accuracy improvement.

DraftKings-specific models remain experimental and are not yet integrated into the production dashboard.

Historical proxy scores are not verified official DraftKings fantasy-point totals. Missing scoring components and additional model validation remain outstanding.

The DFS extension must not modify the authoritative season-long production ranking or compromise existing draft, waiver, roster, or commissioner functionality.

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

Last recorded full-suite regression checkpoint:

```text
990 passed
```

This checkpoint was recorded on August 27, 2026, and covers the existing production fantasy platform, including ranking intelligence, live draft state, roster-aware recommendations, Best Fit, positional scarcity, Pick Timing, and Wait Risk.

The Version 9 DFS scoring tests were subsequently run separately, with four passing tests.

A new full-suite regression run is required before claiming that the complete application remains validated following Version 9 development.

## Current Development Direction

GridironGPT development currently includes two parallel workstreams.

### Season-Long Fantasy Platform

Maintain the established production ranking architecture, Cortex intelligence integration, Draft Assistant, roster-aware recommendations, positional scarcity, Pick Timing, Wait Risk, and commissioner functionality.

Future improvements must preserve the authoritative ranking boundary and existing regression coverage.

### DFS Capstone — Version 9

The immediate development priorities are:

1. Investigate discrepancies between reconstructed fantasy scoring and nflverse PPR values.
2. Improve the historical DraftKings scoring target, particularly missing fumble-related and conversion statistics.
3. Complete feature-availability and data-leakage verification.
4. Confirm the independence of the reserved 2025 evaluation season.
5. Conduct final model evaluation and select an appropriate projection approach.
6. Integrate a validated model into the DFS dashboard without modifying the season-long production ranking system.

The current Version 9 baseline is the DraftKings proxy Random Forest. The bonus-feature experiment is retained for comparison but is not selected for integration.

Model predictions remain advisory. Final DFS lineup decisions require human review and approval.
