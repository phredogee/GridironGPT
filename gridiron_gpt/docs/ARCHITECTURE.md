# GridironGPT Architecture

## System Boundary

GridironGPT is the football product layer. **Gridiron Cortex** is the reusable intelligence engine. Cortex owns reusable reasoning, scorecards, recommendation confidence, explanations, event history, persistence, and Replay. GridironGPT owns NFL integrations, football-domain concepts, fantasy ranking inputs, draft workflows, runtime composition, Streamlit presentation, and commissioner features.

## Runtime Architecture

```text
NFL Sources → Provider Adapters → IngestionService → RawEvent[]
    → CortexFacade.process_event()
    → Resolve → Interpret → Propagate → Score
    → Scorecards + Recommendations + Explanations
    → Persistent Event History / Replay
    → GridironGPT product services + Streamlit
```

Downstream Cortex failures are fail-open at the ingestion boundary so a healthy provider fetch is not retried because intelligence processing failed.

## Production Fantasy Ranking Architecture

Independent evidence sources feed one authoritative production scorer. Missing evidence is unavailable rather than negative, and available weights are renormalized.

```text
Historical production ─┐
Current ADP / market ───┤
Recent role / usage ────┤
Cortex intelligence ────┤→ weighted scorer → anchor validation → production board
Availability ────────────┤                                      ↓
Projected production ────┘                              tiers / value / explanations
```

Projection influence is part of the production ranking model at its configured weight; presentation code must not apply a second production adjustment.

## Single Authoritative Ranking Source

`FantasyRankingDataService` and its ranking population are authoritative for current UI and CLI ordering. Best Available preserves this order. Best Value derives market opportunity from it. Advisory services consume it downstream.

## Live Draft-State Architecture

`DraftBoardState` owns ordered pick history and `MY_TEAM` / `OTHER_TEAM` ownership. `FantasyDraftPoolService` removes drafted players without rescoring remaining players.

```text
production population + drafted IDs
              ↓
    FantasyDraftPoolService
      ├─ remaining_population
      ├─ best_available_scores
      └─ best_value_scores
```

`FantasyRosterNeedsService` evaluates My Team separately with starter-oriented defaults of QB 1, RB 2, WR 2, and TE 1. `FantasyRosterAdviceService` converts deficits into presentation-safe summaries and badges.

## Best Fit Right Now

`FantasyBestFitService` is a contextual recommendation layer downstream of production scoring. It consumes available candidates, My Team roster context, market views, and bounded scarcity input. Production ranking quality remains dominant.

```text
production ranking score ─────────────┐
active roster need ───────────────────┤
Draft Value / market opportunity ─────┤→ FantasyBestFitService
bounded scarcity signal ──────────────┘          ↓
                                         advisory fit score
                                                ↓
                                     FantasyBestFitView
                                                ↓
                                   reason / Draft Assistant
```

**Invariant:** Best Fit may reorder its own advisory list, but it does not mutate `ranking_score`, Best Available order, or Best Value order.

## Position Scarcity and Pick Timing

`FantasyPositionScarcityService` evaluates the cost of waiting at the same position using remaining depth, score drop, and tier cliffs. Production-shaped ranking objects may not carry tiers directly, so `FantasyBestFitView` uses existing market tiers to build temporary advisory-only candidates without mutating the authoritative score objects.

`FantasyPickTimingService` converts scarcity plus roster need into `TAKE NOW`, `CAN WAIT`, or `NEUTRAL` guidance.

```text
available same-position pool
        +
market tier context
        ↓
FantasyPositionScarcityService
        ↓
scarcity level / score drop / tier cliff
        ↓
FantasyPickTimingService
        ↓
TAKE NOW / CAN WAIT / NEUTRAL
```

Pick Timing answers whether the same-position pool can tolerate waiting. It does not estimate whether a specific player will survive to the user's next selection.

## Draft Turn and Wait Risk Architecture

`FantasyDraftSettings` validates league size and draft slot. `FantasyDraftTurnService` calculates snake-draft turns from those settings and the live drafted count. `FantasyWaitRiskViewService` combines that turn state with consensus ADP and delegates to `FantasyWaitRiskService`.

```text
DraftBoardState drafted count ───────────────┐
FantasyDraftSettings                         │
  ├─ league size                             │
  └─ draft slot                              │
        ↓                                    │
FantasyDraftTurnService                      │
  ├─ current overall pick                    │
  └─ next user selection                     │
                                             │
Consensus ADP ───────────────────────────────┤
                                             ↓
                               FantasyWaitRiskViewService
                                             ↓
                                  FantasyWaitRiskService
                                             ↓
                                  WaitRiskResult
                                             ↓
                                  presentation adapter
```

The presentation layer is state-aware:

- Before the user's turn, it reports **availability at the upcoming pick**.
- On the user's turn, it reports **Wait Risk** for passing until the following user selection.

This intentionally remains separate from Pick Timing. A player can be `CAN WAIT` from a positional-scarcity perspective while still carrying `HIGH WAIT RISK` because market ADP suggests that specific player will not return.

## Draft Assistant Data Flow

```text
Production Rankings
        ↓
Frozen Draft Board
        ↓
DraftBoardState ──────────────────────────────┐
        ↓                                     │
FantasyDraftPoolService                       │
  ├─ Best Available                           │
  └─ Best Value                               │
                                              │
My Team IDs ──────────────────────────────────┘
        ↓
Roster Needs / Roster Advice
        ↓
Best Fit Right Now
  ├─ Position Scarcity
  ├─ Pick Timing
  └─ Market Availability / Wait Risk
        ↓
Draft Assistant UI
```

## Ranking Explanations and Market Views

Ranking explanations explain an existing score rather than rescoring it. Tier and market services derive position rank, tier, ADP context, and Draft Value from the production population. Draft Value remains conceptually `consensus ADP - production overall rank`.

## Persistence and Replay

Core Cortex persistence uses repository-backed JSON/JSONL implementations for event history, player scorecards, deduplication state, score history, and ingestion-run observability. Replay reconstructs persisted decision history rather than rerunning the original source through Cortex.

## DFS Capstone — DraftKings Projection Architecture (Version 9)

### Purpose

The DFS extension develops machine-learning projections for DraftKings-style daily fantasy football while preserving GridironGPT's existing season-long fantasy functionality.

DraftKings projections are currently experimental and are not integrated into the production ranking system.

### Data Pipeline

The DraftKings modeling pipeline builds on the existing nflverse historical player-week dataset.

```text
nflverse historical player statistics (2020–2025)
                    |
                    v
Existing player-week preprocessing
                    |
                    v
Historical offensive modeling dataset
                    |
                    v
DraftKings proxy scoring
                    |
                    v
DraftKings historical scoring dataset
                    |
                    v
DraftKings-specific feature engineering
                    |
                    v
Experimental DraftKings projection models
                    |
                    v
Validation and model comparison
```

The existing preprocessing pipeline is implemented in:

`scripts/build_dfs_player_week_dataset.py`

DraftKings-specific processing is implemented in:

* `scripts/build_dfs_dk_scoring_targets.py`
* `scripts/build_dfs_dk_features.py`

The pipeline preserves the original historical datasets rather than overwriting them.

### Historical Scoring

DraftKings-style offensive scoring is implemented in:

`gridiron_streamlit_demo/dk_scoring.py`

The scoring implementation includes passing, rushing, and receiving statistics, applicable yardage bonuses, and a proxy calculation for incomplete historical records.

The historical target is stored in:

`dk_points_proxy`

The proxy is not equivalent to verified official DraftKings scoring because some historical scoring components are unavailable or unresolved.

Known limitations include incomplete fumble-related scoring, two-point conversions, and special-teams touchdown treatment.

### Feature Engineering

The existing player-week pipeline generates historical lagged and rolling features using player-season grouping and chronological ordering.

Current-game observations are excluded through a one-game shift before historical calculations.

Version 9 adds three DraftKings-specific features:

* `dk_pass_300_rate_prev5`
* `dk_rush_100_rate_prev5`
* `dk_rec_100_rate_prev5`

Each feature measures the frequency of reaching its respective yardage threshold during the previous five recorded games.

All 35,515 historical records passed reconciliation against the intended shifted-rolling calculations.

The dataset retains 3,685 cold-start records with missing historical feature values.

The observed feature calculations have been reviewed, but complete end-to-end feature-availability validation remains outstanding.

### Model Architecture

Version 9 uses the existing scikit-learn preprocessing and Random Forest architecture.

The experimental DraftKings models are trained separately from the existing Phase 3 standard-PPR model.

Training and validation use chronological season boundaries:

| Dataset       | Seasons   |
| ------------- | --------- |
| Training      | 2020–2023 |
| Validation    | 2024      |
| Reserved test | 2025      |

Version 9 model artifacts are stored under:

`data/dfs/models/phase4_dk/`

The original Phase 3 model artifacts remain unchanged.

### Model Evaluation

All Version 9 model comparisons use the same 2024 validation records and DraftKings proxy target.

| Model                                  |    MAE |   RMSE |
| -------------------------------------- | -----: | -----: |
| Phase 3 tuned PPR model                | 4.7546 | 6.5980 |
| DraftKings proxy Random Forest         | 4.7717 | 6.5887 |
| DraftKings bonus-feature Random Forest | 4.7818 | 6.5991 |

The experiments have not established a meaningful accuracy advantage for DraftKings-specific training or the additional historical bonus-frequency features.

The initial DraftKings proxy Random Forest remains the Version 9 baseline.

The 2025 season is reserved for independent evaluation, subject to verification that it was not used during model selection or tuning.

### Production Integration Boundary

Experimental DraftKings projections must remain separate from the authoritative production fantasy ranking score.

Future integration must follow these requirements:

* Preserve the existing season-long projection and ranking functionality.
* Expose DraftKings predictions through a dedicated modeling or domain-service interface.
* Keep scoring rules and model inference outside Streamlit presentation code.
* Distinguish model projections from observed historical scoring.
* Clearly label proxy-derived projections and their limitations.
* Preserve existing DraftKings salary-cap, roster, and lineup-optimization rules.
* Retain human approval before lineup decisions are finalized.
* Require regression testing before enabling a new model in the production dashboard.

The existing Version 8 DFS dashboard remains unchanged by Version 9 model experiments.

### Outstanding Work

* Investigate missing historical scoring components.
* Verify official DraftKings scoring treatment for relevant special-teams events.
* Evaluate the reliability of the historical scoring proxy.
* Complete end-to-end feature leakage and availability checks.
* Confirm that 2025 remains an independent test season.
* Conduct final model evaluation.
* Define model-selection and deployment criteria.
* Integrate an approved projection model into the DFS dashboard without changing season-long functionality.

---

## Extension Rules

- New ranking evidence enters through the production scorer with normalization and provenance.
- New draft advice consumes production output plus contextual state and remains separate from `ranking_score` unless an explicit scoring-model change is tested and approved.
- New UI surfaces consume domain/advisory services rather than embedding intelligence rules directly in Streamlit.
- New persistence backends implement repository contracts without changing consumers.

## Testing Boundary

Current verified full regression checkpoint:

```text
990 passed
```

The suite covers runtime, persistence, production ranking, projection, tier/value, draft state, draft pool, roster advice, Best Fit, position scarcity, Pick Timing, snake-turn calculation, Wait Risk, state-aware presentation contracts, and production-shaped integration behavior. Live Streamlit validation confirms snake progression and the distinction between pre-turn availability and on-the-clock Wait Risk while the production board remains stable.
