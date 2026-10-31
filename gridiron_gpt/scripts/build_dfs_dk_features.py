"""Build leakage-safe DraftKings-specific historical features."""

from pathlib import Path

import pandas as pd

SOURCE = Path(
    "data/dfs/processed/dfs_offense_dk_proxy_2020_2025_reg.parquet"
)

OUTPUT = Path(
    "data/dfs/processed/dfs_offense_dk_features_2020_2025_reg.parquet"
)

BONUS_FEATURES = {
    "passing_yards": ("dk_pass_300_rate_prev5", 300),
    "rushing_yards": ("dk_rush_100_rate_prev5", 100),
    "receiving_yards": ("dk_rec_100_rate_prev5", 100),
}


def main():
    df = pd.read_parquet(SOURCE)

    df = df.sort_values(
        ["player_id", "season", "week", "game_id"]
    ).copy()

    for source_column, (feature_name, threshold) in BONUS_FEATURES.items():

        # Identify games where the player earned a yardage bonus.
        earned_bonus = (
            df[source_column] >= threshold
        ).astype(float)

        # Calculate bonus frequency from previous games only.
        df[feature_name] = (
            earned_bonus
            .groupby([df["player_id"], df["season"]])
            .transform(
                lambda series: (
                    series.shift(1)
                    .rolling(window=5, min_periods=1)
                    .mean()
                )
            )
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    df.to_parquet(OUTPUT, index=False)

    print("DRAFTKINGS FEATURE ENGINEERING COMPLETE")
    print(f"Records: {len(df):,}")
    print(f"Output: {OUTPUT}")

    print("\nNew features:")
    for feature_name, _ in BONUS_FEATURES.values():
        print(f"  {feature_name}")

    print("\nCold-start null counts:")
    for feature_name, _ in BONUS_FEATURES.values():
        print(f"  {feature_name}: {df[feature_name].isna().sum():,}")


if __name__ == "__main__":
    main()
