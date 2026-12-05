# GridironGPT Known Issues

This file tracks active limitations only. Completed work belongs in `CHANGELOG.md`.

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

These are deliberate boundaries rather than regressions. The next planned milestone is a tested Best Fit advisory service downstream of production rankings.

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

`develop/v1.1` is the current development source of truth. Release preparation still needs a deliberate review of divergence with `main` and any stale experimental branches before merge/tag work. Documentation or code from older branches should not be reintroduced blindly when it conflicts with the current ranking and draft-state architecture.

## Current Regression Baseline

```text
869 passed
```

This is the protected regression boundary for the current roster-aware Draft Assistant architecture.

---

## Phase 5 - Portable Windows Known Issues (2026-11-28)

### Resolved: Windows Symbolic Link Compatibility
- PowerShell Copy-Item failed on Linux symbolic links.
- Identified 22 symbolic links in the portable package.
- Replaced 21 valid links with physical copies.
- Excluded one broken embeddings link.
- Verified absence of Windows reparse points.
- Robocopy transferred 15,469 files with zero failures.
- Original Git repository structure remains unchanged.

### Open: Broken Embeddings Symbolic Link
- Path: gridiron_gpt/gridiron_gpt/embeddings
- Target: ../embeddings
- Target does not exist in the Phase 5 workspace.
- No direct embeddings references found in the DFS demo.
- Excluded from the portable Windows package only.
- Impact on unrelated application features remains unverified.

### Open: USB Portability
- Directory relocation and application startup passed.
- Physical USB execution remains untested.
- Different drive-letter compatibility requires validation.
- Full relocated functional regression requires confirmation.

### Open: Classroom Computer Compatibility
- Windows x64 is the intended deployment environment.
- Classroom security policies remain unknown.
- Executable restrictions may prevent portable startup.
- Backup demonstration materials will mitigate this risk.

### Open: Build Reproducibility
- Portable package was assembled manually.
- Dependency versions have been documented.
- Automated packaging and symbolic link resolution
  remain future improvements.

### Open: Final Regression Testing
- Offline functional testing passed.
- Final automated regression suite remains pending.
- Unrelated season-long functionality has not been
  fully validated in the portable environment.

### Current DFS Scope Limitations
- Synthetic slate projections are demonstration inputs.
- Historical model predictions are not live forecasts.
- Historical predictions and synthetic optimization
  remain separate workflows.
- FanDuel integration is not implemented.
- Profitability has not been established.
- CSV exports are research artifacts.

### Phase 5 Regression Testing Issues (2026-11-28)

#### Resolved: Missing Semantic Retrieval Dependencies

- Severity: Medium.
- Missing sentence-transformers prevented broader test collection.
- Installed CPU-only PyTorch 2.15.0+cpu.
- Installed sentence-transformers 6.3.0.
- Installed transformers 5.23.0.
- Updated requirements.txt with missing dependency declarations.
- Resolution verified through successful regression testing.

#### Resolved: Click Dependency Version Conflict

- Severity: Medium.
- Original requirement pinned Click to 8.2.1.
- Hugging Face Hub requires Click >=8.4.2 and <9.0.0.
- Updated requirements.txt to Click 8.5.1.
- Dependency integrity and regression testing passed.

#### Open: Starlette Deprecation Warning

- Severity: Low.
- Starlette testclient references anyio.abc.BlockingPortal.
- Warning does not prevent successful test execution.
- Defer dependency upgrades until after final presentation.

#### Open: External Profile Builder Dependency

- Severity: Low for the capstone DFS workflow.
- tests/test_profile_builder.py requires external phredenv code.
- Test remains excluded from the combined regression suite.
- Complete repository test coverage is not claimed.

#### Open: Clean Installation Reproducibility

- Severity: Medium.
- Revised dependency resolution dry run passed.
- Consolidated installation procedure requires separate validation.
- Transitive dependencies are not fully locked.

#### Open: Portable Windows Environment Differences

- Severity: Low.
- WSL uses NumPy 2.4.2 and Python 3.13.5.
- Portable Windows uses NumPy 2.5.5 and Python 3.12.9.
- Environments require independent functional validation.
- Physical USB and classroom compatibility remain unverified.

#### Validation Summary

- Combined regression suite: 1,027 passed.
- Failed tests: zero.
- Execution time: 19.20 seconds.
- Warnings: one.
- Dependency integrity: passed.
- No application source code changes required.


## Phase 5 Security Limitations - November 29, 2026

- Historical Slack webhook references remain in Git history.
- Original Slack account is no longer available.
- Webhook revocation has not been verified.
- Credential scans are heuristic, not comprehensive.
- Encoded or compressed credentials may evade detection.
- Pillow AWS-like matches are consistent with embedded font data.
- Official Pillow distribution integrity was not independently verified.
- Historical dataset redistribution permissions remain unverified.
- Downstream Slack behavior with an empty webhook remains unverified.
- Physical USB and classroom compatibility remain unverified.


## Phase 5 Final Validation Limitations - December 1, 2026

- Physical USB execution remains unverified.
- Classroom computer compatibility remains unverified.
- Independent peer testing remains unverified.
- Synthetic lineup players are fictional by design.
- Historical predictions are not live NFL forecasts.
- Real-player model integration with the optimizer remains future work.
- FanDuel optimization is not implemented.
- Historical credential exposure and revocation limitations remain open.
- Automated test results do not establish complete code coverage.


## Phase 5 Final Delivery Limitations - December 4, 2026

This section updates the physical USB status documented earlier.

### Resolved

- Physical USB application startup failure.
- PyArrow initialization failure caused by a mismatched DLL.
- Application startup confirmed after DLL replacement.

### Outstanding

- Root cause of USB file mismatch remains unconfirmed.
- Complete USB file-integrity verification remains outstanding.
- Full historical and lineup workflows on physical USB have
  not been independently reconfirmed.
- Classroom computer compatibility remains unverified.
- Independent peer testing remains unconfirmed.
- Historical credential revocation remains unverified.
- Historical dataset redistribution permissions remain unverified.
- Fresh source-only installation remains unverified.
- One externally dependent regression test file remains excluded.
- Automated test results do not establish complete code coverage.
- Live DFS projections and FanDuel optimization remain future work.
- Final submission archive verification remains pending.

### Academic Delivery

The current application is a functional research prototype,
not a production-ready commercial DFS platform.
