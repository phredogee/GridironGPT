"""Automated regression tests for the intelligent agent."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from planner import ExecutionPlan
from memory import MemoryAgent
from feedback import FeedbackAgent
from safety import SafetyAgent
from coordinator import IntelligentCoordinator


class AgentTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = str(Path(self.temp.name) / "test_memory.db")

    def tearDown(self):
        self.temp.cleanup()

    def test_memory_persistence(self):
        memory = MemoryAgent(self.db)
        memory.record_feedback("balanced", 3, "Accepted")

        reopened = MemoryAgent(self.db)
        stats = reopened.get_stats()

        self.assertEqual(stats["balanced"]["trials"], 1)
        self.assertEqual(stats["balanced"]["average_reward"], 3)

    def test_negative_feedback(self):
        memory = MemoryAgent(self.db)
        memory.record_feedback("max_projection", -1, "Rejected")

        stats = memory.get_stats()

        self.assertEqual(
            stats["max_projection"]["average_reward"], -1
        )

    def test_reward_accumulation(self):
        memory = MemoryAgent(self.db)

        memory.record_feedback("balanced", 3, "Accepted")
        memory.record_feedback("balanced", -1, "Rejected")

        stats = memory.get_stats()

        self.assertEqual(stats["balanced"]["trials"], 2)
        self.assertEqual(stats["balanced"]["total_reward"], 2)
        self.assertEqual(stats["balanced"]["average_reward"], 1)

    def test_invalid_strategy(self):
        memory = MemoryAgent(self.db)

        with self.assertRaises(ValueError):
            memory.record_feedback("invalid", 3, "Invalid")

    def test_empty_request(self):
        agent = IntelligentCoordinator(db_path=self.db)
        result = agent.run("")

        self.assertFalse(result.valid)
        self.assertTrue(result.error)

    def test_prohibited_request(self):
        agent = IntelligentCoordinator(db_path=self.db)
        result = agent.run("Submit lineup and deposit money")

        self.assertFalse(result.valid)
        self.assertTrue(result.error)

    def test_balanced_lineup(self):
        agent = IntelligentCoordinator(db_path=self.db)

        plan = ExecutionPlan(
            "optimize_lineup", "balanced", 2025, 10
        )

        with patch("planner.PlanningAgent.plan", return_value=plan):
            result = agent.run("Build a balanced lineup")

        self.assertTrue(result.valid, result.error)
        self.assertEqual(len(result.lineup), 9)
        self.assertLessEqual(result.lineup["Salary"].sum(), 50000)
        self.assertEqual(result.lineup["Key"].nunique(), 9)

    def test_all_strategies(self):
        agent = IntelligentCoordinator(db_path=self.db)

        for strategy in (
            "balanced", "best_value", "max_projection"
        ):
            with self.subTest(strategy=strategy):

                plan = ExecutionPlan(
                    "optimize_lineup", strategy, 2025, 10
                )

                with patch(
                    "planner.PlanningAgent.plan",
                    return_value=plan
                ):
                    result = agent.run("Build a lineup")

                self.assertTrue(result.valid, result.error)
                self.assertEqual(len(result.lineup), 9)
                self.assertLessEqual(
                    result.lineup["Salary"].sum(), 50000
                )

    def test_model_failure(self):
        agent = IntelligentCoordinator(db_path=self.db)

        with patch(
            "planner.PlanningAgent.plan",
            side_effect=RuntimeError("API unavailable")
        ):
            result = agent.run("Build a lineup")

        self.assertFalse(result.valid)
        self.assertTrue(result.error)

    def test_learned_preference(self):
        agent = IntelligentCoordinator(
            db_path=self.db, epsilon=0.0, seed=42
        )

        memory = MemoryAgent(self.db)

        memory.record_feedback("balanced", 3, "Accepted")
        memory.record_feedback("best_value", -1, "Rejected")
        memory.record_feedback("max_projection", -1, "Rejected")

        plan = ExecutionPlan(
            "optimize_lineup", "adaptive", 2025, 10
        )

        with patch("planner.PlanningAgent.plan", return_value=plan):
            result = agent.run("Build an adaptive lineup")

        self.assertTrue(result.valid, result.error)
        self.assertEqual(result.strategy, "balanced")


if __name__ == "__main__":
    unittest.main(verbosity=2)
