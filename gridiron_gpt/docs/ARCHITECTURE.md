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

## Phase 5 - Portable Windows Architecture (2026-11-28)

### Architectural Objectives
- Self-contained Windows application.
- Offline operation without external API dependencies
  for the validated DFS workflows.
- No requirement for system-installed Python or WSL.
- Location-independent application launcher.
- Preservation of human-in-the-loop decision-making.

### Portable Package Structure

GridironGPT_Phase05/
    application/
    runtime/
    docs/
    presentation/
    technical_report/
    backup_demo/
    START_GRIDIRONGPT.bat

### Runtime Environment
- Windows x64
- Python 3.12.9 (embedded distribution)
- Streamlit 1.67.0
- pandas 3.0.1
- NumPy 2.5.5
- SciPy 1.18.1
- scikit-learn 1.8.0
- PyArrow 26.0.1
- Joblib 1.6.0

Dependencies are isolated within the portable runtime.

### Application Execution
- Windows batch launcher uses relative paths.
- Streamlit binds to localhost (127.0.0.1).
- Application uses port 8505.
- Streamlit usage statistics are disabled.
- Browser provides the local user interface.

### DFS Processing Workflows

Synthetic lineup workflow:
    Synthetic Slate
    -> Data Validation
    -> Player Eligibility
    -> Constrained Lineup Optimization
    -> Human Approval
    -> CSV Export

Historical machine learning workflow:
    Historical Player Dataset
    -> Feature Preparation
    -> Trained Random Forest Model
    -> Player Predictions
    -> Historical Evaluation
    -> CSV Export

These workflows remain separate. Synthetic lineup
projections are not generated by the historical model.

### Windows Filesystem Compatibility
- Identified 22 Linux symbolic links in the package.
- Replaced 21 valid links with physical copies.
- Excluded one broken embeddings link.
- Verified absence of Windows reparse points.
- Preserved original Git repository structure.

### Portability Validation
- Native Windows execution: passed.
- Double-click launcher: passed.
- Offline DFS functionality: passed.
- Historical prediction generation: passed.
- Robocopy transfer: passed with zero failures.
- Relocated application startup: passed.
- Physical USB execution: pending.
- Classroom computer compatibility: pending.

### Architectural Limitations
- Windows x64 is the current portable deployment target.
- Classroom security restrictions remain untested.
- Unrelated features affected by the excluded embeddings
  link have not been fully evaluated.
- Historical model results do not establish live
  forecasting accuracy or profitability.

### Phase 5 Development Environment Isolation (2026-11-28)

Phase 5 uses a dedicated WSL virtual environment to isolate
development and regression testing from other project workspaces.

#### Development Environment

- Operating system: Linux via WSL.
- Python: 3.13.5.
- Virtual environment: .venv.
- Git branch: phase05-final.

#### Validated Dependency Versions

| Component | Version |
|---|---|
| NumPy | 2.4.2 |
| pandas | 3.0.1 |
| Streamlit | 1.67.0 |
| SciPy | 1.18.1 |
| scikit-learn | 1.8.0 |
| PyTorch | 2.15.0+cpu |
| Sentence Transformers | 6.3.0 |
| Transformers | 5.23.0 |
| Click | 8.5.1 |
| pytest | 8.4.2 |

#### Environment Separation

The WSL development environment and portable Windows runtime
remain independent.

The broader application requires additional semantic retrieval
dependencies that are not required by the validated portable
DFS demonstration workflow.

CPU-only PyTorch was selected for development regression testing
to avoid unnecessary CUDA dependencies.

The WSL environment uses NumPy 2.4.2, while the portable Windows
runtime uses NumPy 2.5.5.

#### Architecture Validation

- Combined regression suite: 1,027 tests passed.
- Dependency integrity: passed.
- Revised dependency resolution dry run: passed.
- No application source code modifications were required.

The revised dependency configuration has not yet been validated
through a separate clean installation.


## Phase 5 Credential Management - November 29, 2026

- Removed hardcoded Slack webhook from YAML configuration.
- Slack trigger configuration now uses SLACK_WEBHOOK_URL.
- Unconfigured webhook defaults to an empty string.
- Slack integration is not required for the offline demonstration.
- Portable Python runtime remains unchanged.


## Phase 5 Offline Architecture Validation - December 1, 2026

- Portable Windows runtime operates without internet access.
- Synthetic slate generation and optimization execute locally.
- Historical dataset and trained model load from local storage.
- CSV exports do not require external services.
- Human approval remains required for lineup export.
- Historical projections and synthetic optimization remain separate workflows.


## Phase 5 Physical USB Deployment - December 4, 2026

The portable Windows distribution was copied to a physical
exFAT USB drive for deployment testing.

- Relative-path launcher supports changing drive letters.
- Bundled Python runtime requires no separate Python installation.
- Application server binds to localhost on port 8505.
- Historical dataset and trained model remain locally available.
- SHA-256 comparisons identified a mismatched arrow_compute.dll.
- Replacement of the affected DLL restored PyArrow functionality.
- Application startup from physical USB was successful.

The cause of the DLL mismatch was not conclusively established.
Complete USB integrity and cross-computer compatibility testing
remain outstanding.

No application architecture changes were required.
