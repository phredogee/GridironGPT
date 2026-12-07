# Known Issues and Limitations

## Active Limitations

### KI-001: Synthetic Player Data

Severity: Medium

The current prototype generates synthetic players,
salaries, and projected fantasy points.

Recommendations are educational demonstrations rather
than verified real-world fantasy football predictions.

### KI-002: Environment-Specific API Configuration

Severity: Low

Ollama runs on the Windows host while the application
runs inside WSL2.

The WSL gateway address may change after a restart.
OLLAMA_BASE_URL must reference a reachable Ollama server.

### KI-003: Limited Learning Sample

Severity: Medium

The demonstrated learning policy uses three simulated
human feedback trials.

Results demonstrate preference adaptation but do not
establish statistically significant improvement in
real-world fantasy football performance.

### KI-004: Limited Learning Model

Severity: Low

The epsilon-greedy policy learns strategy preferences
using average rewards.

It does not retrain the underlying language model or
player projection models.

### KI-005: Safety Coverage

Severity: Medium

Request screening and execution allowlists provide
basic safety boundaries.

The prototype has not undergone comprehensive
adversarial or prompt-injection testing.

### KI-006: Feedback Deduplication

Severity: Low

Duplicate feedback is prevented for the current result
object. Persistent cross-session deduplication is not
implemented.

### KI-007: Automated Test Coverage

Severity: Low

Ten regression tests cover core agent functionality.

Language model responses are mocked in these tests.
Live REST API and Streamlit behavior were verified
separately through manual integration testing.

### KI-008: External Tool Scope

Severity: Informational

The application integrates an external Ollama REST API
and two locally implemented execution tools.

The slate generator does not retrieve live external
sports data.

### KI-009: Historical Season Scope

Severity: Low

Supported seasons are 2020 through 2025, with regular
season week validation.

The prototype does not support live 2026 slates.

## Resolved Issues

### RI-001: Streamlit Ollama Timeout

Status: Resolved

The original CLI subprocess implementation experienced
timeouts during Streamlit execution.

Direct REST API communication resolved the observed
integration failure.

### RI-002: SQLite Resource Warnings

Status: Resolved

SQLite connections were not explicitly closed.

Connection management was corrected using
contextlib.closing while preserving transaction behavior.

All ten regression tests passed without resource warnings.

## Release Assessment

No blocking defects were observed in the completed
functional demonstrations or current regression suite.

The application remains an educational prototype and
is not intended for live contest or financial execution.
