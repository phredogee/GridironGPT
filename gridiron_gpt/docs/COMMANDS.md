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
878 passed
```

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

---

## Phase 5 - Portable Windows Commands (2026-11-28)

### Phase 5 Development Workspace (WSL)

```bash
cd ~/projects/gridirongpt-phase05/gridiron_gpt
git branch --show-current
git status --short
```

Expected branch: phase05-final.

### Switch from Windows PowerShell to WSL

```powershell
wsl
```

### Return from WSL to Windows PowerShell

```bash
exit
```

### Portable Windows Runtime Verification (PowerShell)

```powershell
Set-Location C:\GridironGPT_Phase05
.\runtime\python.exe --version
```

### Manual Application Startup (PowerShell)

```powershell
Set-Location C:\GridironGPT_Phase05\application\gridiron_gpt
..\..\runtime\python.exe -m streamlit run gridiron_streamlit_demo/app.py --server.address 127.0.0.1 --server.port 8505 --browser.gatherUsageStats false
```

Application URL: http://127.0.0.1:8505

### Standard Application Startup

Double-click START_GRIDIRONGPT.bat.

The launcher uses relative paths and does not require
system-installed Python or WSL.

### Stop Application

Press Ctrl+C in the running application terminal.

### Check Package Size (PowerShell)

```powershell
Set-Location C:\GridironGPT_Phase05
$size = (Get-ChildItem -Recurse -File | Measure-Object -Property Length -Sum).Sum
"{0:N2} GB" -f ($size / 1GB)
```

### Inspect Windows Reparse Points (PowerShell)

```powershell
Get-ChildItem "C:\GridironGPT_Phase05" -Recurse -Force -Attributes ReparsePoint |
    Select-Object FullName, LinkType, Target
```

Expected result: no output.

### Inspect Git Symbolic Links (WSL)

```bash
git ls-files -s | awk '$1 == "120000" {print $4}'
```

### Copy Portable Package (PowerShell)

```powershell
robocopy "C:\GridironGPT_Phase05" "C:\GridironGPT_USB_Test_v2" /E /R:1 /W:1
```

Inspect the Robocopy summary for failed files,
failed directories, and mismatches.

### Portable Build Validation

- Launch application from a relocated directory.
- Verify offline application startup.
- Generate a valid nine-player synthetic lineup.
- Verify salary cap enforcement.
- Approve lineup and export CSV.
- Generate historical 2025 Week 1 predictions.
- Verify 355 historical prediction records.
- Export historical prediction CSV.

### Packaging Notes

- Windows package contains physical copies of 21
  originally symbolic-linked components.
- One broken embeddings link is excluded.
- Original repository symbolic links remain unchanged.
- Rebuilding from Git requires repeating the symbolic
  link correction before Windows distribution.
- Physical USB and classroom compatibility tests
  remain pending.

### Phase 5 Development Environment and Regression Testing (2026-11-28)

#### Navigate to Phase 5 Workspace

```bash
cd ~/projects/gridirongpt-phase05/gridiron_gpt/gridiron_gpt
```

#### Create Dedicated Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Verify Environment

```bash
git branch --show-current
python --version
which python
```

#### Install CPU-Only PyTorch

```bash
python -m pip install "torch==2.15.0+cpu" \
    --index-url https://download.pytorch.org/whl/cpu
```

#### Install Application and Testing Dependencies

```bash
python -m pip install \
    -r requirements.txt \
    -r requirements-dev.txt \
    -r gridiron_streamlit_demo/requirements.txt \
    "streamlit==1.67.0" \
    "scipy==1.18.1"
```

#### Verify Dependency Integrity

```bash
python -m pip check
```

Expected result: No broken requirements found.

#### Run Focused DFS Tests

```bash
python -m pytest \
    gridiron_streamlit_demo/test_phase4.py \
    gridiron_streamlit_demo/test_dk_scoring.py -v
```

Validated result: 13 passed in 3.36 seconds.

#### Run Broader Regression Tests

```bash
python -m pytest tests/ \
    --ignore=tests/test_profile_builder.py -q
```

Validated result: 1,014 passed, 1 warning in 18.43 seconds.

#### Run Combined Regression Suite

```bash
python -m pytest tests/ \
    gridiron_streamlit_demo/test_phase4.py \
    gridiron_streamlit_demo/test_dk_scoring.py \
    --ignore=tests/test_profile_builder.py -q
```

Validated result: 1,027 passed, 1 warning in 19.20 seconds.

#### Reproducibility Notes

- Python 3.13.5 was used for WSL regression testing.
- CPU-only PyTorch avoids unnecessary CUDA dependencies.
- Revised requirements passed dependency resolution dry run.
- The consolidated installation procedure above has not yet
  been tested in a separate clean environment.
- The external profile-builder test remains excluded.
- These commands apply to WSL development, not the portable
  Windows runtime.


## Phase 5 Security Validation - November 29, 2026

### Post-remediation regression tests

    python -m pytest tests/ gridiron_streamlit_demo/test_phase4.py gridiron_streamlit_demo/test_dk_scoring.py --ignore=tests/test_profile_builder.py -q

Result: 1,027 passed.

### Safe repository change inspection

    git status --short
    git diff --stat

Avoid displaying unredacted historical configuration diffs
that may contain removed credentials.


## Phase 5 Final Demonstration Procedure - December 1, 2026

### Windows portable application launch

    Set-Location C:\GridironGPT_USB_Test_v2
    .\START_GRIDIRONGPT.bat

Browser address: http://127.0.0.1:8505

### Synthetic lineup demonstration

1. Navigate to Lineup Lab.
2. Select Built-in synthetic slate.
3. Select Demo simulation.
4. Lock Synthetic QB 01.
5. Exclude Synthetic WR 12.
6. Generate optimized lineup.
7. Verify roster and salary constraints.
8. Approve and export lineup CSV.

### Historical model demonstration

1. Navigate to Player Projections.
2. Select season 2025 and week 1.
3. Include QB, RB, WR and TE.
4. Run the historical agent pipeline.
5. Verify 355 predictions.
6. Export historical projections CSV.

### Offline demonstration

Disconnect internet access and repeat both workflows.
Both workflows passed offline validation on the development PC.


## Phase 5 Final Portable Deployment - December 4, 2026

### Windows PowerShell - Start Application

    Set-Location C:\GridironGPT_Phase05
    .\START_GRIDIRONGPT.bat

Browser address: http://127.0.0.1:8505

### Windows PowerShell - Start USB Application

Replace F: with the actual USB drive letter.

    Set-Location F:\GridironGPT_Phase05
    .\START_GRIDIRONGPT.bat

### Windows PowerShell - Verify Portable PyArrow

    Set-Location C:\GridironGPT_Phase05
    .\runtime\python.exe -c "import pyarrow; print(pyarrow.__version__)"

### Windows PowerShell - Compare Native DLL Integrity

    Get-FileHash "C:\GridironGPT_Phase05\runtime\Lib\site-packages\pyarrow\arrow_compute.dll"
    Get-FileHash "F:\GridironGPT_Phase05\runtime\Lib\site-packages\pyarrow\arrow_compute.dll"

Matching SHA-256 hashes indicate matching file contents.

### Windows PowerShell - Verify Root README

    Get-Item "C:\GridironGPT_Phase05\README.md"
    Get-Content "C:\GridironGPT_Phase05\README.md" -Tail 25

### Stop Application

Press Ctrl+C in the application terminal.
Confirm termination if prompted.
