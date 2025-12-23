# az-fa-mcp-helloworld

Simple Azure Function App to Demonstrate Hosting MCP Accessible Functions

## Overview

This is a Python-based Azure Functions v4 application using Python 3.12. It demonstrates a minimal setup with HTTP and Timer triggers, using modern Python development tools.

## Features

- **Azure Functions v4** with Python 3.12
- **Poetry** for dependency management
- **Poe the Poet** for task automation
- **Ruff** for fast Python linting and formatting
- **Mypy** for static type checking
- **Pytest** for testing
- **Codespaces ready** with .devcontainer configuration

## Functions

### HTTP Trigger (`/api/hello`)
A simple HTTP endpoint that accepts GET or POST requests with an optional `name` parameter.

**Example:**
```bash
curl "http://localhost:7071/api/hello?name=Azure"
```

### Timer Trigger
Runs automatically every 5 minutes (configured via CRON expression: `0 */5 * * * *`).

## Getting Started

### Prerequisites

- Python 3.12
- Poetry
- Azure Functions Core Tools v4 (for local development)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/kevinflint-cs2/az-fa-mcp-helloworld.git
   cd az-fa-mcp-helloworld
   ```

2. Install dependencies:
   ```bash
   poetry install
   ```

### Running Locally

Start the Azure Functions host:
```bash
func start
```

The HTTP trigger will be available at: `http://localhost:7071/api/hello`

### Development with Codespaces

This repository is configured for GitHub Codespaces with all required tools pre-installed:

- Python 3.12
- Poetry
- Azure Functions Core Tools v4
- Azure CLI

Simply open in Codespaces and start developing!

## Development Tasks

This project uses Poe the Poet for task automation. Available tasks:

```bash
# Format code with ruff
poetry run poe format

# Fix linting issues
poetry run poe lint-fix

# Run linting checks
poetry run poe lint

# Run type checking
poetry run poe typecheck

# Run tests
poetry run poe test

# Run all checks (format, lint, typecheck, test)
poetry run poe check
```

## Project Structure

```
.
├── .devcontainer/          # Codespaces configuration
├── function_app.py         # Azure Functions app with triggers
├── host.json               # Azure Functions host configuration
├── local.settings.json     # Local development settings
├── pyproject.toml          # Poetry config and tool settings
├── tests/                  # Test directory
│   └── test_function_app.py
└── README.md
```

## Configuration

### pyproject.toml

Contains:
- Project metadata
- Dependencies (azure-functions)
- Dev dependencies (ruff, mypy, pytest, poethepoet)
- Poe the Poet task definitions
- Tool configurations (ruff, mypy, pytest)

### host.json

Azure Functions host configuration for v4 runtime.

### local.settings.json

Local development settings (not containing secrets):
- `AzureWebJobsStorage`: Uses development storage
- `FUNCTIONS_WORKER_RUNTIME`: Set to `python`

## Testing

Run the test suite:
```bash
poetry run pytest
```

Run with coverage:
```bash
poetry run pytest --cov
```

## Linting and Type Checking

```bash
# Format and fix linting issues
poetry run poe format
poetry run poe lint-fix

# Check without modifying
poetry run poe lint

# Type checking
poetry run poe typecheck
```

## Deployment

To deploy to Azure:

1. Install Azure CLI and login:
   ```bash
   az login
   ```

2. Create a Function App (if not exists):
   ```bash
   az functionapp create --resource-group <resource-group> \
     --consumption-plan-location <location> \
     --runtime python \
     --runtime-version 3.12 \
     --functions-version 4 \
     --name <function-app-name> \
     --storage-account <storage-account>
   ```

3. Deploy using Core Tools:
   ```bash
   func azure functionapp publish <function-app-name>
   ```

## License

See [LICENSE](LICENSE) file for details.

