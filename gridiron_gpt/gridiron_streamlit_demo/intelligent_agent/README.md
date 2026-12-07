# GridironGPT Intelligent DFS Agent

## Student Information

- Student: Alfredo C. Garza
- Institution: Houston City College
- Course: ITAI 2376 - Deep Learning
- Group: Individual
- Project Option: Process Automation Agent
- Version: 1.0.0

## Overview

An intelligent fantasy football decision-support agent
that combines language-based planning, constrained lineup
optimization, persistent memory, human feedback, and
adaptive strategy selection.

## Features

- Natural-language request processing
- Qwen 3.5 4B language model integration
- Planning-then-execution architecture
- Synthetic fantasy football player slates
- DraftKings-style lineup optimization
- Epsilon-greedy strategy learning
- Persistent SQLite memory
- Human-in-the-loop feedback
- Input and output safety validation
- Execution audit trails
- Interactive Streamlit interface

## Prerequisites

- Python 3.13
- Ollama
- Qwen 3.5 4B model
- Access to the parent GridironGPT repository

## Installation

Clone the project branch:

    git clone -b deep-learning-final https://github.com/phredogee/GridironGPT.git

Navigate to the intelligent agent directory:

    cd GridironGPT/gridiron_gpt/gridiron_streamlit_demo/intelligent_agent

Create and activate a virtual environment:

    python -m venv .venv
    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

Install the required Ollama model:

    ollama pull qwen3.5:4b

## Configuration

For a native Ollama installation:

    export OLLAMA_BASE_URL="http://127.0.0.1:11434"

For Ollama running on Windows with the application in WSL2
using NAT networking:

    export OLLAMA_BASE_URL="http://$(ip route show default | awk 'NR==1 {print $3}'):11434"

## Launch

    streamlit run demo.py --server.port 8502

Open http://localhost:8502 in a browser.

## Example Request

    Build a balanced fantasy football lineup for week 10 of 2025.

## Automated Testing

    python -m unittest test_agent -v

Validation results:
- 10 automated tests passed.
- Zero observed SQLite resource warnings.
- Manual end-to-end integration testing passed.

## Documentation

- docs/PROJECT_OVERVIEW.md
- docs/ARCHITECTURE.md
- docs/CHANGELOG.md
- docs/ROADMAP.md
- docs/COMMANDS.md
- docs/KNOWN_ISSUES.md

## Limitations

This is an educational prototype using synthetic player
data, salaries, and projections.

The learning demonstration uses simulated human feedback.
The application does not submit contest entries, perform
financial transactions, or guarantee fantasy performance.
