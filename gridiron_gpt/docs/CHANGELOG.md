# Changelog

## 2026-10-31 — DFS Version 9: DraftKings Projection Modeling

### Added

* Implemented DraftKings-style historical fantasy-point scoring with explicit support for passing, rushing, and receiving yardage bonuses.
* Added a DraftKings scoring proxy for historical records with incomplete scoring statistics.
* Added unit tests covering complete and proxy scoring calculations.
* Created `scripts/build_dfs_dk_scoring_targets.py` to generate historical DraftKings proxy targets.
* Generated a DraftKings proxy dataset containing 35,515 player-week records from the 2020–2025 NFL regular seasons.
* Created `scripts/train_dfs_dk_proxy_models.py` to train a DraftKings-specific Random Forest.
* Created `scripts/build_dfs_dk_features.py` to calculate historical DraftKings bonus-frequency features.
* Added three historical features:

  * `dk_pass_300_rate_prev5`
  * `dk_rush_100_rate_prev5`
  * `dk_rec_100_rate_prev5`
* Created `scripts/train_dfs_dk_bonus_model.py` to evaluate the additional features.

### Data Quality and Validation

* Audited reconstructed fantasy scoring against the original nflverse PPR values.
* Confirmed exact scoring reconciliation for 32,407 of 35,515 records (91.25%).
* Identified 3,108 records with scoring discrepancies.
* Identified a 53.45% discrepancy rate among quarterback records.
* Preserved 3,685 cold-start player-week records.
* Verified that the DraftKings feature dataset contains no duplicate player-games.
* Confirmed that all bonus-frequency features fall between 0 and 1.
* Confirmed that cold-start records retain missing historical feature values.
* Reconciled all 35,515 records against the intended shifted-rolling bonus-frequency calculations.
* Reviewed the existing player-season grouping, chronological ordering, and previous-game feature construction.

### Model Experiments

Trained models using the 2020–2023 seasons and evaluated them on the 2024 validation season.

All comparison metrics below use the DraftKings proxy target.

| Model                                    | Validation MAE | Validation RMSE |
| ---------------------------------------- | -------------: | --------------: |
| Phase 3 tuned PPR model                  |         4.7546 |          6.5980 |
| Version 9 DK proxy Random Forest         |         4.7717 |          6.5887 |
| Version 9 DK bonus-feature Random Forest |         4.7818 |          6.5991 |

The DraftKings-specific models did not demonstrate a meaningful overall accuracy improvement over the existing PPR model.

Adding historical yardage-bonus frequencies slightly increased validation error relative to the initial DraftKings proxy model.

### Architectural Boundary

DraftKings-specific model development remains separate from the existing season-long fantasy projection pipeline.

The original Phase 3 model and its artifacts remain unchanged.

Version 9 experimental models are stored under:

`data/dfs/models/phase4_dk/`

The existing Streamlit dashboard and lineup optimization workflow remain unchanged by these experiments.

The historical DraftKings proxy target is an approximation, not a verified reproduction of official DraftKings fantasy scoring.

The 2025 season remains reserved for independent evaluation, subject to confirming that it was not used in earlier model selection.

### Known Limitations

* Historical scoring inputs do not currently include all fumble-related statistics.
* Two-point conversion scoring is incomplete.
* Special-teams touchdown treatment requires further verification.
* Quarterback scoring discrepancies require additional investigation.
* Historical bonus-frequency features have not demonstrated incremental predictive value.
* Complete end-to-end feature-availability validation remains outstanding.
* No Version 9 model has been approved for production dashboard integration.

### Validation

```text
DraftKings scoring unit tests: 4 passed

Historical DK proxy records: 35,515
Exact PPR reconciliation: 91.25%

Feature validation:
- Duplicate player-games: 0
- Invalid bonus-frequency values: 0
- Historical feature mismatches: 0

2024 DK proxy model:
MAE:  4.7717
RMSE: 6.5887

2024 DK bonus-feature model:
MAE:  4.7818
RMSE: 6.5991
```

---

## 2026-08-31 — Decision Center Canonical Player Pool

### Fixed
- Decision Center now builds its selectable player universe from the canonical NFL roster catalog instead of only from players that currently have Cortex score data.
- Start / Sit, Waivers, Trade, Roster, and Commissioner Hub can retain fantasy-relevant catalog players even when those players have no recent signals.
- Stable GSIS IDs are used when available, with existing fallback IDs retained for compatibility.
- Catalog players are enriched with Cortex score/confidence data when present; unscored players remain selectable with neutral score/confidence defaults.
- Added focused regression tests for unscored-player retention, fantasy-position filtering, stable IDs, and team-code fallback behavior.

### Architectural Boundary

The canonical player catalog is now authoritative for Decision Center player identity and population. Cortex score data is enrichment, not an inclusion gate. This keeps roster construction independent from whether a player happened to produce a recent intelligence signal.

---

## 2026-08-27 — Scarcity, Pick Timing, and Wait Risk

### Added
- `FantasyPositionScarcityService` for same-position depth, score-drop, and tier-cliff awareness.
- Scarcity integration into Best Fit using bounded advisory adjustments without mutating production rankings.
- `FantasyPickTimingService` with `TAKE NOW`, `CAN WAIT`, and `NEUTRAL` guidance.
- Production-shaped tier handoff from existing market views into scarcity/pick-timing evaluation.
- `FantasyDraftSettings` for validated league size and draft slot.
- `FantasyDraftTurnService` for deterministic snake-draft turn calculation.
- `FantasyWaitRiskService` and `FantasyWaitRiskViewService` for ADP-based next-pick availability.
- `fantasy_wait_risk_ui` presentation adapter so Streamlit renders domain output rather than owning business logic.
- Draft Assistant controls for league size and draft slot.
- State-aware market guidance: upcoming-pick availability before the user's turn and Wait Risk while on the clock.
- Focused service, scenario, integration, UI-contract, and production-shape regression tests.

### Architectural Boundary

Scarcity, Pick Timing, and Wait Risk remain advisory layers downstream of the authoritative production board. Pick Timing answers whether the same-position pool can tolerate waiting; Wait Risk answers whether the specific player is likely to survive to the user's next selection. Neither mutates `ranking_score`.

### Validation

```text
990 passed
```

Interactive Streamlit validation confirmed:
- live market tiers reach Pick Timing,
- snake turns advance correctly from slot-based settings,
- pre-turn guidance targets the user's upcoming pick,
- on-the-clock guidance targets the following user selection,
- positional timing and market availability remain independently explainable.

---

## 2026-08-22 — Best Fit Right Now

### Added
- `FantasyBestFitService` as a separate contextual draft recommendation layer.
- `BestFitRecommendation` output with advisory fit score, roster-need state, and Draft Value context.
- `FantasyBestFitView` / `build_best_fit_views()` for UI-ready explanations.
- **Best Fit Right Now** as a third Draft Assistant recommendation surface alongside Best Available and Best Value.
- Focused regression tests for close-vs-large ranking gaps, roster-need influence, Draft Value influence, limits, missing market context, score immutability, and explanation output.

### Architectural Boundary

Best Fit is advisory. Its initial conservative heuristic reads production ranking quality and adds bounded contextual signals for active roster need and Draft Value. It may reorder the Best Fit advisory list, but it does **not** mutate production `ranking_score`, Best Available, or Best Value.

### Validation

```text
878 passed
```

Interactive Streamlit validation confirmed Best Fit responds as My Team changes while the underlying production board remains stable.

---

## 2026-08-21 — Roster-Aware Draft Assistant

### Added
- `DraftBoardState` with ordered pick history and explicit `MY_TEAM` / `OTHER_TEAM` ownership.
- Live Draft Mode controls for drafted players, My Team assignments, restore, undo, and reset.
- `FantasyDraftPoolService` for tested remaining-population, Best Available, and Best Value filtering.
- `FantasyRosterNeedsService` for starter-oriented QB/RB/WR/TE roster deficits.
- `FantasyRosterAdviceService` for advisory roster summaries and per-player need badges.
- Draft Assistant UI roster context and regression coverage.

### Validation

```text
869 passed
```

---

## 2026-08-17 — Projected Fantasy Points v1

Historical-stat projections, projected points/PPG, Streamlit/export presentation, and the projection pipeline were introduced. Projection influence was later activated in the production ranking model at its configured weight.

### Validation

```text
834 passed
```

---

## 2026-08-14 — Integrated Fantasy Ranking Intelligence

Integrated historical production, market/ADP, recent role, Cortex intelligence, canonical availability, anchor-evidence validation, and evidence-based ranking explanations.

### Validation

```text
780 passed
```

---

## 2026-08-10 — v1.0 Cortex Runtime Integration & Stabilization

Added shared runtime ingestion composition, automatic RawEvent forwarding into Cortex, persistence/restart verification, Replay, and downstream fail-open behavior.

### Validation

```text
702 passed
```

---

## 2026-08-03 — Live Platform & UI Modernization

Added Supabase-backed live signal loading, duplicate-safe article persistence, shared visualization models, Advisor/Dashboard modernization, and expanded Commissioner Suite capabilities.

### Validation

```text
619 passed
```

---

## Historical Milestones

Repository history preserves the detailed development sequence for Cortex foundation, persistent intelligence, semantic propagation, nflverse integration, evidence reasoning, multidimensional scoring, ingestion reliability, football context, Cortex Explorer, knowledge-graph work, event-bus observability, Replay, ranking integration, projection experiments, and intermediate regression checkpoints.

### Version 9 — Final Regression Validation (2026-10-31)
- Full regression suite passed: 1,015 tests, zero failures.
- Fixed a date-sensitive Cortex football-context integration test by using a fixed reference date.
- Production football scheduling behavior remains unchanged.
- DraftKings proxy and bonus-feature models remain experimental; no production model replacement.
