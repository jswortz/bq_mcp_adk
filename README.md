# BigQuery MCP ADK Agent

This project implements a Google ADK agent that interfaces with BigQuery using the Model Context Protocol (MCP). It uses the `mcp-toolbox` binary as an MCP server to provide BigQuery tools to the agent.

## Demo

![BigQuery Agent Demo](bq_agent_demo.gif)

## Architecture

![Architecture Diagram](architecture_diagram.png)

## Prerequisites

- Python 3.12+
- `uv` package manager
- Google Cloud credentials for a project with BigQuery access.
- `mcp-toolbox` binary (downloaded to project root).
  - Download: [`toolbox`](https://storage.googleapis.com/genai-toolbox/v0.7.0/linux/amd64/toolbox)
  - Command: `curl -L -o toolbox https://storage.googleapis.com/genai-toolbox/v0.7.0/linux/amd64/toolbox && chmod +x toolbox`

## configuration

The agent requires environment variables for configuration. These are loaded from `bq_mcp_adk/.adk/.env`.

**Required Variables in `.env`:**
- `GOOGLE_CLOUD_PROJECT`: Your Google Cloud Project ID (e.g., `wortz-project-352116`).
- `GOOGLE_CLOUD_LOCATION`: The region (e.g., `us-central1`).

**Runtime Variables (set automatically in verification script):**
- `BIGQUERY_PROJECT`: The project ID for BigQuery queries. This is set to verify against `wortz-project-352116` in `verify_agent.py`.

## Installation

1.  **Install dependencies**:
    ```bash
    uv sync
    ```

2.  **Ensure `mcp-toolbox` is executable**:
    ```bash
    chmod +x toolbox
    ```

## Usage

### Running Verification

To test the agent and verify it can list tables in BigQuery:

```bash
uv run python verify_agent.py
```

This script:
1.  Loads environment variables.
2.  Initializes the `bq_mcp_agent`.
3.  Connecting to the local `mcp-toolbox` server via stdio.
4.  Tasks the agent to "List tables in the mcd_data dataset of project wortz-project-352116".
5.  Prints the agent's response.

## Agent Structure

- `bq_mcp_adk/agent.py`: Defines the `root_agent` and executes the `MCPToolset` configuration.
- `verify_agent.py`: A `InMemoryRunner` script to test the agent.
- `toolbox`: The compiled MCP server binary.

## Troubleshooting

- **404 Model Not Found**: Ensure the model defined in `agent.py` (currently `gemini-2.5-flash`) is available in your project and region.
- **Authentication Errors**: Ensure you have valid application default credentials (`gcloud auth application-default login`) or a valid service account key available to the environment.

## Project Structure

```text
.
├── bq_mcp_adk
│   ├── agent.py       # Defines the root_agent and MCP configuration
│   └── __init__.py    # Exposes root_agent
├── README.md          # Project documentation
├── toolbox            # MCP server binary
├── verify_agent.py    # Verification script for the agent
├── pyproject.toml     # Project dependencies
└── main.py            # Entry point (optional)
```
