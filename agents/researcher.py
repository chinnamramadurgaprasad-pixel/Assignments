from logs.logger import logger
from mcp.tools import mock_search

def research_agent(state):
    logger.info("Research agent started")

    plan = state["plan"]

    result = mock_search(plan)

    logger.info(f"Research result: {result}")

    return {"research": result}