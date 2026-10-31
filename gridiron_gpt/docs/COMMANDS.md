# GridironGPT Useful Commands

## Pull Current Development Branch

```bash
git pull --ff-only origin develop/v1.1
```

## Confirm Branch and Working Tree

```bash
git branch --show-current
git status
```

## Full Regression Suite

Run after every significant code or architecture change:

```bash
pytest -q
```

Current verified checkpoint:

```text
990 passed
```

Historical full-suite checkpoint. The complete regression suite must be rerun before approving Version 9 integration.

## Draft Assistant Tests

```bash
pytest -q tests/test_fantasy_draft_pool_service.py
pytest -q tests/test_fantasy_roster_needs_service.py
pytest -q tests/test_fantasy_roster_advice_service.py
pytest -q tests/test_fantasy_best_fit_service.py
pytest -q tests/test_fantasy_best_fit_view.py
```

These cover drafted-player filtering, Best Available / Best Value behavior, roster deficits/advice, Best Fit ordering, production-score immutability, and Best Fit explanation semantics.

## Launch GridironGPT

From the inner `gridiron_gpt` project directory:

```bash
streamlit run apps/streamlit/Home.py
```

Use Draft Mode on the Fantasy Rankings page to validate:
- drafted players disappear from recommendation pools,
- `Mine` assigns a player to My Team,
- roster-needs counts update,
- Best Available / Best Value ordering remains stable,
- Best Fit Right Now responds to roster context,
- advisory reasons remain understandable.

## Fantasy Ranking Inspection

```bash
PYTHONPATH=. python scripts/inspect_fantasy_ranking_model.py --scoring ppr --limit 50
```

## Ingestion Runtime Tests

```bash
pytest tests/test_ingestion_service.py -v
pytest tests/test_ingestion_runtime.py -v
pytest tests/test_ingestion_cortex_pipeline.py -v
```

## Ingestion Smoke Test

```bash
python scripts/smoke_nfl_news_ingestion.py
```

Live provider availability can make this less deterministic than the unit/integration suite.

## Commissioner Suite Tests

```bash
pytest tests/test_commissioner_suite.py tests/test_league_exports.py -v
```

## DFS Capstone — Version 9 Development Commands

The DFS capstone is developed on the `dfs-capstone` branch.

These commands assume execution from the repository directory containing the `scripts/` and `gridiron_streamlit_demo/` directories, with the Python virtual environment activated.

### Confirm DFS Development Branch

```bash
git branch --show-current
git status --short
```

Expected development branch:

```text
dfs-capstone
```

Do not switch branches with uncommitted changes unless those changes have been safely preserved.

### Build Historical Player-Week Dataset

```bash
python scripts/build_dfs_player_week_dataset.py
```

This script builds the canonical historical player-week data used by the DFS modeling pipeline.

Historical source coverage: 2020–2025 NFL regular seasons.

### Build DraftKings Scoring Targets

```bash
python scripts/build_dfs_dk_scoring_targets.py
```

Expected output:

```text
data/dfs/processed/dfs_offense_dk_proxy_2020_2025_reg.parquet
```

The historical target is `dk_points_proxy`.

This target approximates DraftKings offensive fantasy scoring and does not represent verified official DraftKings results.

### Build DraftKings Bonus Features

```bash
python scripts/build_dfs_dk_features.py
```

Expected output:

```text
data/dfs/processed/dfs_offense_dk_features_2020_2025_reg.parquet
```

Additional features:

* `dk_pass_300_rate_prev5`
* `dk_rush_100_rate_prev5`
* `dk_rec_100_rate_prev5`

These features are calculated using previous-game observations.

### Train DraftKings Proxy Baseline

```bash
python scripts/train_dfs_dk_proxy_models.py
```

Primary model artifact:

```text
data/dfs/models/phase4_dk/dk_proxy_random_forest.joblib
```

Recorded 2024 validation results:

| Metric |  Value |
| ------ | -----: |
| MAE    | 4.7717 |
| RMSE   | 6.5887 |

### Train DraftKings Bonus-Feature Experiment

```bash
python scripts/train_dfs_dk_bonus_model.py
```

Experimental model artifact:

```text
data/dfs/models/phase4_dk/bonus_experiment/dk_bonus_random_forest.joblib
```

Recorded 2024 validation results:

| Metric |  Value |
| ------ | -----: |
| MAE    | 4.7818 |
| RMSE   | 6.5991 |

The bonus-feature model did not improve overall validation accuracy relative to the DraftKings proxy baseline.

Neither Version 9 model has been approved for production deployment.

### Run DraftKings Scoring Tests

```bash
PYTHONPATH=gridiron_streamlit_demo:. python -m pytest -q gridiron_streamlit_demo/test_dk_scoring.py
```

Last recorded Version 9 result:

```text
4 passed
```

### Run Full Regression Suite

```bash
python -m pytest -q
```

The last recorded full-suite checkpoint predates Version 9.

A fresh full regression run is required before integration or deployment.

### Inspect Version 9 Changes

```bash
git status --short
git diff --stat
git diff --check
```

Review modified files before staging or committing.

Avoid staging generated datasets, trained model artifacts, backups, downloaded archives, or Windows `Zone.Identifier` files unless explicitly intended.

### Version 9 Integration Boundary

The existing season-long ranking and draft functionality must remain unchanged.

The DraftKings projection models are experimental and are not connected to the production DFS dashboard.

Any future integration requires independent model evaluation, regression testing, and verification of existing lineup optimization constraints.

## Recommended Development Checkpoint

```bash
git status
pytest -q
streamlit run apps/streamlit/Home.py
```

When the suite and smoke test are clean:

```bash
git add <changed-files>
git commit -m "<message>"
git push origin develop/v1.1
```

Do not force-push or overwrite the development branch when a normal fast-forward workflow is available.
