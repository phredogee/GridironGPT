# Project Commands

## Development Environment

Project repository:
    phredogee/GridironGPT

Development branch:
    deep-learning-final

## Navigate to Project

    cd ~/projects/my_project/gridiron_gpt/gridiron_streamlit_demo/intelligent_agent

## Activate Python Environment

    source ~/phredenv/bin/activate

## Verify Python

    python --version

## Required Python Packages

    python -m pip install streamlit pandas numpy scipy

The agent also uses Python standard library modules,
including sqlite3, urllib, unittest, and contextlib.

## Configure Ollama

Ollama must be running on the Windows host.

Required model:
    qwen3.5:4b

Install the model through Ollama if it is not available:
    ollama pull qwen3.5:4b

For the tested WSL2 NAT configuration:

    export OLLAMA_BASE_URL="http://$(ip route show default | awk 'NR==1 {print $3}'):11434"

For a native installation using localhost:

    export OLLAMA_BASE_URL="http://127.0.0.1:11434"

## Verify API Connectivity

    curl --max-time 10 "$OLLAMA_BASE_URL/api/tags"

## Launch Application

    streamlit run demo.py --server.port 8502

Browser address:
    http://localhost:8502

## Example Requests

    Build a balanced fantasy football lineup for week 10 of 2025.

    Build a fantasy football lineup for week 10 of 2025 using an adaptive strategy based on learned preferences.

## Run Automated Tests

    python -m unittest test_agent -v

## Run Tests with Resource Warnings

    python -W always::ResourceWarning -m unittest test_agent -v

Expected result:
    Ran 10 tests
    OK

## Verify Persistent Memory

    python -c "from memory import MemoryAgent; print(MemoryAgent().get_stats())"

## Verify Git Branch

    git branch --show-current

## Review Repository Changes

    git status --short

## Runtime Files

The following files should not be committed:

- agent_memory.db
- planner.py.cli.bak
- __pycache__ directories
- Temporary database files

The SQLite database is initialized automatically.
