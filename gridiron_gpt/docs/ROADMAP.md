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

---

## Phase 5 - Final Capstone Delivery

### November 28 - Portable Application
- [x] Create dedicated Phase 5 branch.
- [x] Establish portable Windows runtime.
- [x] Install isolated dependencies.
- [x] Create double-click launcher.
- [x] Validate offline functionality.
- [x] Resolve Windows symbolic link issues.
- [x] Verify successful directory transfer.
- [x] Verify relocated application startup.
- [ ] Complete project documentation updates.

### November 29 - Final Application Validation
- [ ] Complete relocated functional regression testing.
- [ ] Review application code and dependencies.
- [ ] Run final automated regression tests.
- [ ] Review portable package contents and security.
- [ ] Document final validation results.

### November 30 - Application Finalization
- [ ] Address remaining defects.
- [ ] Review user interface and usability.
- [ ] Conduct peer testing where possible.
- [ ] Finalize application release candidate.

### December 1 - Final Documentation
- [ ] Complete user guide.
- [ ] Complete final technical report.
- [ ] Prepare portfolio materials.
- [ ] Document model results and limitations.

### December 2 - Presentation Development
- [ ] Create final PowerPoint presentation.
- [ ] Prepare architecture diagrams.
- [ ] Prepare model performance visualizations.
- [ ] Develop live demonstration sequence.
- [ ] Create backup demonstration materials.

### December 3 - Presentation Readiness
- [ ] Transfer application to USB drive.
- [ ] Validate USB execution.
- [ ] Test on another Windows computer if available.
- [ ] Verify offline demonstration.
- [ ] Rehearse 20-minute presentation.
- [ ] Prepare potential Q&A responses.

### December 4 - Live Presentation
- [ ] Deliver formal capstone presentation.
- [ ] Demonstrate working application.
- [ ] Complete Q&A session.

### December 5 - Final Submission
- [ ] Verify all required deliverables.
- [ ] Create final submission archive.
- [ ] Verify archive integrity.
- [ ] Submit to Canvas before 11:59 PM.

### Scope Protection
- Preserve Phase 4 submission.
- Preserve Classroom Edition.
- Avoid unnecessary feature expansion before presentation.
- Prioritize reliability, reproducibility, and documentation.

### Phase 5 Regression Testing Progress (2026-11-28)

#### Completed

- [x] Create dedicated Phase 5 virtual environment.
- [x] Install application and testing dependencies.
- [x] Identify missing semantic retrieval dependencies.
- [x] Install CPU-only PyTorch.
- [x] Resolve Click dependency version conflict.
- [x] Update main requirements file.
- [x] Verify dependency integrity.
- [x] Validate revised dependency resolution through dry run.
- [x] Pass all 13 focused DFS tests.
- [x] Pass all 1,014 broader regression tests.
- [x] Pass combined suite of 1,027 tests.

#### Remaining

- [ ] Complete documentation updates and GitHub backup.
- [ ] Review portable application security and contents.
- [ ] Complete relocated application functional testing.
- [ ] Prepare reproducible portable build procedure.
- [ ] Complete application usability and peer testing.
- [ ] Create end-user guide.
- [ ] Complete final technical report.
- [ ] Prepare portfolio materials.
- [ ] Create final presentation slides.
- [ ] Prepare backup demonstration materials.
- [ ] Validate physical USB deployment.
- [ ] Verify compatibility on another Windows computer.
- [ ] Rehearse live presentation.
- [ ] Deliver December 4 presentation.
- [ ] Submit final deliverables by December 5 at 11:59 PM.

#### Schedule Status

Automated regression testing was completed on November 28,
one day ahead of the planned schedule.

The remaining validation and presentation milestones are
still required before final delivery.


## Phase 5 Security Milestone - November 29, 2026

- [x] Repository credential audit
- [x] Hardcoded credential remediation
- [x] Environment variable validation
- [x] Post-remediation regression testing
- [x] Windows package sanitization
- [x] Obsolete package cleanup
- [x] Distribution content inventory
- [x] Binary credential pattern scan
- [x] False-positive assessment
- [ ] Historical credential revocation
- [ ] Final relocated application functional testing
- [ ] Physical USB validation
- [ ] Final presentation rehearsal


## Phase 5 Final Validation Milestone - December 1, 2026

- [x] Relocated application startup
- [x] Synthetic slate generation
- [x] Player locking and exclusion
- [x] Lineup optimization
- [x] Salary cap compliance
- [x] Human approval enforcement
- [x] Lineup CSV export
- [x] Historical model execution
- [x] Historical prediction CSV export
- [x] Offline application validation
- [ ] Final user guide
- [ ] Final technical report
- [ ] Presentation slides
- [ ] Backup demonstration materials
- [ ] Physical USB validation
- [ ] Presentation rehearsal
- [ ] Final submission package


## Phase 5 Final Delivery Checklist - December 4, 2026

This checklist supersedes earlier Phase 5 milestone status entries.

- [x] Final application development
- [x] Historical machine learning integration
- [x] Synthetic lineup optimization
- [x] Human-in-the-loop approval workflow
- [x] Automated regression testing
- [x] Security review and application sanitization
- [x] Portable Windows runtime
- [x] Relocated Windows application validation
- [x] Offline application validation
- [x] Physical USB startup validation
- [x] USB DLL repair
- [x] Final user guide
- [x] Final technical report
- [x] Final presentation slides
- [x] Presentation speaker notes
- [x] Backup demonstration materials
- [x] Demonstration screenshots
- [x] Sample CSV exports
- [x] Portable package root README
- [x] Persistent project documentation updates
- [ ] Final repository synchronization
- [ ] Final submission package
- [ ] Submission archive integrity verification
- [ ] Canvas submission confirmation

### Additional Validation and Future Work

- [ ] Complete USB file-integrity verification
- [ ] Cross-computer compatibility testing
- [ ] Independent peer testing confirmation
- [ ] Presentation and classroom demonstration confirmation
- [ ] Historical credential revocation verification
- [ ] Independent clean source installation
- [ ] Historical data redistribution review
- [ ] Live player projection integration
- [ ] FanDuel optimization
- [ ] Production deployment hardening
