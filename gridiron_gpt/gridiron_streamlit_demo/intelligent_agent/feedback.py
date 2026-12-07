"""Reward-based strategy selection using an epsilon-greedy bandit."""

import random
from memory import STRATEGIES


class FeedbackAgent:

    def __init__(self, memory, epsilon=0.15, seed=None):
        if not 0 <= epsilon <= 1:
            raise ValueError("Epsilon must be between 0 and 1.")

        self.memory = memory
        self.epsilon = epsilon
        self.random = random.Random(seed)

    def select_strategy(self):

        stats = self.memory.get_stats()

        untested = [
            strategy for strategy in STRATEGIES
            if stats[strategy]["trials"] == 0
        ]

        if untested:
            return self.random.choice(untested)

        # Exploration
        if self.random.random() < self.epsilon:
            return self.random.choice(STRATEGIES)

        # Exploitation
        best_reward = max(
            stats[s]["average_reward"] for s in STRATEGIES
        )

        best = [
            s for s in STRATEGIES
            if stats[s]["average_reward"] == best_reward
        ]

        return self.random.choice(best)

    def calculate_reward(self, valid_lineup, accepted=None):

        if not valid_lineup:
            return -5.0

        reward = 1.0

        if accepted is True:
            reward += 2.0

        elif accepted is False:
            reward -= 2.0

        return reward

    def learn(self, strategy, valid_lineup, accepted=None):

        reward = self.calculate_reward(
            valid_lineup,
            accepted
        )

        reason = (
            f"Valid lineup: {valid_lineup}; "
            f"User accepted: {accepted}"
        )

        self.memory.record_feedback(
            strategy,
            reward,
            reason
        )

        return reward
