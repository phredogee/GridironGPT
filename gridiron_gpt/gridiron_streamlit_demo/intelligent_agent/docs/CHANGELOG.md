# Changelog

## Version 0.1.0 — 2026-12-06

### Added
- Dedicated deep-learning-final Git branch.
- Local Qwen 3.5 4B language-based planning.
- Structured execution plan validation.
- SQLite persistent agent memory.
- Epsilon-greedy multi-armed bandit.
- Reward calculation and feedback history.

### Verified
- Successful natural-language request classification.
- Persistent strategy statistics.
- Feedback history retention.
- Adaptive strategy selection using simulated feedback.

### Known Limitations
- Ollama executable path is currently machine-specific.
- Learning evaluation uses simulated human feedback.
- End-to-end agent integration remains pending.

## Version 1.0.0 - December 6, 2026

### Added

- Integrated intelligent agent coordinator.
- Synthetic player slate generation.
- Three lineup optimization strategies.
- Adaptive strategy selection.
- Streamlit demonstration interface.
- Human acceptance and rejection controls.
- Persistent learning dashboard.
- Timestamped execution audit trail.
- Ten automated regression tests.

### Changed

- Replaced Ollama CLI subprocess integration with
  direct HTTP REST API communication.
- Added configurable Ollama API endpoint.
- Configured deterministic model generation.
- Added explicit model timeout and generation limits.

### Fixed

- Resolved Streamlit language model execution timeouts
  through REST API migration.
- Corrected SQLite connection management using
  contextlib.closing.
- Eliminated observed SQLite resource warnings.

### Verified

- Windows-to-WSL Ollama API connectivity.
- Structured LLM execution plans.
- All three optimization strategies.
- Positive and negative human feedback.
- Persistent memory after database reopening.
- Adaptive exploration and learned preference selection.
- All 10 automated regression tests passed in 0.332 seconds.
- No resource warnings during the final regression test.

### Demonstration Results

| Strategy | Salary | Projected Points | Reward |
|---|---:|---:|---:|
| Balanced | 45500 | 188.59 | 3 |
| Max Projection | 49250 | 191.23 | -1 |
| Best Value | 43950 | 184.85 | -1 |

After simulated feedback was recorded for all three
strategies, the adaptive policy selected Balanced.

### Documentation

- Updated project overview.
- Documented system architecture.
- Updated development roadmap.
- Documented execution commands.
- Documented known limitations.
