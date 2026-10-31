"""Train a DraftKings proxy model with historical bonus-frequency features."""

from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from train_dfs_projection_models import FEATURES, make_pipeline


DATA_PATH = Path(
    "data/dfs/processed/dfs_offense_dk_features_2020_2025_reg.parquet"
)

OUTPUT_DIR = Path("data/dfs/models/phase4_dk/bonus_experiment")

BONUS_FEATURES = [
    "dk_pass_300_rate_prev5",
    "dk_rush_100_rate_prev5",
    "dk_rec_100_rate_prev5",
]

MODEL_FEATURES = FEATURES + BONUS_FEATURES


def main():
    df = pd.read_parquet(DATA_PATH)

    df = df[df["position"].isin(["QB", "RB", "WR", "TE"])].copy()

    required = MODEL_FEATURES + ["dk_points_proxy", "season"]
    missing = sorted(set(required) - set(df.columns))

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    train = df[df["season"].between(2020, 2023)]
    validation = df[df["season"] == 2024]

    print("DRAFTKINGS BONUS-FEATURE EXPERIMENT")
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

    # Extend the existing preprocessing pipeline with the bonus features.
    preprocessing = model.named_steps["preprocessing"]

    numeric_columns = preprocessing.transformers[0][2]

    preprocessing.transformers = [
        (
            name,
            transformer,
            numeric_columns + BONUS_FEATURES
            if name == "numeric"
            else columns,
        )
        for name, transformer, columns in preprocessing.transformers
    ]

    model.fit(
        train[MODEL_FEATURES],
        train["dk_points_proxy"],
    )

    predictions = model.predict(validation[MODEL_FEATURES])
    actual = validation["dk_points_proxy"]

    mae = mean_absolute_error(actual, predictions)
    rmse = np.sqrt(mean_squared_error(actual, predictions))

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    model_path = OUTPUT_DIR / "dk_bonus_random_forest.joblib"
    joblib.dump(model, model_path)

    metrics = {
        "target": "dk_points_proxy",
        "training_seasons": [2020, 2021, 2022, 2023],
        "validation_season": 2024,
        "validation_rows": len(validation),
        "mae": float(mae),
        "rmse": float(rmse),
        "features": MODEL_FEATURES,
    }

    with open(OUTPUT_DIR / "validation_metrics.json", "w") as file:
        json.dump(metrics, file, indent=2)

    print(f"\nValidation MAE:  {mae:.4f}")
    print(f"Validation RMSE: {rmse:.4f}")
    print(f"\nModel saved: {model_path}")


if __name__ == "__main__":
    main()
