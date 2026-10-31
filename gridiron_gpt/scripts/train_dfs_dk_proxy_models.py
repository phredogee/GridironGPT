"""Train DraftKings proxy projection models without modifying Phase 3."""

from pathlib import Path
import json

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from train_dfs_projection_models import FEATURES, make_pipeline

DATA_PATH = Path(
    "data/dfs/processed/dfs_offense_dk_proxy_2020_2025_reg.parquet"
)

OUTPUT_DIR = Path("data/dfs/models/phase4_dk")
TARGET = "dk_points_proxy"


def main():
    df = pd.read_parquet(DATA_PATH)

    df = df[df["position"].isin(["QB", "RB", "WR", "TE"])].copy()

    required = FEATURES + [TARGET, "season"]
    missing = sorted(set(required) - set(df.columns))

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    train = df[df["season"].between(2020, 2023)]
    validation = df[df["season"] == 2024]

    print("DRAFTKINGS PROXY MODEL")
    print(f"Training records: {len(train):,}")
    print(f"Validation records: {len(validation):,}")

    model = make_pipeline(
        RandomForestRegressor(
            n_estimators=150,
            max_depth=12,
            min_samples_leaf=5,
            random_state=42,
            n_jobs=-1,
        )
    )

    model.fit(train[FEATURES], train[TARGET])

    predictions = model.predict(validation[FEATURES])

    mae = mean_absolute_error(validation[TARGET], predictions)
    rmse = mean_squared_error(validation[TARGET], predictions) ** 0.5

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, OUTPUT_DIR / "dk_proxy_random_forest.joblib")

    metrics = {
        "target": TARGET,
        "validation_season": 2024,
        "validation_rows": len(validation),
        "mae": float(mae),
        "rmse": float(rmse),
        "features": FEATURES,
        "target_limitations": [
            "Missing fumbles lost",
            "Missing two-point conversions",
            "Special-teams touchdown scoring not yet incorporated",
        ],
    }

    with open(OUTPUT_DIR / "validation_metrics.json", "w") as file:
        json.dump(metrics, file, indent=2)

    print(f"\nValidation MAE:  {mae:.4f}")
    print(f"Validation RMSE: {rmse:.4f}")
    print(f"\nModel saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
