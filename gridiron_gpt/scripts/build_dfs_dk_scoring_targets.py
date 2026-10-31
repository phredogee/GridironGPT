"""Build historical DraftKings offensive scoring proxy targets."""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gridiron_streamlit_demo"))

from dk_scoring import score_observed_offense_proxy


SOURCE = ROOT / "data/dfs/processed/dfs_offense_player_week_2020_2025_reg.parquet"

OUTPUT = ROOT / "data/dfs/processed/dfs_offense_dk_proxy_2020_2025_reg.parquet"

SCORING_FIELDS = [
    "passing_yards",
    "passing_tds",
    "passing_interceptions",
    "rushing_yards",
    "rushing_tds",
    "receiving_yards",
    "receiving_tds",
    "receptions",
]


def main():
    df = pd.read_parquet(SOURCE)

    missing_columns = [
        column for column in SCORING_FIELDS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    results = [
        score_observed_offense_proxy(stats)
        for stats in df[SCORING_FIELDS].to_dict("records")
    ]

    df["dk_points_proxy"] = [
        result[0] for result in results
    ]

    df["dk_proxy_omitted_components"] = [
        ",".join(result[1]) for result in results
    ]

    if df["dk_points_proxy"].isna().any():
        raise ValueError(
            "Some player records could not be scored."
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUTPUT, index=False)

    print("DraftKings historical scoring dataset created.")
    print(f"Records: {len(df):,}")
    print(f"Output: {OUTPUT}")
    print()
    print("DraftKings proxy scoring summary:")
    print(df["dk_points_proxy"].describe().round(2))
    print()
    print("Standard PPR vs. DraftKings proxy:")
    print(
        df[
            ["fantasy_points_ppr", "dk_points_proxy"]
        ].describe().round(2)
    )
    print()
    print(
        "WARNING: DK proxy excludes unavailable scoring "
        "components, including fumbles lost and "
        "two-point conversions."
    )


if __name__ == "__main__":
    main()
