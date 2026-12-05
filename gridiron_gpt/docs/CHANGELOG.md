# Changelog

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

---

## 2026-11-28 - Phase 5 Portable Windows Build

### Added
- Dedicated phase05-final development branch.
- Portable Python 3.12.9 Windows runtime.
- Isolated application dependencies.
- Double-click START_GRIDIRONGPT.bat launcher.
- Portable Windows staging directory.
- Presentation, technical report, documentation,
  and backup demonstration directories.

### Changed
- Configured native Windows execution.
- Configured Streamlit localhost port 8505.
- Disabled Streamlit usage statistics.
- Replaced 21 symbolic links with physical copies
  within the Windows portable package.

### Fixed
- Windows file-copy failures caused by symbolic links.
- Portable runtime exposure to system Python packages.

### Validation
- Native Windows startup: passed.
- Double-click launcher: passed.
- Offline synthetic lineup optimization: passed.
- Salary cap enforcement: passed.
- Human-in-the-loop approval: passed.
- Historical Random Forest execution: passed.
- Historical prediction export: 355 records.
- Offline CSV downloads: passed.
- Windows reparse point inspection: passed.
- Robocopy transfer: 15,469 files, zero failures.
- Relocated application startup: passed.

### Known Limitations
- One broken embeddings link excluded from portable package.
- Original repository symbolic links remain unchanged.
- Full relocated regression testing requires confirmation.
- Physical USB execution remains untested.
- Classroom computer compatibility remains unverified.
- Final automated regression testing remains pending.

### Preservation
- Phase 4 submission remains unchanged.
- Classroom Edition remains unchanged.
- Season-long fantasy football development remains
  outside the scope of these packaging changes.

## 2026-11-28 - Phase 5 Regression Testing and Dependency Corrections

### Added

- Dedicated Phase 5 Python 3.13.5 virtual environment.
- Sentence Transformers 6.3.0 dependency declaration.
- Transformers 5.23.0 dependency declaration.
- CPU-only PyTorch 2.15.0 development dependency.

### Changed

- Updated Click from 8.2.1 to 8.5.1 to satisfy
  Hugging Face Hub dependency requirements.
- Preserved scikit-learn 1.8.0 for trained model compatibility.
- Maintained separate WSL and portable Windows environments.

### Fixed

- Missing semantic retrieval dependencies that prevented
  broader regression test collection.
- Incompatible Click pin in the revised dependency configuration.

### Validated

- Dependency integrity: passed.
- Revised dependency resolution dry run: passed.
- Focused DFS regression tests: 13 passed.
- Broader application regression tests: 1,014 passed.
- Combined regression suite: 1,027 passed in 19.20 seconds.
- Zero test failures.

### Known Limitations

- One non-blocking Starlette deprecation warning.
- External profile-builder test remains excluded.
- Separate clean installation of revised requirements pending.
- Physical USB and classroom computer validation pending.

### Preserved

- Phase 4 workspace and submission.
- Classroom Edition workspace.
- Portable Windows runtime.
- Existing application source code.


## 2026-11-29 - Phase 5 Security Hardening

### Security
- Sanitized config/api_keys.yaml.
- Updated triggers/config.py to use environment variables.
- Updated both active Windows distributions.
- Removed obsolete USB test distribution.

### Validation
- 1,027 automated regression tests passed.
- Scanned 30,938 files with zero read errors.
- Pillow font-data matches assessed as likely false positives.


## 2026-12-01 - Final Application Validation

### Validation
- Relocated Windows application startup passed.
- Synthetic lineup optimization passed.
- Player locking and exclusion passed.
- Human approval and lineup CSV export passed.
- Historical Random Forest prediction generation passed.
- Historical prediction CSV export passed.
- Offline startup and both core workflows passed.

### Code Changes
- No application code changes required during final validation.


## 2026-12-02 - Backup Demonstration Materials

### Documentation and Evidence

- Captured eight application demonstration screenshots.
- Exported 355 historical player projections.
- Exported validated nine-player synthetic lineup.
- Prepared backup demonstration presentation.

## 2026-12-03 - Physical USB Validation

### Deployment

- Copied portable application to physical USB storage.
- Investigated PyArrow DLL initialization failure.
- Identified arrow_compute.dll hash mismatch.
- Replaced affected DLL with verified original.
- Confirmed successful PyArrow import.
- Confirmed successful USB application startup.

## 2026-12-04 - Final Delivery Documentation

### Documentation

- Completed portable package root README.
- Consolidated final capstone documentation.
- Prepared final technical report and user guide.
- Prepared final presentation and speaker notes.
- Updated six persistent project documentation files.

### Status

- Final submission packaging remains pending.
- No additional application code changes required.
