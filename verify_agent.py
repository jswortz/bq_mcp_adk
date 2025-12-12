import sys
import asyncio
import os
from dotenv import load_dotenv

# Load the specific .env file provided by the user
env_path = os.path.join(os.path.dirname(__file__), "bq_mcp_adk", ".adk", ".env")
load_dotenv(env_path)

# Ensure BIGQUERY_PROJECT is set
if "BIGQUERY_PROJECT" not in os.environ:
    os.environ["BIGQUERY_PROJECT"] = os.environ.get("GOOGLE_CLOUD_PROJECT", "wortz-project-352116")

from bq_mcp_adk.agent import root_agent
from google.adk.runners import InMemoryRunner

async def main():
    print("Running verification...")
    # Using InMemoryRunner for testing
    runner = InMemoryRunner(agent=root_agent)
    print(f"Agent tools: {root_agent.tools}")
    result = await runner.run_debug("List tables in the mcd_data dataset of project wortz-project-352116", verbose=True)
    print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())
