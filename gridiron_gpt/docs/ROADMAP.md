# GridironGPT Roadmap

## Vision

Build GridironGPT into a complete fantasy-football intelligence, live draft, and commissioner platform powered by the reusable Gridiron Cortex engine.

## Current Status

| Area | Status |
|---|---|
| Cortex Foundation | Complete for current architecture |
| Intelligence & Reasoning Pipeline | Operational |
| Persistence / Replay | Operational |
| Integrated Fantasy Rankings | Operational |
| Projection-Aware Production Ranking | Operational |
| Ranking Explanations | Operational first pass |
| Position Tiers / Draft Value | Operational |
| Live Draft State / My Team | Operational |
| Best Available / Best Value | Operational |
| Roster Needs / Roster Advice | Operational first pass |
| Best Fit Right Now | Operational |
| Positional Scarcity / Tier Drop | Operational |
| Pick Timing | Operational |
| Snake-Draft Turn Awareness | Operational |
| Market Availability / Wait Risk | Operational |
| Commissioner Suite | Operational |
| Production / Cloud | Future phase |

Current verified regression checkpoint: **990 passed**.

## Completed Draft Milestones

- [x] Establish one authoritative production ranking population.
- [x] Add projected production to the configured production ranking model.
- [x] Add position tiers and Draft Value.
- [x] Add live drafted-player filtering.
- [x] Add `DraftBoardState` with My Team vs. Other Team ownership.
- [x] Add tested Best Available and Best Value draft-pool services.
- [x] Add starter-oriented roster-needs evaluation and advice.
- [x] Define and test the Best Fit advisory contract.
- [x] Add a Best Fit presentation/view layer with concise reasons.
- [x] Expose Best Fit Right Now in the Draft Assistant.
- [x] Verify Best Fit responds to roster context without changing production ranking order.
- [x] Add positional scarcity and tier-cliff awareness.
- [x] Add Pick Timing guidance while preserving the production score.
- [x] Validate production-shaped tier handoff for live Pick Timing.
- [x] Add validated league-size and draft-slot settings.
- [x] Add deterministic snake-draft turn calculation.
- [x] Add consensus-ADP-based next-pick availability / Wait Risk.
- [x] Distinguish pre-turn availability from on-the-clock Wait Risk in the UI.
- [x] Validate live snake progression and advisory independence in Streamlit.

## Next Milestone — Draft-Night Stabilization and Strategy Context

The core draft assistant now answers four separate questions:

1. Who is strongest on the authoritative board?
2. Who is the best market value?
3. Which player best fits the current roster and positional landscape?
4. Can the position wait, and is the specific player likely to survive to the next selection?

Near-term work should prioritize stability and explainability before adding more scoring complexity.

Planned steps:
- [ ] Run extended live-draft simulations across multiple draft slots.
- [ ] Verify turn transitions at snake boundaries and back-to-back picks.
- [ ] Improve zero-drop wording such as `0.0-point drop` for human readability.
- [ ] Add positional-run awareness without mutating the production board.
- [ ] Add configurable roster targets / league lineup requirements.
- [ ] Evaluate persistent draft-session storage.
- [ ] Add post-draft roster analysis.

## Draft Center Expansion

Later draft-center candidates:
- Reach/value indicators.
- Positional-run awareness.
- Draft-round strategy context.
- League-specific lineup requirements.
- Persistent draft sessions.
- Post-draft roster analysis.

## Regular-Season Expansion

Later reuse the player-evaluation foundation for:
- Best Available waiver/free-agent board.
- Add/drop recommendations.
- Best available over the next X weeks.
- Schedule-aware streaming advice.
- Start/sit and roster optimization.

These should reuse production player intelligence while introducing schedule and roster context as separate decision layers.

## DFS Capstone — DraftKings and FanDuel

The DFS capstone extends GridironGPT with daily fantasy projections, salary-based player evaluation, and lineup optimization.

DFS development remains separate from the existing season-long fantasy ranking system. Existing draft, waiver, roster, and commissioner functionality must remain intact.

### Phase 1 — Data Acquisition and Preparation

* [x] Acquire historical nflverse player-week data for the 2020–2025 NFL seasons.
* [x] Build the canonical historical player-week dataset.
* [x] Perform data-quality checks and exploratory analysis.
* [x] Create historical rolling and lagged performance features.
* [x] Establish baseline fantasy-point projection metrics.

### Phase 2 — Initial Machine-Learning Models

* [x] Establish chronological training, validation, and test season boundaries.
* [x] Train and evaluate the initial fantasy-point projection models.
* [x] Tune the Phase 3 Random Forest model.
* [x] Preserve the tuned Phase 3 model as a separate artifact.
* [ ] Complete final independent test-season evaluation after verifying that the reserved season was not used for model selection.

### Phase 3 — DFS Dashboard and Lineup Optimization

* [x] Implement a Streamlit DFS demonstration dashboard.
* [x] Support DraftKings slate CSV imports.
* [x] Implement salary-cap and roster-constrained lineup optimization.
* [x] Add player lock and exclusion controls.
* [x] Add kickoff-related lineup restrictions.
* [x] Preserve human review and approval of lineup decisions.
* [ ] Verify live DraftKings salary ingestion and slate completeness.
* [ ] Validate FanDuel-specific salary ingestion, roster rules, and scoring.
* [ ] Complete production-readiness testing for DFS workflows.

### Phase 4 — DraftKings Projection Modeling (Version 9)

**Historical scoring**

* [x] Implement DraftKings-style offensive scoring.
* [x] Implement a historical scoring proxy for incomplete records.
* [x] Generate 35,515 historical DraftKings proxy player-week targets.
* [x] Add scoring unit tests.
* [x] Audit reconstructed scoring against nflverse PPR values.
* [ ] Investigate the 3,108 scoring reconciliation discrepancies.
* [ ] Resolve or explicitly account for missing scoring components.
* [ ] Verify the applicable DraftKings special-teams scoring rules.
* [ ] Establish an acceptable historical scoring-target quality threshold.

**Feature engineering**

* [x] Implement historical passing, rushing, and receiving yardage-bonus frequency features.
* [x] Verify that bonus-frequency features remain between 0 and 1.
* [x] Confirm that cold-start records are preserved.
* [x] Reconcile historical feature calculations across all 35,515 records.
* [ ] Complete end-to-end feature availability and leakage verification.

**Model experimentation**

* [x] Train the initial DraftKings proxy Random Forest.
* [x] Evaluate the DraftKings proxy model on the 2024 validation season.
* [x] Compare the existing Phase 3 model against the same DraftKings proxy target.
* [x] Train and evaluate the bonus-feature Random Forest.
* [x] Document the lack of meaningful overall improvement from the Version 9 experiments.
* [ ] Confirm that 2025 was not used for model selection or tuning.
* [ ] Conduct independent 2025 test evaluation.
* [ ] Establish model-selection and deployment acceptance criteria.

### Phase 5 — Model Integration and Validation

* [ ] Define a dedicated DFS model inference interface.
* [ ] Connect an approved projection model to the DFS dashboard.
* [ ] Ensure the dashboard distinguishes projected points from historical observations.
* [ ] Display relevant model limitations and projection provenance.
* [ ] Verify lineup optimization using approved model projections.
* [ ] Validate salary-cap, roster, lock, exclusion, and kickoff constraints.
* [ ] Verify that season-long production rankings remain unchanged.
* [ ] Run the full regression suite.
* [ ] Complete end-to-end DFS workflow testing.

### Phase 6 — Future DFS Enhancements

* [ ] Improve early-season and cold-start projections.
* [ ] Evaluate alternative projection models and additional predictive features.
* [ ] Add position-specific model evaluation and error analysis.
* [ ] Improve salary-adjusted player value analysis.
* [ ] Expand FanDuel support.
* [ ] Explore lineup diversification and contest-specific optimization strategies.
* [ ] Add historical lineup backtesting using verified slate salaries and scoring.
* [ ] Evaluate projection uncertainty and risk-aware lineup construction.

---

## Intelligence Quality Improvements

- Measure ranking quality against season outcomes before large weight changes.
- Calibrate ranking weights only with sufficient evidence.
- Expand player alias/identity coverage.
- Improve injury and availability interpretation.
- Reconcile usage/opportunity evidence across providers.
- Calibrate confidence against historical outcomes.
- Add recommendation outcome tracking.

## Data, Operations, and Production

- Scheduled/background ingestion.
- Provider freshness and latency monitoring.
- Durable database-first repositories where scale requires them.
- Queue/worker execution for expensive processing.
- Backup/restore and data-retention procedures.
- Deployment packaging, authentication, multi-user/multi-league support, monitoring, secrets, cost management, and automation.

## Guiding Principles

1. Cortex owns reusable intelligence.
2. GridironGPT owns football-domain product behavior.
3. Evidence and provenance precede conclusions.
4. Keep contextual advice separate from production scoring.
5. Do not create a second hidden production ranking engine.
6. Preserve a stable authoritative production board.
7. Make contextual recommendations explainable.
8. Maintain a passing regression suite after every significant implementation batch.
