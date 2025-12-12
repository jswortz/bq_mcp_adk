import os
from dotenv import load_dotenv
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams, StdioServerParameters

# Load .env explicitly to support adk web execution
env_path = os.path.join(os.path.dirname(__file__), ".adk", ".env")
load_dotenv(env_path)

# Ensure BIGQUERY_PROJECT is set
if "BIGQUERY_PROJECT" not in os.environ and "GOOGLE_CLOUD_PROJECT" in os.environ:
    os.environ["BIGQUERY_PROJECT"] = os.environ["GOOGLE_CLOUD_PROJECT"]

from google.adk import Agent
from google.adk.tools import MCPToolset

# Get the absolute path to the toolbox binary
# Assuming it's in the project root, two levels up from this file if this file is in bq_mcp_adk/bq_mcp_adk/
# Wait, user context says project root is /usr/local/google/home/jwortz/bq_mcp_adk
# and this file is likely /usr/local/google/home/jwortz/bq_mcp_adk/bq_mcp_adk/agent.py
# So toolbox is at ../../toolbox relative to this file?
# Or if running from root, just "toolbox" might work if in CWD, but better to be explicit.

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLBOX_PATH = os.path.join(BASE_DIR, "toolbox")

bq_tools = MCPToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=TOOLBOX_PATH,
            args=["--prebuilt", "bigquery", "--stdio"],
            env=os.environ.copy()
        )
        # Note: The docs didn't explicitly say "mcp server bigquery" args for the binary, 
        # but the CLI usually requires a subcommand. 
        # Let me re-read the doc chunk or check "--help" output in the verification step if needed.
        # Actually, the doc said "The toolbox acts as an open-source MCP server".
        # It might just be the binary itself.
        # Let me assume it needs no args or standard args.
        # I'll check --help in a separate run_command first to be safe, but for now I will write a placeholder 
        # and update if needed. 
        # Actually, better to check help first.
    )
)


root_agent = Agent(
    name="bq_mcp_agent",
    model="gemini-2.5-flash",
    tools=[bq_tools]
)
