# GridironGPT Intelligent Agent

## Project Information
- Course: ITAI 2376 - Deep Learning
- Project Type: Process Automation Agent
- Version: 1.0.0
- Status: Functional prototype
- Development Date: December 2026

## Objective

Develop an intelligent fantasy football decision-support
agent that interprets natural-language requests, creates
execution plans, generates optimized lineups, and learns
user preferences through human feedback.

## Core Capabilities

- Natural-language request interpretation using Qwen 3.5 4B.
- Structured execution planning through the Ollama REST API.
- Reproducible synthetic fantasy football player slates.
- Constrained DraftKings-style lineup optimization.
- Three optimization strategies.
- Adaptive strategy selection using an epsilon-greedy policy.
- Persistent SQLite memory.
- Human acceptance and rejection feedback.
- Input and output safety validation.
- Transparent execution audit trails.
- Interactive Streamlit interface.

## Optimization Strategies

- Balanced: Combines projected points and salary efficiency.
- Max Projection: Prioritizes total projected points.
- Best Value: Prioritizes projected points per salary dollar.
- Adaptive: Selects a strategy using accumulated rewards.

## Project Scope

This project extends the existing GridironGPT platform
without replacing its season-long fantasy football features.

The prototype uses synthetic players, salaries, and
projections. It does not submit actual contest entries,
access financial accounts, or perform transactions.

## Validation Results

- Automated regression tests: 10 of 10 passed.
- End-to-end Streamlit execution: Passed.
- Human feedback persistence: Passed.
- Adaptive strategy exploration: Passed.
- Learned preference selection: Passed.
- SQLite resource warnings: None after correction.

## Conclusion

The prototype demonstrates intelligent planning,
controlled tool execution, persistent memory, safety,
and preference-based learning within a human-supervised
decision-support application.
