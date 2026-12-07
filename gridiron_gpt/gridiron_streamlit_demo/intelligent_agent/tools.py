"""Controlled tools for synthetic DFS demonstrations."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

DEMO_DIR = Path(__file__).resolve().parent.parent

if str(DEMO_DIR) not in sys.path:
    sys.path.insert(0, str(DEMO_DIR))

from lineup_optimizer import prepare_slate, optimize


class SlateTool:
    """Generate a reproducible synthetic player slate."""

    def fetch(self, season, week):

        rng = np.random.default_rng(season * 100 + week)

        kickoff = pd.Timestamp(
            year=season, month=9, day=1, tz="UTC"
        ) + pd.Timedelta(weeks=week - 1)

        game_date = kickoff.strftime("%m/%d/%Y")

        configuration = {
            "QB": (6, 5000, 7500, 16, 28),
            "RB": (12, 4000, 7000, 9, 24),
            "WR": (15, 3500, 7500, 8, 25),
            "TE": (6, 3000, 5500, 6, 17),
            "DST": (5, 2200, 3500, 4, 12),
        }

        teams = ["ALP", "BET", "GAM", "DEL"]
        rows = []

        for position, config in configuration.items():

            count, low_salary, high_salary, low_pts, high_pts = config

            for i in range(count):

                salary = int(
                    rng.integers(
                        low_salary // 50,
                        high_salary // 50 + 1
                    ) * 50
                )

                points = round(
                    float(rng.uniform(low_pts, high_pts)), 2
                )

                rows.append({
                    "Slate ID": f"{position}-{i+1:02d}",
                    "Player": f"Synthetic {position} {i+1:02d}",
                    "Position": position,
                    "Team": teams[i % len(teams)],
                    "Salary": salary,
                    "Game": f"{game_date} 1:00 PM ET",
                    "DK Avg Pts": points,
                    "Optimization Points": points,
                })

        slate = pd.DataFrame(rows)

        simulated_now = kickoff - pd.Timedelta(days=1)

        return prepare_slate(
            slate,
            now=simulated_now
        )


class OptimizationTool:
    """Apply a selected strategy to the existing MILP solver."""

    def run(self, slate, strategy):

        slate = slate.copy()

        if strategy == "max_projection":
            slate["Strategy Score"] = slate["Demo Points"]

        elif strategy == "best_value":
            slate["Strategy Score"] = slate["Value"]

        elif strategy == "balanced":

            points = slate["Demo Points"]
            value = slate["Value"]

            normalized_points = (
                points / max(float(points.max()), 1e-9)
            )

            normalized_value = (
                value / max(float(value.max()), 1e-9)
            )

            slate["Strategy Score"] = (
                0.7 * normalized_points
                + 0.3 * normalized_value
            )

        else:
            raise ValueError("Unsupported optimization strategy.")

        lineup, error = optimize(
            slate,
            score_col="Strategy Score"
        )

        if error:
            raise RuntimeError(error)

        projections = slate.set_index("Key")["Demo Points"]

        lineup["Projected Points"] = (
            lineup["Key"].map(projections)
        )

        return lineup
