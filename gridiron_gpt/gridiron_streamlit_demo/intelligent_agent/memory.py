"""Persistent SQLite memory for agent strategy learning."""

import sqlite3
from contextlib import closing
from pathlib import Path
from datetime import datetime, timezone
import math


STRATEGIES = (
    "max_projection",
    "best_value",
    "balanced",
)


class MemoryAgent:

    def __init__(self, db_path="agent_memory.db"):
        self.db_path = Path(db_path)
        self.initialize()

    def connect(self):
        return sqlite3.connect(self.db_path)

    def initialize(self):
        with closing(self.connect()) as conn, conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS strategy_stats (
                    strategy TEXT PRIMARY KEY,
                    trials INTEGER NOT NULL DEFAULT 0,
                    total_reward REAL NOT NULL DEFAULT 0
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS feedback_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    strategy TEXT NOT NULL,
                    reward REAL NOT NULL,
                    reason TEXT,
                    created_at TEXT NOT NULL
                )
            """)

            conn.executemany("""
                INSERT OR IGNORE INTO strategy_stats (strategy)
                VALUES (?)
            """, [(strategy,) for strategy in STRATEGIES])

    def record_feedback(self, strategy, reward, reason=""):
        if strategy not in STRATEGIES:
            raise ValueError("Unknown strategy.")

        reward = float(reward)

        if not math.isfinite(reward):
            raise ValueError("Reward must be finite.")

        timestamp = datetime.now(timezone.utc).isoformat()

        with closing(self.connect()) as conn, conn:
            conn.execute("""
                INSERT INTO feedback_history
                (strategy, reward, reason, created_at)
                VALUES (?, ?, ?, ?)
            """, (strategy, reward, reason, timestamp))

            conn.execute("""
                UPDATE strategy_stats
                SET trials = trials + 1,
                    total_reward = total_reward + ?
                WHERE strategy = ?
            """, (reward, strategy))

    def get_stats(self):
        with closing(self.connect()) as conn, conn:
            rows = conn.execute("""
                SELECT strategy, trials, total_reward
                FROM strategy_stats
                ORDER BY strategy
            """).fetchall()

        return {
            strategy: {
                "trials": trials,
                "total_reward": total,
                "average_reward": total / trials if trials else 0.0
            }
            for strategy, trials, total in rows
        }

    def get_history(self):
        with closing(self.connect()) as conn, conn:
            conn.row_factory = sqlite3.Row

            rows = conn.execute("""
                SELECT *
                FROM feedback_history
                ORDER BY id DESC
            """).fetchall()

        return [dict(row) for row in rows]
