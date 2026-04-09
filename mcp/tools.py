from logs.logger import logger

def mock_search(query: str):
    logger.info(f"MCP tool called with query: {query}")

    data = {
        "capital of france": "Paris is the capital of France."
    }

    return data.get(query.lower(), "No data found.")