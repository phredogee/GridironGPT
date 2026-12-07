"""Intelligent DFS agent orchestration."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from planner import PlanningAgent
from memory import MemoryAgent
from feedback import FeedbackAgent
from safety import SafetyAgent
from tools import SlateTool, OptimizationTool


@dataclass
class AgentResult:
    plan: dict
    strategy: str
    lineup: object = None
    player_analysis: object = None
    events: list = field(default_factory=list)
    valid: bool = False
    error: str = ""
    run_id: str = field(default_factory=lambda: str(uuid4()))
    feedback_recorded: bool = False


class IntelligentCoordinator:

    def __init__(
        self,
        db_path="agent_memory.db",
        epsilon=0.15,
        seed=None
    ):

        self.planner = PlanningAgent()
        self.memory = MemoryAgent(db_path)
        self.feedback = FeedbackAgent(
            self.memory,
            epsilon=epsilon,
            seed=seed
        )
        self.safety = SafetyAgent()
        self.slate_tool = SlateTool()
        self.optimizer = OptimizationTool()

    @staticmethod
    def event(events, component, status, detail):

        events.append({
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "component": component,
            "status": status,
            "detail": detail,
        })

    def run(self, request):

        events = []
        result = AgentResult(
            plan={},
            strategy="",
            events=events
        )

        try:

            request = self.safety.validate_request(
                request
            )

            self.event(
                events, "Safety Agent",
                "completed", "Request validated"
            )

            plan = self.planner.plan(request)
            result.plan = plan.to_dict()

            self.event(
                events, "Planning Agent",
                "completed", str(result.plan)
            )

            if plan.intent not in (
                "optimize_lineup", "analyze_players"
            ):
                raise ValueError(
                    "Unsupported request. No tools executed."
                )

            strategy = plan.strategy

            if strategy == "adaptive":
                strategy = self.feedback.select_strategy()

                self.event(
                    events, "Feedback Agent",
                    "completed",
                    f"Adaptive policy selected {strategy}"
                )
            else:
                self.event(
                    events, "Coordinator",
                    "completed",
                    f"User selected {strategy}"
                )

            result.strategy = strategy

            slate = self.slate_tool.fetch(
                plan.season,
                plan.week
            )

            self.event(
                events, "Slate Tool",
                "completed",
                f"Generated {len(slate)} synthetic players"
            )

            if plan.intent == "analyze_players":

                result.player_analysis = slate.sort_values(
                    "Demo Points",
                    ascending=False
                ).head(10)

                result.valid = True

                self.event(
                    events, "Coordinator",
                    "completed",
                    "Player analysis ready for human review"
                )

                return result

            lineup = self.optimizer.run(
                slate,
                strategy
            )

            self.event(
                events, "Optimization Tool",
                "completed",
                "Generated candidate lineup"
            )

            valid, message = self.safety.validate_lineup(
                lineup
            )

            result.valid = valid

            self.event(
                events, "Safety Agent",
                "completed" if valid else "failed",
                message
            )

            if not valid:
                raise RuntimeError(message)

            result.lineup = lineup

            self.event(
                events, "Coordinator",
                "completed",
                "Lineup ready for human review"
            )

        except Exception as exc:

            result.error = str(exc)

            self.event(
                events, "Coordinator",
                "failed", result.error
            )

        return result

    def submit_feedback(self, result, accepted):

        if not isinstance(accepted, bool):
            raise ValueError(
                "Feedback must be True or False."
            )

        if result.feedback_recorded:
            raise ValueError(
                "Feedback already recorded for this run."
            )

        if (
            result.error
            or not result.valid
            or result.lineup is None
        ):
            raise ValueError(
                "Feedback requires a valid lineup."
            )

        reward = self.feedback.learn(
            result.strategy,
            result.valid,
            accepted
        )

        result.feedback_recorded = True

        self.event(
            result.events,
            "Feedback Agent",
            "completed",
            f"Reward recorded: {reward}"
        )

        return reward

    def get_learning_stats(self):
        return self.memory.get_stats()
