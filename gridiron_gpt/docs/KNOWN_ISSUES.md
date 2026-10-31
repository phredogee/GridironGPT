# GridironGPT Known Issues

This file tracks active limitations only. Completed work belongs in `CHANGELOG.md`.

## DFS Capstone — Version 9 Known Issues

The DraftKings projection models remain experimental. The following limitations must be evaluated before selecting a model for production integration.

### Historical DraftKings Scoring Accuracy

**Status: Open — High priority**

The historical DraftKings target is a scoring proxy rather than a verified reproduction of official DraftKings fantasy points.

Known limitations include:

* Missing or incomplete historical fumbles-lost information.
* Missing or unresolved two-point conversion scoring.
* Unverified treatment of special-teams touchdowns.
* Potential discrepancies between reconstructed fantasy scoring and recorded historical totals.

The scoring reconstruction audit identified:

| Metric                       | Result |
| ---------------------------- | -----: |
| Historical offensive records | 35,515 |
| Exact PPR scoring matches    | 32,407 |
| Records with discrepancies   |  3,108 |
| Exact reconciliation rate    | 91.25% |
| Quarterback discrepancy rate | 53.45% |

The causes of the discrepancies have not been fully established.

**Required resolution:** Investigate the mismatches, determine which scoring components can be recovered, and establish whether the remaining proxy limitations are acceptable for model training and evaluation.

### DraftKings Model Accuracy

**Status: Open — Model selection pending**

Version 9 model experiments did not establish a meaningful overall improvement over the existing tuned PPR model.

All results below use the 2024 validation season and the DraftKings proxy target.

| Model                                  |    MAE |   RMSE |
| -------------------------------------- | -----: | -----: |
| Phase 3 tuned PPR model                | 4.7546 | 6.5980 |
| DraftKings proxy Random Forest         | 4.7717 | 6.5887 |
| DraftKings bonus-feature Random Forest | 4.7818 | 6.5991 |

The DraftKings bonus-frequency features did not improve overall validation performance.

The initial DraftKings proxy Random Forest remains the Version 9 baseline, but it has not been approved for deployment.

**Required resolution:** Complete independent evaluation, investigate position-specific errors, and define model-selection criteria before integration.

### Feature Availability and Data Leakage

**Status: Open — Additional verification required**

Historical rolling features are calculated using player-season grouping, chronological ordering, and previous-game shifts.

The Version 9 bonus-frequency features passed reconciliation across all 35,515 records.

However, complete end-to-end verification of feature availability at prediction time has not yet been performed.

**Required resolution:** Confirm that all model inputs would have been available before the relevant NFL games, including any external or derived inputs.

### Independent Test-Season Integrity

**Status: Open — Verification required**

The intended chronological split is:

* Training: 2020–2023.
* Validation: 2024.
* Reserved test: 2025.

Before using 2025 as an independent final evaluation, verify that its results did not influence earlier model selection, feature selection, or hyperparameter tuning.

**Required resolution:** Audit the model-development history and confirm the independence of the reserved test season.

### DFS Dashboard Integration

**Status: Open — Not yet implemented**

The Version 9 experimental models have not been integrated into the existing Streamlit DFS dashboard.

The dashboard's existing slate import, lineup optimization, locking, exclusion, kickoff restrictions, and human approval workflows must remain intact.

**Required resolution:** Define a dedicated model inference interface, validate its outputs, and complete integration and regression testing before deployment.

### DraftKings and FanDuel Data Coverage

**Status: Open — Additional validation required**

Historical nflverse statistics do not provide a complete, verified archive of DraftKings and FanDuel slate salaries.

Live salary ingestion, historical salary coverage, platform-specific scoring, and slate completeness require additional verification.

**Required resolution:** Establish reliable salary and roster-rule data sources and validate them against the relevant platform requirements.

### Regression Testing

**Status: Open — Full regression rerun required**

Four Version 9 DraftKings scoring tests passed.

The last recorded full-suite checkpoint predates Version 9:

```text
990 passed
```

This is a historical checkpoint, not a current full-suite result.

**Required resolution:** Run the complete regression suite and resolve any failures before approving Version 9 integration.

---

## Historical Calibration

This remains the largest intelligence-quality gap. Cortex and the fantasy ranking model have not yet been comprehensively replayed against historical NFL seasons to quantify recommendation, ranking, confidence, propagation, and projection accuracy.

Needed work:
- Historical season replay.
- Ranking-vs-outcome measurement.
- Recommendation-vs-outcome measurement.
- Projection calibration.
- Source reliability measurement.
- Position-specific thresholds.
- Confidence-vs-outcome analysis.
- Relationship-propagation effectiveness.

## Draft Assistant — Advisory Only

The current roster-aware Draft Assistant is intentionally conservative.

Current limitations:
- Roster needs use starter-oriented defaults of QB 1, RB 2, WR 2, TE 1 unless a custom target service is supplied.
- Roster needs do not yet account for league-specific FLEX, superflex, bench, kicker, or DST requirements.
- Roster advice is presentation-only and does not reorder Best Available or Best Value.
- Position scarcity and tier drop-off are not yet included in a unified "Best Fit Right Now" recommendation.
- Draft stage / current pick context is not yet part of roster advice.
- Live draft state is held in Streamlit session state and is not yet a durable multi-session draft repository.

These are deliberate boundaries rather than regressions. Best Fit, positional scarcity, Pick Timing, and Wait Risk are implemented as separate advisory capabilities. Further work is needed to unify their contextual signals and support additional league-specific roster configurations.

## Ranking and Projection Calibration

Projected production is now included in the production ranking model at its configured weight, but that weight still requires outcome-based calibration over a larger historical sample.

The current architecture protects against accidental double-counting: downstream tier, Best Available, Best Value, roster, and presentation layers should consume the production score rather than independently applying projection weight again.

## Player and Signal Coverage

The ingestion/runtime pipeline is operational; remaining gaps are mostly interpretation and identity coverage.

- Some headlines contain no resolvable player.
- Rare aliases and deep-roster players can still be missed.
- Some stories remain `unknown_impact` because deterministic classification is intentionally conservative.
- Structured injury, transaction, practice, snap, route, and red-zone evidence can be expanded.

## Advisor Intent Coverage

General Advisor behavior is strongest for questions that clearly identify players. Broader fantasy intent still needs richer routing and context.

Examples needing continued improvement:
- start/sit questions,
- waiver prioritization,
- multi-player comparisons,
- trade evaluation,
- DST streaming,
- multi-week add/drop recommendations.

The live Draft Assistant now has roster-aware context, but that logic is not yet unified with every natural-language Advisor intent.

## Dual Presentation / Cortex Scoring Paths

Some Streamlit surfaces still consume the established `data_ingest.player_scores` map while Cortex owns the persistent multidimensional intelligence model.

This remains a compatibility concern. Presentation should continue moving toward engine/domain-owned contracts where practical without creating another scoring engine in the UI.

## Knowledge Graph UI

The graph viewer is operational as a first pass, but dense relationship sets can be difficult to inspect.

Future improvements:
- stronger relationship filtering,
- evidence-path inspection,
- historical relationship changes,
- improved large-neighborhood navigation,
- additional layout controls.

## Commissioner Analytics

The Commissioner Suite is operational, but deeper visual analytics remain future work, including schedule fairness, strength of schedule, Luck Index, and richer historical team-performance analysis.

## Persistence / Scalability

Cortex core state uses repository-backed local JSON/JSONL implementations while parts of the live article/signal path can use Supabase. This is appropriate for current development but is not the final scale-out design.

Long-term needs:
- production database strategy,
- transactional writes where required,
- efficient historical queries,
- concurrent/background processing,
- repository migration tooling,
- retention and backup policies.

## Multi-process / Multi-user Runtime

The current Streamlit session model is suitable for local single-user development. A future multi-worker or multi-user deployment will need explicit coordination around shared persistent state, concurrent writes, caching, draft sessions, and background ingestion.

## Provider Reliability

Provider isolation, retry/backoff, fail-open downstream processing, and ingestion observability exist. Live providers can still experience network, schema, rate-limit, or upstream availability changes outside GridironGPT's control.

## Deployment

Production deployment is not yet the current acceptance target. Authentication, background scheduling, worker topology, secrets management, monitoring, backups, and deployment automation remain productionization work.

## Branch / Release Reconciliation

`develop/v1.1` remains the established development branch for the original season-long platform. The DFS capstone is developed separately on dfs-capstone. Changes between these branches require deliberate reconciliation before merging.

## Current Regression Baseline

Last recorded full-suite checkpoint:

```text
990 passed
```

This checkpoint predates Version 9.

The full regression suite must be rerun before Version 9 integration or deployment.
