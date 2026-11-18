# Phase 04 prototype validation

## Scope and result

Validated November 17, 2026, in Fred's local environment.

- Focused DFS suite: 13 passed.
- Main suite: 1,014 passed, one dependency deprecation warning.
- The main suite excluded tests/test_profile_builder.py because it requires external phredenv code unavailable in this project.
- Manual synthetic lineup demonstration completed successfully.

The synthetic workflow requires no real dataset or model.
No live deployment, profitability result, or validated live DFS forecasting result is claimed.

## Environment

- Python 3.13.5
- Streamlit 1.67.0
- pandas 3.0.1
- SciPy 1.18.1
- Project-local .venv

These results establish observed operation on Python 3.13.5;
they do not establish compatibility across all Python versions.

## Automated checks

- Reproducible fixture bytes and importer-to-solver integration.
- Nine unique players, valid slot positions, salary within cap.
- Requested QB lock retained and excluded WR omitted.
- No-QB, over-cap, conflicting constraints, wrong-slot,
  started-game, and unknown-kickoff rejection.
- Invalid salary and duplicate player ID rejection.
- Streamlit navigation, synthetic disclosure, automatic completion,
  approval-gated export visibility, and roster clearing.
- Football-context integration test uses a fixed clock to avoid
  dependence on the actual date.

## Manual demonstration results

- Application opened successfully.
- Synthetic source CSV downloaded as synthetic_dk_classic.csv.
- Synthetic QB 01 retained as the locked QB.
- Synthetic WR 12 excluded from the completed lineup.
- Completed lineup contained nine unique players in valid slots.
- Exported salary totaled $49,300, below the $50,000 cap.
- Lineup completion took under one second by user observation;
  this was not an instrumented benchmark.
- Human approval enabled the lineup CSV export.
- gridirongpt_dk_research_lineup.csv contained nine player rows.
- Clearing the roster emptied the selections and removed the
  lineup export button.

Synthetic points are fictional test inputs, not model outputs.
Historical model evaluation remains separate evidence.
The downloadable CSV is a research export, not guaranteed
site-upload format.

## Reproduce

From /home/phredo/projects/gridirongpt-phase04/gridiron_gpt:

    python -m pytest -q --ignore=tests/test_profile_builder.py

    python -m pytest -q gridiron_streamlit_demo/test_phase4.py gridiron_streamlit_demo/test_dk_scoring.py

    python -m streamlit run gridiron_streamlit_demo/app.py

## Remaining submission work

- Prepare a concise Phase 04 progress report.
- Save the updated documentation in a final repository commit.
- Package that commit and verify the package contents.
- Confirm the deliverables against the actual assignment requirements.

The supplied validation checklist does not prescribe public hosting.
gridirongpt-classroom was outside the scope of this work.

## Trained model integration

The historical workflow was verified using the copied Phase 3
Random Forest model and processed player-week dataset.

- scikit-learn pinned to 1.8.0 to match the saved model.
- Direct workflow generated 355 predictions for 2025 Week 1
  without model-version warnings.
- Predictions appeared in the Player Projections interface.
- Exported historical CSV contained 355 rows with Player, Pos,
  Projected PPR, Actual PPR, and Absolute error columns.
- No blank values were found in those exported columns.
- Main and demo test suites passed together after the dependency
  change, with the external phredenv test still excluded.

This verifies historical model execution and export. It does not
establish live DraftKings forecasts or model-driven lineup
optimization. Predictions remain standard-PPR estimates.

The model and processed dataset are included under data/dfs.
