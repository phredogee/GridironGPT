# System Architecture

## Architectural Pattern

The system follows a planning-and-execution agent pattern
with centralized coordination and human supervision.

## System Flow

    User
      |
    Streamlit Interface
      |
    Intelligent Coordinator
      |
    Safety Agent - Input Validation
      |
    Planning Agent
      |
    Ollama REST API / Qwen 3.5 4B
      |
    Validated Execution Plan
      |
    Feedback Agent - Strategy Selection
      |
    Slate Tool
      |
    Optimization Tool
      |
    Safety Agent - Output Validation
      |
    Lineup Recommendation
      |
    Human Feedback
      |
    SQLite Persistent Memory

The Feedback Agent selects the strategy when adaptive
execution is requested.

## Components

| Component | Responsibility |
|---|---|
| planner.py | LLM reasoning and structured planning |
| coordinator.py | Workflow orchestration and audit events |
| memory.py | Persistent strategy statistics and feedback |
| feedback.py | Reward calculation and adaptive policy |
| safety.py | Input and lineup validation |
| tools.py | Slate generation and optimization integration |
| demo.py | Streamlit user interface |
| test_agent.py | Automated regression tests |

## Technology Stack

- Python 3.13
- Qwen 3.5 4B
- Ollama REST API
- Streamlit
- SQLite
- pandas
- NumPy
- SciPy mixed-integer linear programming
- Windows 11 and WSL2
- NVIDIA RTX 4060 GPU

## LLM Integration

The Planning Agent sends HTTP requests to the Ollama
generate endpoint and receives structured JSON responses.

Configuration:
- Model: qwen3.5:4b
- Temperature: 0
- Context window: 4096 tokens
- Generation limit: 256 tokens
- Request timeout: 60 seconds
- Model keep-alive: 10 minutes

The API address is configurable through OLLAMA_BASE_URL.

## Tool Execution

The Slate Tool generates a reproducible pool of 44
synthetic players for the requested season and week.

The Optimization Tool uses the existing GridironGPT
lineup optimizer to generate a constrained roster.

The coordinator controls which tools may execute.
The language model cannot execute arbitrary commands.

## Optimization Constraints

- Nine roster positions.
- One quarterback.
- Two running backs.
- Three wide receivers.
- One tight end.
- One eligible FLEX player.
- One defense/special teams unit.
- Maximum salary of $50,000.
- No duplicate players.
- Position eligibility and player status validation.

## Learning Architecture

The Feedback Agent implements an epsilon-greedy
multi-armed bandit policy.

Untested strategies are explored first. After initial
exploration, the policy exploits the strategy with the
highest average reward or explores randomly.

Epsilon: 0.15

Reward structure:
- Valid lineup: +1
- Human acceptance: +2
- Human rejection: -2
- Invalid lineup: -5 in the reward function

The coordinator records feedback for valid lineups.
Invalid lineups are rejected rather than presented for
human feedback.

## Persistent Memory

SQLite stores strategy trial counts, accumulated rewards,
and timestamped feedback history.

Database transactions are committed or rolled back
appropriately, and connections are explicitly closed.

## Safety and Transparency

- Request validation.
- Prohibited request screening.
- Execution intent allowlisting.
- Structured plan validation.
- Lineup constraint validation.
- Controlled tool execution.
- Human review before feedback.
- Timestamped execution audit events.
- Graceful handling of model and tool failures.

No live contest submission or financial transaction
capability is implemented.
