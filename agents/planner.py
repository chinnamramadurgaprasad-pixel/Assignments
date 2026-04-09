from logs.logger import logger

def planner_agent(state):
    logger.info("Planner agent started")

    question = state["question"]

    # (LLM call here)

    logger.info("Planner agent completed")

    return {"plan": "search for answer"}